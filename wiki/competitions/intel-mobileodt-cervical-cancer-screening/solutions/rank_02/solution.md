# Brief overview of #2 solution

- **Author:** I Rustandi
- **Date:** 2017-06-29T09:48:13.877Z
- **Topic ID:** 35478
- **URL:** https://www.kaggle.com/competitions/intel-mobileodt-cervical-cancer-screening/discussion/35478

**GitHub links found:**
- https://github.com/felixlaumon/kaggle-right-whale

---

Thanks for Intel and MobileODT for sponsoring this competition, and for Kaggle for hosting it. Hopefully, the results can indeed make a significant impact in early detection and treatment of cervical cancer.

For this competition, I decided to trust my own validation. So I did not probe the test labels during stage 1; in fact, I did not make any submissions at all during stage 1. Also my final models did not incorporate any of the stage 1 test data. I did, however, use the additional data in addition to the training data.

My validation set consists of 10% of the train data; the validation set did not include any additional data. Unlike the number 1 team's approach, I did not try to make sure that the patients in the validation data were not present in the remaining data; in hindsight, had I done this, it might have reduced overfitting in the models I trained. In any case, for the remaining train data + additional data, I went through each image to flag those that I deemed to be of bad quality (blurry, or just not relevant at all). This exercise left me with around 5000 images available to train my models.

Out of these 5000 images I created two sets:

* 256x256 image scaled from the original
* 256x256 image cropped using the cervix segmentation kernel [here](https://www.kaggle.com/chattob/cervix-segmentation-gmm).

Several models using as base the densenet161 and resnet152 models (with custom classification layers, just basic fully connected layers with custom number of hidden layers) were trained on these two sets, some data augmentation were included during training. The final submission consisted of a simple blend of the predictions of each of these models, inspired by Felix Laumon's [script](https://github.com/felixlaumon/kaggle-right-whale/blob/master/scripts/blend_submission_files.py). FWIW, I used PyTorch.