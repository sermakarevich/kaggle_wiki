# Host solution (RNAdegformer public/private 0.1437/0.1458) and some insights

- **Author:** Shujun
- **Date:** 2023-12-08T16:12:41.237Z
- **Topic ID:** 460301
- **URL:** https://www.kaggle.com/competitions/stanford-ribonanza-rna-folding/discussion/460301
---

Hi Kagglers, it has been fun to be behind the scenes this time as a host and I’m glad to see many top solutions posted already. Here I’d like to share my solution and some other insights. 

# Best MAE model

My best MAE model is a fold single fold RNAdegformer (published at https://academic.oup.com/bib/article/24/1/bbac581/6986359) that scores
Public: 0.1437
Private: 0.1458
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3355848%2F535628c4e75489ab3c6529213f7aba30%2Frnadegformer.png?generation=1702051686843214&alt=media)

It takes bpp and sequence as features and is nearly exactly the same as what I describe in the paper with some small changes (fewer heads, only inverse distance matrix as pos encoding, and no MFE/structure/bpRNA features). If only using train data where both 2A3/DMS SN>1, this model scores Private: 0.1471 Public: 0.1450 and later on I trained another one that uses all profiles with SN>1 (even if one of 2A3/DMS has SN<=1) while masking SN <1 profiles (one of 2A3/DMS), it scores Public: 0.1437
Private: 0.1458. Only using SN>1 takes about 3 hours while using  all profiles with SN>1 takes 5 hours on 2x3090. 

Note that the difference between public/private is quite small in my case. From a modeling standpoint, I think this is due to adding bpp into self-attention as a relatively large bias (I set gamma=32 in my model) results in a sparse attention pattern where row-wise entropy is low and therefore generalizes well to longer sequences. But from another perspective, it’s probably also due to the fact that I’m not a competitor and can see the private data. 

From this point on, I will refer to this model as the bpp model. 
I also have another model where I simply took out bpp and only use sequence as input (referred to as sequence only model) that scores at best Public: 0.1496 Private: 0.1507. This model was more or less trained to figure out if we have enough data that allows the model to not rely on bpp and outperform the bpp model. It turns out we’re not there yet. 

# Flip augmentation

Flip augmentation is very useful for me, for the bpp model it has around 0.003 boost, while  for the sequence only model, the boost is much bigger, about 0.01. I’ve seen some competitors say flip aug does not help but I’m not sure if they are doing it in the exact same way as me, which is

1. during training: 50% of the time, flip sequence/labels/bpp
2. during inference: do TTA, where pred=(model(input)+flip(model(flip(inputs)))/2

# Positional encoding

Positional encoding is important for generalization. Generally, you want to use a relative positional encoding that doesn’t distinguish positions at long ranges. I use a 2D convolved inverse distance matrix as an an attention bias, stacked with bpp (for bpp model), but there are other ways to do it as mentioned in other top solutions.  


# About pseudo-knots

While the bpp model scores well, there are some issues. Notably, early on when @rhijudas inspected the M2 (mutate and map) predictions of some the pseudo-knotted design sequences, the bpp model is completely missing the pseudo-knots (denoted by “[]”), which are hallmarks of RNA 3D structure and not predicted by eternafold. This is not good, because if we want to use models in this competition to predict 3D structures, missing the pseudo-knots can mean predicting entirely wrong 3D folding patterns.  

However, interestingly, the sequence only model, does recognize the pseudo-knots better. In the plot below you can see that although the bpp model scores better on MAE, it misses the pseudo-knot (circled in red). 
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3355848%2F13ff17d2393757e8bf904087bfc220c5%2Fslide1.png?generation=1702051754381827&alt=media)

But sometimes the bpp model does predict pseudo knots, it’s actually just more conservative overall on pseudo-knots.  ![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3355848%2Fd4083dc420823458030436ad1396d27e%2Fslide2.png?generation=1702051803175730&alt=media)

# long sequence generalization 

Early on, we saw some competitors’ predictions on the sequence in in this post https://www.kaggle.com/competitions/stanford-ribonanza-rna-folding/discussion/444653 look unreasonable, which I thought was due to using absolute positional encoding that generalizes poorly beyond length longer than is available in train. A lot of discussion happened there and I think it served as a good sanity check for competitors. The picture I used is actually a 50/50 ensemble of the bpp model and the sequence model, which combines the bpp model’s strength in predicting nested secondary structure and the sequence model’s ability to predict pseudo-knots. 


Interestingly, for the sequence I posted later (R1138/7PTL), although my sequence only model was missing the short stems circled in red, it does catch the pseudo-knot in cyan, if I do column wise standardization (i.e. Z-score). 

![![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3355848%2F2b61a9d5e22f6a107019c3c293388ca6%2Fdegformer_kissing_loop.png?generation=1702051865166909&alt=media)](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3355848%2F5196e7259178126e75ef13ec513791b8%2FR1138_2ND.png?generation=1702051860388554&alt=media)

# Data scaling

I did some experiments to figure out how model performance scales with training data size by using subsets of train (0.01/0.1/1 fraction-1.4k/14k/140k) with a few different conditions. Also, I wanted to figure out if it looks like the sequence only model can overtake the bpp model. Interestingly, it does seem the gap is closing, as delta MAE of sequence model and bpp model becomes smaller as I used more data. 
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3355848%2F5ae4cb6fc6c3d18ba09c3f2cc63140bf%2Fscaling.png?generation=1702051895415046&alt=media)

Very nicely, I also saw that the model starts to learn how to do M2 even at 0.1 fraction of the training data, but obviously becomes better full train data. This shows that there may be some emerging properties to our problem. Notably, the model is completely unable to correctly respond to single mutations (aside for the mutated position it self), when using 0.01 data (1.4k), which is similar to the scale of OpenVaccine. ![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3355848%2F65a05d1c6fc83b23ab9a2cd544ebae25%2Fm2_scaling.png?generation=1702051926393030&alt=media)