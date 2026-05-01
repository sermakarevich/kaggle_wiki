# 6th place solution

- **Author:** Robin N
- **Date:** 2019-08-29T11:50:55.577Z
- **Topic ID:** 106407
- **URL:** https://www.kaggle.com/competitions/champs-scalar-coupling/discussion/106407

**GitHub links found:**
- https://github.com/robinniesert/kaggle-champs

---

First off, I would like to thank Kaggle and the hosts for a well organised competition and giving us such an interesting scientific problem to work on. I learned a great deal about training and developing neural nets (and a little bit about chemistry ;)). I hope that the final solutions are useful to the organizers as well.

That being said, I’m excited to share my final model. In short: I used a custom GNN architecture that combines the message passing elements from the MPNN model ([https://arxiv.org/pdf/1704.01212.pdf](https://arxiv.org/pdf/1704.01212.pdf)) with the heavy use of multi-head attention layers as in the Transformer Encoder ([https://arxiv.org/pdf/1706.03762.pdf](https://arxiv.org/pdf/1706.03762.pdf)). On its own an 8-fold submission of this model scored -3.039 on private LB (single folds scored between -2.83 and -2.88 on their validation sets).

*Journey to the final model:*
Quite quickly upon entering this competition I found several discussion topics on Graph CNNs, which led me to the MPNN paper. I started implementing this model from scratch in Pytorch and given initial promising results and later also finding Cheng’s MPNN starter kit, I was convinced I was on the right track.

As many others have noted, the MPNN model doesn’t necessarily work well as a plug and go solution for this problem. But with some customisation, I was able to get an 8-fold MPNN model to produce a -2.873 score on private LB.

The most important things I changed or added to the MPNN architecture to get there:
• Add separate message passing function for scalar-coupling atom pairs. 
• Incorporate additional edge, atom and molecule level features. Most significantly, angle based features for scalar coupling edges (i.e. dihedrals for 3J, cosine angles for 2J and nearest neighbour cosine angles for all types).
• For the Message Passing Function applied to bond connections, I added an attention mechanism over incoming messages based on cosine angles. 
• Replace set2set with a Gaussian attention layer based on Euclidean distance. 
• Introduced scalar coupling edge state that is updated alongside atom states.
• The head of the model used dense skip connection to the final node states of the update process and raw features.
• The write head also included a residual block that was specialised per scalar coupling type.
• Before the final prediction I first predicted each of the four scalar coupling contributions separately. These four terms plus a learned residual are finally added to predict the scalar coupling constant. The four contribution predictions where added to the loss function.
• Increased hidden state dimension (up to 300).

As the long list suggests, the model grew increasingly complex and the additions started to feel increasingly hacky. Also, I wasn’t happy with how the model scaled with hidden state dimension. Anything above 300 no longer fit on the Kaggle kernel GPU memory. This mostly stems from the edge network whose final layer has a weight parameter whose size grows at a cubic rate (i.e. 300^3 = 27M params). I wasn’t able to make any compromise on the flexibility of this edge network without drastically reducing performance.

*Final Model:*
With this in mind I started thinking of a different architecture where message passing layers and attention layers (which seemed to be the most promising elements from my MPNN) could be neatly stacked. The general architecture of the Transformer Encoder provided the basic building blocks for this: stacked encoder blocks and sublayers connected through residual connections with layer norm. In this case however the encoder blocks are build up of two message passing layers, followed by three different types of multi-head attention layers with a final point-wise feed-forward network.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2862251%2Fbfb9329eff94b50b6d393bed498f6188%2FMolTransformer.png?generation=1567079164494797&amp;alt=media)

The message passing layers (one for bond connections and one for virtual scalar coupling edges) are largely as described above for the MPNN. Note that unlike the attention layers, the message passing layers' parameters are tied across encoder blocks. To allow for much larger node dimension I changed the full matrix multiplication for message passing into a convolution with a fixed kernel size of 128. In the MPNN model this significantly decreased performance but for the Transformer model the gain from increased hidden state size easily offset the loss due to less flexible message passing.

The three multi-head attention layers are:
1. Euclidean distance based Gaussian attention. Similar to the Gaussian attention module in my MPNN.
2. Graph distance based attention. Computes attention through an embedding of the graph distance matrix.
3. Scaled dot product self-attention. Exactly the same as in the Transformer Encoder.

Although the final layers in the block resemble the encoder blocks of the Transformer model, there are several additional layers designed specifically to capture the structure and relationships among atoms in a molecule. The final write head is the same as described for the MPNN.

*Training:*
Training was facilitated by the fastai library. The final model was trained for 100 epochs on all folds using the one_cycle learning rate policy, a max learning rate of 5e-4 and weight decay of 1e-2. I also experimented with snapshot ensembling over an additional 40 epochs using a warm restart learning rate schedule, but the gains from this technique are marginal (~ -0.01). Up to the final submission I had done nearly all training and experimenting on Kaggle kernels. But, for the final submission I used a model with a hidden node dimension of 650, 10 encoder blocks and 10 attention heads. This model was pretty big (at least by my standards) and implied I had to do the final training on the GCP platform, using distributed training on 2 V100 GPUs. Total training time on this setup was roughly 1.5 days per fold. My top submission also included the 8-fold submission of the MPNN model. This gave me about -0.05 of a boost.

I want to specially thank @hengck23 for sharing the MPNN starter kit, which really helped me along with how to setup training and load in data for these GNN models, and the people who submitted public kernels. Nearly all my features either came from or where heavily inspired by these kernels.

I’ll try to get a kernel published in the next few days that trains a smaller version of the transformer model.

Thanks for reading and I’ll happily answer any questions

*Update:* 
- github repo: [https://github.com/robinniesert/kaggle-champs](https://github.com/robinniesert/kaggle-champs)
- kaggle kernel of smaller model w 15 epochs of training: [https://www.kaggle.com/robin111/molecule-transformer-w-message-passing](https://www.kaggle.com/robin111/molecule-transformer-w-message-passing)