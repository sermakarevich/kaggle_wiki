# How I get 0.0893

- **Author:** Alex Donchuk
- **Date:** 2018-01-23T14:35:31.983Z
- **Topic ID:** 48102
- **URL:** https://www.kaggle.com/competitions/statoil-iceberg-classifier-challenge/discussion/48102
---

Thanks every public kernel and every good man who sharing his work!
I'm first time in competition so pls be patient. I have only notebook so I have to use most ML 
methods than CV. But at the end of competition I was able to get some extra GPU.

1. Use this stacking on my VGG that looks like most of public kernek vgg and blend it with https://www.kaggle.com/solomonk/statoil-csv-pytorch-senet-ensemble-lb-0-1520

2. Then I look at the data and found that I can make all &gt; 0.75 == 1.0 and &lt; 0.05 == 0.00001

3. After that a use KNN, SpectralClustering, LabelPropagetion on every part of data between 0.00001,1.0

4. Then I took XGB, SVM, LogReg, LightGBM with hand made feauters + plus flatt bands

5. At the end I make XGB over NN output and blend it again

p.s. That was really awesome especially installing many libs on ubuntu







