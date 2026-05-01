# 3rd place solution

- **Author:** Little Boat
- **Date:** 2018-01-18T00:48:49.017Z
- **Topic ID:** 47722
- **URL:** https://www.kaggle.com/competitions/tensorflow-speech-recognition-challenge/discussion/47722

**GitHub links found:**
- https://github.com/xiaozhouwang/tensorflow_speech_recognition_solution

---

I got sometime today to clean up my code and write the solution doc. 

Pushed them here https://github.com/xiaozhouwang/tensorflow_speech_recognition_solution

My best single model was only 0.87 on public LB and ensemble of them could only barely enter 0.89. The boost came from two semi supervised learning techniques. You can refer to the code and doc but I also conveniently posted the key part below:


**Models**

10 main models were trained

Resnet with 9 layers on mfcc and mel (input reshaped to 128 * 128)

Senet18 on mfcc and mel (input reshaped to 128 * 128)

Densenet121 on mfcc and mel (input reshaped to 128 * 128)

VGG (with GlobalMaxPooling+GlobalAveragePooling in the end) on mfcc and mel (input reshaped to 128 * 128)

VGG (with GlobalMaxPooling+GlobalAveragePooling in the end) on raw input

VGG (with fully connected layers in the end) on mel where it only convs along the time axis

**Semi Supervised Learning**

Weighted average of previously trained 10 models was used as the “ground truth” labels for test data. Two semi supervised learning techniques were used:

100% of training data + 20%-35% of test data selected per epoch were used as the new training data. Resnet (mfcc and mel), Senet (mfcc and mel) and VGG (mel and raw) were trained this way.

100% of test data were used to train a “pretrained” model. And then the weights of the “pretrained” model were loaded as initial weights to train the same model with only training data (fine tuning with training data). It turned out that fine tuning with only one epoch was enough to “correct” the overfitted “pretrained” model.

Both techniques were used with the hope that they could learn/approximate the test distribution better (instead of “overfitting” training data distribution). First one does it on the data level and second one does it on the model level. 

Thank you Kaggle and Google Brain team for this great competition and congrats to all top teams! This surely wasn't an easy competition and I had quite a lot of fun doing it!


Update:
uploaded my best private sub with pred scores (slightly better than my selected one, 0.91084). 