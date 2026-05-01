# Ensembling 0.86 models to 0.89

- **Author:** hengck23
- **Date:** 2018-01-08T06:51:22.747Z
- **Topic ID:** 47079
- **URL:** https://www.kaggle.com/competitions/tensorflow-speech-recognition-challenge/discussion/47079
---

[Things that worked]

- to get LB=0.89, you need about 20 models for ensemble, each is about 0.86 and they should be uncorrelated. How to make uncorrelated models?
  1. different input: waveform, spectrogram, MFCC
  2. different feature extraction: vgg, resnet, se-resnet,  inception, etc ... multi-scale features
      for inception, try square and long, tall rectangular conv filters like 3x3,5x1,1x5 in inception block
  3. different network: CNN, RNN/LSTM
  4. if you are using CNN, normally you would use: feature_extractor --&gt;pooling --&gt;classifier
      for pooling, try flatten, global avg pool, max avg pool, global avg+max avg pool, gated pool
  5. Apply unsupervised pesudo-label from some model to other models
  6. different augmentation (time, pitch,amplitude stretch, etc)
  7. different loss


[Things I haven't figured out]

 - Some input works better than others. E.g. how to set the parameters for spectrogram/MFCC )e.g. frame length, num of FFT, window size ...). Because some kaggler reported best plain single model (without TTA, unsupervised learning) is 0.88. I only mange to get 0.87
 - Normalization. Do we need to normlise spectrogram/MFCC?
 - Denoising or noise reduction? Are those useful?


