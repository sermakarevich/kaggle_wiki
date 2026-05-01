# Single VGG16 pretrained for <1 logloss

- **Author:** sudo
- **Date:** 2016-12-29T03:04:09.540Z
- **Topic ID:** 27048
- **URL:** https://www.kaggle.com/competitions/the-nature-conservancy-fisheries-monitoring/discussion/27048

**GitHub links found:**
- https://github.com/dcrush/Nature-Conservancy-Kaggle

---

This is a quick and dirty model to get started.

Git - https://github.com/dcrush/Nature-Conservancy-Kaggle/blob/master/1_vgg16_augmented.ipynb

It takes me 10-15 mins to train on a GTX980.

Steps-

1. Randomly set aside 500 images for validation
2. Use Keras imagegenerator to augment the data at training
3. Use imagenerator at test time as well to create pooled predictions as done by @PengPai

Directory structure to maintain -
I suggest you create separate directory when trying this. Initial code moves around files and deletes folders.
** I'm not sure if jupyter magic commands would work in Windows so you might have to make little changes in the Directory setup part **

<br/>
NSFM -
    
    - train(3277 images here in separate folders for each class)
    - validate(500 images here in separate folders for each class)
    - test(all test images under any subdirectory)
    - train_orig(to copy train data from, just unzipped train data)

<br>
Stuff I have ignored -

1. Balance of class sizes in train and validate
2. I reduced dropout compared to original VGG16 architecture but didn't scale the weights by fine tuning

<br/>
Other results -<br/>
I tried similar Fully connected CNN to see if it was any good in localization but I got very poor results even when using cropped fishes using the head and tail annotations.

How are you guys localizing?