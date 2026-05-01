# GTX 1050 Ti solution [43rd place]

- **Author:** NighTurs
- **Date:** 2017-12-15T18:14:42.840Z
- **Topic ID:** 45774
- **URL:** https://www.kaggle.com/competitions/cdiscount-image-classification-challenge/discussion/45774

**GitHub links found:**
- https://github.com/NighTurs/kaggle-cdiscount-image-classification

---

I was crazy enough to enter this competition with my single GTX 1050 ti and 8 GB of RAM. Soon I knew that it is not realistic to train even one epoch of full CNN with this setup. Instead I took ImageNet pre-trained ResNet50 and VGG16 models and saved features from layer before FC to disk. 6 days of pure running time only to do that. From that point I was training models of FC layers on top of these features. And I trained a lot of them experimenting with different FC setup, batch sizes, LR etc. Overall all of them were quite weak, best of them should be around 0.68. 

Some findings:

1. Adding number of images in product and image index to features gave me 1% boost. 
2. Combining single image predictions by multiplication of probabilities is 0.0025 better then averaging.
3. Although majority of my models predict single image, my best model (looking at ensemble weights) predicts product by maxpooling CNN features for each image (inspired by [Multi-view Convolutional Neural Networks for 3D Shape Recognition](https://arxiv.org/abs/1505.00880))

For each such model I predicted top ten categories, and then linearly ensembled them. Overall my final submission consists of 44 such weak models. Together they should score around 0.725 on LB (haven't checked it). Then I also took available [Heng CherKeng models](https://www.kaggle.com/c/cdiscount-image-classification-challenge/discussion/41021) (Thanks a lot Heng!), my ensemble of them gives 0.71054 private LB. And again mixed top 10 predictions from both ensembles with weights 0.6 0.4.

I had to struggle a lot with the size of this dataset, lack of RAM, lack of SSD space. It made me extra careful with how I organize my pipeline, and how I can restore anything I computed so far (in a case of unlucky rm). I have a huge make file with targets for every submission. Because every change is under git, and I avoided manual tweaks it should be possible (in theory) to reproduce everything I did. That is one of the most valuable things I got away from this competition. Uploaded code to git https://github.com/NighTurs/kaggle-cdiscount-image-classification