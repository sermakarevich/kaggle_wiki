# My solution [9th place private]

- **Author:** n01z3
- **Date:** 2017-12-15T01:05:18.253Z
- **Topic ID:** 45721
- **URL:** https://www.kaggle.com/competitions/cdiscount-image-classification-challenge/discussion/45721
---

I had a standard scheme:

 1. Train FC adam (LR 0.001-&gt; 0.0001)
 2. Polishing, only FC SGD (LR 0.001 -&gt; 0.0001)
 3. Train full net SGD (LR 0.001-&gt; 0.0001)
 4. Manual annealing SGD (LR 0.01-&gt; 0.001 -&gt; 0.0001) 1-2 epochs at each
    stage, repeat twice
 5. Train without augs SGD LR 0.0001

Tried: Resnext-101, Resnext-50, SE-Resnext-50, Resnet-101, Resnet-152. Best of all is Resnext-101. All nets with 160 input size and TTA10 for predicts.

I tried to freeze the groups of conv layers. This gave faster convergence in the initial stages. But final accuracy was not good enough.

I tried to sample strait, randomly, randomly one sample from the item. All this with and without hard negative use. Maybe I messed up something in the logs, but in the end it was best to sample randomly one sample from the item with a hard negative use. Without it accuracy were lower.

I tried to make a collage of all the photos of the item and train the network with an input of 320x320. But speed was very low and I skiped this approach.

I did not implement an update of the weights every n iteration to effectively increase the batch size, so I polished every net on a 4x1080 Ti to increase the batch.

I did not experiment with weighted averaging the photos inside the item. I just put answers on clean image hashes, for which there was only one class in train. And the remaining predicates were given geometric mean without weights.

Hardware:

 1. i7 6700k, 32gb, 2х Titan X (Maxwell)

 2. i7 7700k, 64gb, 2x 1080

 3. i7 5930K, 32gb, 3x 1080Ti

 4. Xeon 2696v3, 64gb, 4x 1080Ti