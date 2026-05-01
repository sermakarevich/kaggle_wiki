# My Tricks and Solution

- **Author:** hengck23
- **Date:** 2018-01-05T15:28:59.210Z
- **Topic ID:** 46945
- **URL:** https://www.kaggle.com/competitions/tensorflow-speech-recognition-challenge/discussion/46945

**GitHub links found:**
- https://github.com/edouardoyallon/pyscatwave
- https://github.com/facebookresearch/wav2letter

---

(this discussion will be constantly updated)

[dataset]

- At first, this challenge looks like a 12-class classification problem. But actually, it is "not". There are 10 class and 2 background class "silence" and "unknown". Note that there are no "silence" train samples and "unknown" train samples is not exactly the same as that of LB set.
- If you can generate correct "silence" and "unknown" train data, you should get good results (e.g. single model in the range of 0.87 to 0.88)
- How to probe the LB "silence" and "unknown" distribution? Train a classifier and use it to "pseudo-label" the LB test data. Sample the test set using the "pseudo-label" (choose different predicted probability) and listen to those LB test samples. It is not difficult to identify their characteristics (e.g. how does LB silence sounds like? what are the missing LB unknown from the train, ...)
- the next step is to generate these background train samples same the LB. For me I simply use  "pseudo-label" LB samples for these two background class. I choose those high confidence ones (e.g. &gt;0.95) and add them to my train set.
- there will be some label noise, but deep learning can accommodate 10 to 20% label noise  if your data is large enough
-  if your sampling is correct, simple "cnn_trad_pool2_net + mfcc"  from the paper gives LB of around 0.82 and 0.83 in my experiments


[input]

 - you can choose either to to use: raw wave form (1d), logmelspectrum (2d), mfcc (2d), or mixture of these.

 - for my case, logmelspectrum (2d) is better than mfcc. I am trying raw wave form (1d), but haven't got good results yet.

 - simple vgg-like, resnet-like net can get about 0.85 to 0.87 (plain single model, no test-augmentation). Convergence is very fast and you can get validation accuracy in the range 0.95 to 0.97, validation loss of 0.18 to 0.13. (the standard validation split from the tensorflow hash method). It doesn't matter of you use all validation samples or sub-sample equal ratio of train unknown samples. The validation accuracy and loss should be "about the same" for both of the two cases if your generalization is good enough.


[ensemble]

 - just keep making different models and ensemble them. In my experiments, i can get 0.87 by ensembling about 10 models of in the range of 0.85 to 0.86. Use ensemble_prob = SUM { model_prob^0.5 }. You can other fator like ^0.4, ^0.3 .... in the extreme case ^0 , i.e majority voting 



[other tricks]

- try wave + reflected wave (train separately and test separately).
  - because of padding, stride, etc ... the results are "slightly" different. Note that you can flip left-right, up-down.
  - there are also other test-time augmentation you can use like cropping, stretch amplitude, etc

- will  unsupervised learning using pseudo-label overfits?

  - Create two representation views for a train sample (e.g. view1=orginal and view2=reflected , or view1=wave(1d) and view2=mfcc (2d)

  - use view1 to pedsuo-label and view-2 to train new model. 



[how about raspberry pi special prize?]

 - it may be easier to get  good accuracy with an ensemble of teacher models first, then transfer this knowledge to a low complexity student (i.e. Professor Hinton's "knowledge distillation" paper).
 - In my experiment, my best single model  made from knowledge distillation has LB 0.88 (same as the ensemble)