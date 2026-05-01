# Training a CNN with ~15,000 classes.

- **Author:** Andrés Miguel Torrubia Sáez
- **Date:** 2018-04-28T18:33:59.860Z
- **Topic ID:** 55569
- **URL:** https://www.kaggle.com/competitions/landmark-recognition-challenge/discussion/55569

**GitHub links found:**
- https://github.com/insikk/delf_enhanced

---

Hi,

Since I want to use this competition for experimentation and trying to avoid off-the-self code like https://github.com/insikk/delf_enhanced I wanted to share my currently grossly underperforming approach :-)

I wanted to train a regular CNN with all classes and then devise a method to detect unknown classes (i.e. distractors as they call it in the literature) as the two major components (which may or may not be part of the same model).

**Training a neural network with 15,000 classes**

The first challenge is that the classes in this challenge are hugely unbalanced and there are many of them. When I did class-aware sampling (i.e. making sure that each sample seen by the CNN during training belongs to a random class with equal probability, doing augmentations so that oversampling produces different samples) in popular architectures like Resnet50, Xception, etc. it resulted in the net having a very difficult time learning. I am using batch sizes of 48-64 and 256x256 patches and since there are ~1m training examples and 15k classes the net only sees ~66 samples of each class in each epoch, and they are very spaced out so convergence is hard this way. 

Alternatives:

 1. No balancing 
 2. Weight-based balancing
 3. Combination of oversampling and 2)

Other issue is that popular architectures are optimized for imagenet 1000. If you look at the winning entry of CDiscount competition one insight was that the network needed to have extra expressive power to classify 10x more classes. With that in mind Im trying stripping the last 7x7 avg pooling of Resnet50 so instead of having 2048 features you end up with 8x8x2048.

Now the issue becomes how to go from 8x8x2048 -&gt; 15,000 classes. The obvious route is to do a FC layer but the number of parameters just explodes. Even if you go from 2048 -&gt; 15000 the FC takes a significant amount of parameters. Luckily this paper: [Fix your classifier: the marginal value of training the last weight layer][1] comes to the rescue and we can just work with 8x8x2048 -&gt; 15000 (or really 4x4x2048 -&gt; 15000 b/c the projection matrix doesn't fit it in GPU... (a pity neither TF nor Pytorch support `int8` x `float32` matrix multiplications which would save a ton of memory). So far this part seems to be working.
 
**Detecting distractors**

The problem of detecting unknown classes is called open set recognition. The nice community of ods.ai pointed me to this paper [Towards Open Set Deep Networks][2] which Im now (partially) implementing. Im not there yet b/c the paper assumes you have readily available access to unscaled logits prior to the softmax layer and it is not strictly the case if using matrix projections instead of FC layers, so Im modifying to try to make it work.

I will report progress as I more forward, or backwards! ;-) 


  [1]: https://arxiv.org/abs/1801.04540
  [2]: https://arxiv.org/abs/1511.06233