# Here are my thoughts (25th private - 0.70679)

- **Author:** Julien Rebetez
- **Date:** 2016-08-19T21:22:27.110Z
- **Topic ID:** 22985
- **URL:** https://www.kaggle.com/competitions/ultrasound-nerve-segmentation/discussion/22985

**GitHub links found:**
- https://github.com/julienr/kaggle_uns

---

Hey guys ! Congrats to the winners !

It looks like I'm ranked 25th on the private LB.  I wrote a blog post trying to explain my approach :
http://fhtagn.net/prog/2016/08/19/kaggle-uns.html

I have also shared my code on github. It might look messy if you are not me :-)
https://github.com/julienr/kaggle_uns

Some things I did :

- Use Maxout activations

- The models output both a mask and a probability that the image contains a mask

- Use some additional "auxiliary" downsampled mask to train the models

- PCA post-processing to get "realistic" masks

- Binary cross-entropy seemed to perform better than dice-like loss