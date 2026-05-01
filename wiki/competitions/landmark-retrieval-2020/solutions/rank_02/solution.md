# Finetuning the baseline - silver medal solution [0.285 public LB]

- **Author:** qiubit
- **Date:** 2020-08-18T01:13:49.487Z
- **Topic ID:** 175343
- **URL:** https://www.kaggle.com/competitions/landmark-retrieval-2020/discussion/175343

**GitHub links found:**
- https://github.com/tensorflow/models

---

Since the majority of teams just resubmitted a public model, it turned out that in this competition it was enough just to beat the baseline in order to receive a silver medal, which is what I did.

My idea for doing that was finetuning a baseline model. It turned out it was much harder than it sounds, due to extensive computational resources required for the task! Here are some pointers on how I was able to train on the huge dataset provided by Google, while using limited computational resources and budget.

In order to train a model, I decided to use TPU from Colab Pro (9.99$ / month) since it gives performance comparable to multiple GPUs (so allows for fast iteration), and I was unable to get GPU / TPU quota from Google Cloud.

In order to train on the TPUs, the dataset has to be uploaded to Google Storage, preferably in TFRecord format. I used Google Compute Engine to download and prepare the dataset using scripts from https://github.com/tensorflow/models/tree/master/research/delf/delf/python/training I think it used around 6$ of Google's 300$ free trial.

To sum up - you could beat the baseline for as little as 9.99$ (or even 0$ if you use Kaggle's TPU, but 30h/week was too stringent for me, although it would be more than enough to train the model), if you used TPUs for training.

Some tricks I used in order to be able to train on TPUs:

- Reimplement model in Keras to get access to high-level APIs for training on TPUs. This required model rewrite in Keras and using this trick: https://www.kaggle.com/qiubit/fetching-weights-from-baseline-model
- Only use a subset of 14000 classes (7000 largest and the rest uniformly sampled) out of ~81k available in gldv2_clean dataset, in order to cut the parameters of the ArcFace layer from ~165M to around ~29M. A necessity, since memory on TPU available in Colab is really limited (just 8GB).
- Only retrain a couple of final layers. I was unable to fit into memory of TPU when re-training entire model. Un-freezing consecutive layers gave subsequent public leaderboard improvements.
- Uploading TFRecords to multi-region US Google Storage bucket to avoid bills for Network egress from Google Cloud (all TPUs on Colab are currently located in US).

Specific methods used during finetuning:

- Data augumentation.
- Train on 800x800 input (TPU input has to have fixed size for entirety of training). It was inspired by last year's solution of team smlyaka, which suggested larger image size for final epochs. The input size of 800x800 was chosen, because I discovered that this is max dimension of any image in gldv2_clean dataset.
- Cyclical learning rate, Learning rate finder: https://www.pyimagesearch.com/2019/07/29/cyclical-learning-rates-with-keras-and-deep-learning/ https://www.pyimagesearch.com/2019/08/05/keras-learning-rate-finder/
- Ensemble with 0.277 baseline was used to increase score a little bit.