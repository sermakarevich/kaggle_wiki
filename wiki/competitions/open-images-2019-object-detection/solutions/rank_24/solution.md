# TPU solution: RetinaNet + NAS-FPN + ResNet/EfficientNet, code shared [24th place]

- **Author:** Artyom Palvelev
- **Date:** 2019-10-02T12:30:27.070Z
- **Topic ID:** 110941
- **URL:** https://www.kaggle.com/competitions/open-images-2019-object-detection/discussion/110941

**GitHub links found:**
- https://github.com/artyompal/tpu_models
- https://github.com/tensorflow/tensorflow

---

TL;DR: TPUs actually work. They are fast (10-100 times of 1080Ti). There are limitations that make porting difficult. My fixed code and models are at  https://github.com/artyompal/tpu_models.
____________
# TPU
I started this competition quite late. I had 1 month, which is not enough to train a lot of models of GPU. I had some TPU credits, so I decided to give it a try.

I forked TPU models repo and trained RetinaNet + FPN + ResNet50. I trained the model like in this tutorial: https://cloud.google.com/tpu/docs/tutorials/retinanet and it actually worked. To achieve this, I had to convert my data into TFRecords and also convert my validation data to a COCO JSON file. I realized that our metric (AP@50) is just an ordinary COCO/PASCAL VOC AP@50 metric, as long as there is no hierarchy. So training just worked out of the box.

What's TPU? It's a matrix chip. It's a stand-alone device in Google's local network which connects to your cloud instance as TensorFlow master. It has a lot of HBM memory (I used batch 64 with images up to 1024). It has no HDD and it can't connect to your SSD, so it must use Google Cloud Storage for input (images and labels) and output (weights and TensorBoard logs). I had v2x8 and v3x8 TPUs; 3rd generation is ~50% faster.

RetinaNet+ResNet50, batch size 64, images 640x640 processes 250 samples per second on TPUv2. On TPUv3, it processes 350 samples per second:
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F1859557%2F0373ce32c12fbd7aa0b29ba5ee9b288b%2Fperformance.png?generation=1570020130759200&amp;alt=media)

One issue about TPUs is, they currently require a completely static TF graph. So you have to resize every image to a fixed resolution. It's a limitation of the current implementation (TensorFlow 1.14). Another issue is, image channels are swapped from NHWC to HWCN. Another thing, it doesn't support some TF operations. And you would need special pretrained weight for TPU, normal TF models will not work.

Oh yeah, the main issue is, one has to use TPUEstimator to train models. tf.Estimators are weird pieces of software which by default erase all of your checkpoints but last five, completely ignoring your validation results. Every Deep Learning framework supports validation score-based ReduceLROnPlateau, but not tf.Estimators. If only we had PyTorch/XLA working... (I didn't try it)

# Training
Naive training on 443 leaf classes resulted in 0.283 on the public leaderboard. Following last year solutions, I split dataset classes into 6 parts by frequency:
1. Classes 1-100
2. Classes 101-200
3. Classes 201-300
4. Classes 301-400
5. Classes 401-432
6. Human parts (11 classes), as they have a special dataset.

I trained 6 models by parts and got a baseline which resulted in 0.48 on the public leaderboard. We teamed up with Dmitry, who had collected 5 pretrained models from different sources and got a script with Soft-NMS blending. This gave us 0.54 on the public LB. I also trained this model by 5 folds, which resulted in 0.51 LB by itself and 0.55 in the ensemble. I did it because I wanted to do pseudo-labeling for some data cleaning, but ran out of time to finish this.

# Models
TPU models repo has out-of-the-box support of RetinaNet with NAS-FPN (https://arxiv.org/pdf/1904.07392.pdf) with AutoAugment augmentations (https://arxiv.org/pdf/1805.09501.pdf) and DropBlock regularization for both FPN part and backbone (https://arxiv.org/pdf/1810.12890.pdf). By default, RetinaNet only supports ResNet backbone, but I added support of EfficientNet. I also tried adding SE-ResNeXt backbone, but it worked too slow, maybe because I didn't transpose channels to HWCN. Also, I recall that I had a problem with TPUs not supporting REFLECT padding: https://cloud.google.com/tpu/docs/tensorflow-ops.

Of the ResNet family, I only had pretrained weights for ResNet50. Papers above claim that with some combinations of AutoAugment and DropBlock, RetinaNet trains even better without a pretrained backbone! This wasn't the case for me, though. Anyway, I had a lot of horsepowers,  so I downloaded ImageNet and made my own pretrained models for ResNet101, ResNet152, and ResNet200.

Long story short: NAS-FPN is great, DropBlock really helps, and AutoAugment augmentations do improve model performance.

# Data labeling
Data labels are really noisy. I manually selected 5 labels per class for the validation set. I made a blacklist of labels which are clearly wrong: i.e. the label is "cello", but it's actually a violin.

# Last day inference and final ensemble construction
We had seriously run out of time. I had to write and fix the distributed inference script in the last two days of the competition. This could not end well, and it didn't. I trained models with ResNet152/200 backbones, but we couldn't make a proper ensemble.

Oh yeah, the last night before the deadline I got an error with inference with EfficientNet models: https://github.com/tensorflow/tensorflow/issues/29574. So we could not use any of my EfficientNet models in the final ensemble. I probably could work around this issue by hacking TPUEstimator, but... time is money, you know :)

# Conclusions
Well, it was fun! TPUs are fun. As long as someone else is paying. We spent about $1600 worth of GCP credits, and I paid $75 out of my pocket on top of that.

I'm sharing my forked TPU repo here: https://github.com/artyompal/tpu_models. I'm also going to upload my pretrained weights for TPU models. I'm editing the repo right now, please let me know if something is missing in the README.md.

____________

Thanks to @dsvolkov for being my teammate and for all that help with ensembling, debugging and diagnostics!