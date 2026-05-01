# 133rd place solution with code;)

- **Author:** Devin Anzelmo
- **Date:** 2017-04-25T18:28:02.543Z
- **Topic ID:** 32076
- **URL:** https://www.kaggle.com/competitions/dstl-satellite-imagery-feature-detection/discussion/32076

**GitHub links found:**
- https://github.com/danzelmo/dstl-competition
- https://github.com/spotify/luigi
- https://github.com/lucasb-eyer/pydensecrf

---

Here is code derived from my 133rd place solution trained on M images 
https://github.com/danzelmo/dstl-competition (0.39 public, 0.35 private)

**Edit** in description of what this model is:
cnn used here is based on dilated convolutions, it does not use max pooling. No padding is used in order to have good border predictions. Dilation is used early in network to reduce size. Above score is from a very simple version that is not tuned, higher scores achievable if resolution is increased. This is something I am experimenting with.  

My actual solution was made up of 9 of these models one for each class trained on P image resolution data. 

Thanks to everyone who posted solutions, and helpful starter code. I learned so much about image processing and cnn from reading the forums. 

This competition reminded me of various important ideas.  
 

**Look at the full data before anything else.**
spent a lot of time looking at images, didn't put the grids together and take a look until half way through, and realizing this perspective simplified thinking about the problem immensely. 

**Good software design, and engineering habits are really important**
Wrote a bit of brittle code that required re-engineering whenever I changed my mind on how to solve things. Wasted time and got frustrated.
Also unit testing would have helped a lot initially, spent a lot of time using pdb which is a plus. 

**Reduce the problem size, get the simplest full solution done immediately, then iterate.**
Most of the complications I encountered were because I neglected to follow this very good advice. And I knew I wasn't the whole time, so doubly silly of me. I didn't downsample the images. I assumed that the polygon labels would correspond best to the rgb resolution, and went about resizing and then aligning the M, and A images. Now my dataset is 200+ gigs and I have no ssd drive:)

**Wandering around, and trying weird solutions can be fun and informative** 
Because I  chose to neglect some of the the above advice, I read many interesting papers, learned several things that I would not have if I took the practical route. Some times following whatever aspect is interesting can be very rewarding. 

### Somewhat chronological notes on things I tried.  

* I made the decision to base my first solution off of logistic regression and lightgbm. 
    * But with 4 billion pixels to predict this actually takes a while with lightgbm. 
    * With subsampling was able to do hold one image out cross validation using logistic regression and lightgbm
 
* Found this paper: Features, color spaces, and boosting: New insights on semantic classification of remote sensing images [link to paper](https://www.researchgate.net/profile/Jan_Wegner2/publication/264564101_Features_Color_Spaces_and_Boosting_New_Insights_on_Semantic_Classification_of_Remote_Sensing_Images/links/553e2b7e0cf294deef6fc6bf.pdf)
    * Seemed easy enough to implement, and would be faster with lightgbm
    * Learned a tiny bit of cython and what integral images are so that I could implement a lot of this feature processing code.
    * Realized I could do it much faster with opencv
    * Saving anything intermediate to disk was not feasible(up to 14k features per pixel location)
    * Implemented this so all features computed on-line
    * Still way to cumbersome so abandoned idea. 
* Wrote various sampling code for training lightgbm. 
* Wrote too much code before having a good idea what my solution would be like.
    * Alternate the above with coming up with new approaches + too much data equals a ton of frustration with my code base.
    * Several failed approaches
    * Ended up just using jupyter notebooks, and made sure each one was somewhat self contained and left something on disk when finished.
* Learned a bit about [luigi](https://github.com/spotify/luigi) and used it to organize feature generation batch jobs.

* I struggled with ethical concerns regarding looking at the test data, as this seemed like a really good way to validate my methods. There was no explicit hand labeling, but a quick glance at the test data could give a lot of information.
* Used kmeans to cluster individual images
    * much easier to do this on full grids.
* Figured I could reduce, computation time if I just never predicted on images that had low probability of having certain classes.  
* Generated 128x128 patches of the rgb resolution data
    * generate descriptive features for patches, train lightgbm for each class, and multiplied by four because I split the data into forest, desert, mountain, and deforested groups. Thinking like a decision tree.
        * Lead to engineering headaches.
    * At test time only predict on patches that are classified to contain the given class.
        * Implies I also need individual classifiers for each class, and for the four partitions of the data, plus keep everything organized
            * too much overhead, eventually abandon to work on neural nets.
            * Even if cnn take more effort to learn to use they are very efficient time wise for segmentation.

* got into using [cytoolz](http://toolz.readthedocs.io/en/latest/), and learned about currying. This was really fun. 
    * Learned that some api's(like sklearn) work really nicely with currying and functional style.
    * Others do not pandas was a pain to try to wrap. Things didn't translate well.
    * Wrote a lot of silly bad functions, this was fun:) 
    * Abandoned this because anything I tried I could do faster and easier using default api for numpy/pandas

* I didn't have any experience using convolutional neural nets, and wanted to learn.
* Saw this [blog post](http://juliandewit.github.io/kaggle-ndsb/) by Julian de Wit, using unet. Translated his mxnet code into keras.
* Unet posted on kaggle, I found I had bugs in my unet code. This helped get it running.
* Decided to try batchnormalization, forgot to add activation function
    * cnn can learn something even under bad circumstances, makes debugging a pain
    * I found several bugs, that should have made learning very difficult, but still somehow it learns a little.
    * Unit testing critical since the net won't tell you when its broken and only half learning.

* Read this [deeplab crf](https://arxiv.org/abs/1606.00915) paper posted by Vladimir Iglovikov
* Found [pydensecrf](https://github.com/lucasb-eyer/pydensecrf) a partial wrapper for the crf code used in the deeplab paper
    * This gave quite a bit of improvement(validation on separate held out images), for some classes, not much for others
    * Also took quite a while to run on full resolution images. 

* Read [Multi-Scale Context Aggregation by Dilated Convolutions](https://arxiv.org/abs/1511.07122)
* Read many github comments, and academic papers. 
    * Noticed a trend of people being dissatisfied with using max pooling for segmentation networks.
    * Noticed that all current segmentation nets are based on architectures designed explicitly for classification
    * Noticed classification nets use a lot of padding which is not good for edge predictions.
    * Decided to tinker around with network architectures that could bypass these issues. 

* network architecture doesn't use padding and has cropping combined with dilated convolution early in the network to cut down on image size. 
    * Doesn't have coarse grained view of data(no max pooling)
    * Nice details but miss larger relationships
    * Tried some average pooling for decimation.  
    * Endless variation to try.  

* Designing architecture for cnn is time consuming. 1.5 months, I just tinkered and tried things, was a ton of fun
    * Eventually competition is ending and I realized I still have not got to probably the most important part for having a good score in the competition: conversion between raster and polygon.
    * Many ways to get creative with post processing(subtracting water from other class, remove small object, etc etc)
    * Make one submission consisting of 9 of my nets, still experimenting with architecture so not are all the same, 
    * Ran out of time several of the nets were not fully trained

* Get a very nice score on public leaderboard;) 
    * Since I haven't been paying attention to practicalities of kaggle don't realize public dataset is tiny(evidence was there from some of the stats people were posting)
    * Blend my solution with public benchmark for safety. 
    * Drop 113 places

* Post competition, simplified everything, then simplified it some more. 
* Net on all classes, on only M images gets 0.39 public, 0.35 private(I wouldn't have selected such a model with bad understanding of leaderboard.)  

Overall this competition was really fun. Managing goals, whether caring about learning various things verses just getting done what works was a little frustrating. Lots of useful code posted on the forums helped me bypass steps and improve naive solutions. It would be nice if the competition was basically a collaborative effort, still learning how to balance information sharing with competition.

### A couple of unanswered questions, 
* low resolution labels generate bad solutions on the leaderboard and in validation
    *  I didn't notice this so much when working with full resolution, very noticeable at M resolution
    *  Just upsampling the final low resolution predictions before conversion to polygons gave a large increases in score.
    *  It seems like there should be better ways to handle label conversion and creation to prevent mismatch. Did anyone have a great solution to this?
* Did anyone else split the images into groups based on terrain type(I had four groups: desert, mountain, forest, and deforested). 
    * Selecting thresholds by group instead of over all the images seemed to improve validation score.
    * It seems like splitting like this would simplify things the learning algorithm has to learn, or would it not learn as general of a solution, thus degrading performance on new types of terrain in test set?

* Are there any other segmentation architectures out there that don't use max pooling?
* Any ideas on creating the equivalent to pretrained weights similar to imagenet but with segmentation nets?. Has this been done anywhere?