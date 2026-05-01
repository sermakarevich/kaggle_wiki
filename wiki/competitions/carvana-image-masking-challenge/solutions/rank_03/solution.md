# Overview of JbestDeepGooseFlops solution (3rd public)

- **Author:** n01z3
- **Date:** 2017-09-27T23:02:10.687Z
- **Topic ID:** 40119
- **URL:** https://www.kaggle.com/competitions/carvana-image-masking-challenge/discussion/40119
---

Our team were created quite late, nevertheless we've managed to create 5  common folds and train bunch of models on them.
The original plan was to train a second-level model, but we haven't enough time for that after all.
In my opinion, this is the heaviest competition in the terms of hardware used so far (our team has used over 40 GPUs in total).

Here is the list of the models we've trained with corresponding dice scores.
All the networks have been trained on full resolution images. 

![enter image description here][1]

Valeriy Babushkin (VENHEADs)

Valery used custom-built U-Net based on keras framework with different optimizers (Adam, RMSProb, SGD).
Due to the limited batch size that can be fitted on one GPU he replaced BatchNorm layer with renormaliztion one.

Artur Kuzin (n01z3)

My solution is based on mxnet.
In my opinion, it was crucial to use some multi-GPU framework what mxnet fits and the latter is also fast enough what is the bonus.
However the deconvolution layer in mxnet realization is rather strange therefore I wasn’t able to reproduce the LinkNet architecture straight from the article
and had to invent something to fit the layers’ shapes from hairy resnet graph.

Nevertheless in spite of all the tricks (custom loss, different optimizers, hard negative sampling) had been done,
I haven’t succeeded with training models to the heights on a par with my teammates’ models.

Evgeny Nizhibitsky (nizhib)

Evgeny made the best models of our ensemble with pytorch.
After digging into and translating some arXiv articles
into the code, he've discovered that LinkNet does very well in this competition.
Thus he decided to create some mutated forms of LinkNet using other architectures as an encoder.
As a result we've got "incnet" — inception-v3 + linknet decoders and "dinknet" — densenet +
the same decoders. Evgeny used Adam with inital LR=1e-4 and several lr drops at fixed steps.

Roman Trusov (lextal)

Roman has trained some modified versions of pspnet with pytorch.
He replaced a single deconvolutional layer of the original network with 3 intermediate layers
with consistent size increases. Networks weights were initialized from resnet18 and resnet34.


  [1]: https://pp.userapi.com/c841633/v841633423/21c6e/Pvzs3anHMLs.jpg