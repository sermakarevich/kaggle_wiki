# 3rd place solution

- **Author:** Dieter
- **Date:** 2020-01-23T11:41:12.130Z
- **Topic ID:** 127339
- **URL:** https://www.kaggle.com/competitions/tensorflow2-question-answering/discussion/127339
---

Thanks to the sponsors and kaggle for hosting such an interesting and challenging competition. Also a big thank you to @cpmpml for being my teammate.


## Brief Summay

As our teamname suggests, we did everything with pytorch. In summary, we used 3 roberta-large models which were ensembled by voting. In general input features of our models are very close to bertjoint baseline. We used a learning rate of 1-e5, a batchsize of 16 and simple Adam optimizer with no schedule. All models were trained for 1 epoch.

Roberta 1:
- initialized with roberta-large weights
- stride 128
- prediction of span &amp; 5 answer types (unknown, yes, no, short , long)

Roberta 2:
- initialized with roberta-large weights, then pretrained on Squad2.0
- stride 192
- prediction of span &amp; 2 answer types (short , long)

Roberta 3:
- initialized with roberta-large weights, then pretrained on Squad2.0
- additional linear layer (768→768 + relu) before predicting start, respectively end token 
- stride 192
- prediction of span &amp; 2 answer types (short , long)

We optimized thresholds for each of the models and set predictios below threshold to blank. Then we used majority voting to ensemble the 3 models. Besides some smaller tricks, we predicted test set with a stride of 224 to fit inference of 3 models into the kernel.

## Longer Summary

### Validation scheme
As always, I start with setting up a solid validation scheme, which ideally has a high correlation to leaderboard. It turned out harder than anticipated, since organisers did not share enough information on the intended metric as well as implemented it wrongly. This first phase was very frustrating and I spent quite some time reverse engineering their mistake in order to reconcile leaderboard scores. After I figured out the metric and shared in forum, organizers changed the metric. Imagine my face in that moment… and believe it or not, it took me another 6 weeks to figure out the new one. At the end we used the dev set of the original NQ dataset as our validation set and had a very high lb correlation.

### Software
I reused a lot of preprocessing scripts from bertjoint baseline shared by organisers and did all training with pytorch relying on huggingface for transformer weights and code + pytorch-lightning for writing training pipeline.

### Hardware
I did all training on my home desktop pc (3 GTX1080Ti) and @cpmpml on his pc (2 GTX 1080Ti). Training one epoch took quite a while, hence we did not spent much time on hyper-parameter tuning. The training time for Roberta1 was 35h. Finetuning roberta-large on SQuAD2.0 took 30h and finetuning the resulting model to the data of this competition took about 24h when using a stride of 192.

### Architectures and pretrained models
I fully agree with @boliu0 that is was frustratingly hard to beat the bertjoint baseline. I did a lot of experiments on different preprocessing as well using different (in my opinion more suited) targets. But 99% of what I did was worse than the baseline. So at the end we kept the preprocessing and only adjusted the answer type targets sightly. I used distilbert for a lot of those experiments because due to its size it helps to iterate fast while giving reasonable indication if an idea works or not.  
In general the bertjoint baseline suggest to stride over the full answer with a windowing approach and concatenating those windows with the question in order to find if the short answer is contained in the window. One major interesting question is how to aggregate the resulting predictions. Thats where we spent some time because we saw a lot of room for improvement. So what we did is to map the start and end token predictions of each window back to the original answer and create a answer length x answer length heatmap. We then apply some restrictions, like e.g. short span length should be less than 30 tokens, and get the following result.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F1424766%2F15f5fac1de79c9e7d6d67adb3b45b1de%2FScreenshot%20from%202019-12-21%2009-26-43.png?generation=1579778810842946&amp;alt=media)


The argmax of this matrix then gives start and end token (here 957:973). Nice thing of this approach is that you can easily blend these matrices over different models. So after we figured that out we tried different model architectures, including all popular ones from the huggingface repo (albert, gpt2, bert, roberta, xlnet) as well as less popular ones like Spanbert. For us roberta-large worked best with some distance to the second best which was spanbert. Considering the time of preprocessing we thought that ensembling 2 or 3 versions of the same model type will be better than ensembling different model types as you need to do preprocessing only once. So we continued training slightly different versions of roberta-large, including pretraining it on SquAD2.0 first, while working on probably the most important part of this competition, namely thresholding of when to set a blank prediction.


### Thresholding:

Thresholding when using f1 is challenging. Its super important for your overall score but at the same time has high variance, and might not relate to test set. We used different schemes and at the end a 4-way thresholding worked best. We build thresholds for long and short answer type as well as logits of start + end tokens. We determined the thresholds by simple 4d grid search, which was improved by @cpmpml  using scipy.optimize.minimize. Instead of using the thresholds found by fitting on the dev set directly, we also experimented with using the corresponding quantiles. Our best submission uses that approach.

### Ensembling:
We elaborated different ensemble methods and chose 2 different ones for our final sub:

1. Apply postprocessing and threshold to model prediction and majority vote between the results
2. blend model predictions and apply thresholding
 
While 2. preformed better on our val set, 1. performed better on public and private LB

### Wrapping things up and putting into kernel:

We used several things to speed up the final kernel in order to fit the inference of 3 models in.
- use stride of 224 for test data 
- convert model to fp16 for predictions
- use multiprocessing for preprocessing and postprocessing

Thanks for reading. 