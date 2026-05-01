# 5th place solution overview: One stage CenterNet

- **Author:** See--
- **Date:** 2019-10-15T09:23:33.437Z
- **Topic ID:** 112771
- **URL:** https://www.kaggle.com/competitions/kuzushiji-recognition/discussion/112771

**GitHub links found:**
- https://github.com/see-/kerascenternet
- https://github.com/see--/keras-centernet
- https://github.com/poodarchu/learn_aug_for_object_detection.numpy
- https://github.com/see--/kuzushiji-recognition

---

Thanks to the Center for Open Data in the Humanities and Kaggle for this great challenge. Congratulations to the winners and everyone who had fun in this challenge. Here are a few details of my approach:

I already created a port of [CenterNet](https://arxiv.org/abs/1904.07850) for Keras: https://github.com/see--/keras-centernet but I never really trained a model with this repo. So I decided to get the training running as well. I reimplemented CenterNet from scratch with the following modifications:

* Replace the Hourglass network with ResNet50 and ResNet101 + [FPN](http://presentations.cocodataset.org/COCO17-Stuff-FAIR.pdf) decoder. Hourglass is too demanding in terms of hardware. You could probably still get better results.

* Use a simpler loss function. I replaced the penalty-reduced pixel-wise logistic regression with focal loss by binary cross-entropy. This worked well for me and removed a few hyperparameters.

* I also removed the heads that regressed the height &amp; width and the x &amp; y offsets. You can regress them easily with L2 loss but the metric only wants centers. We also don't need to be more accurate than +-2 pixels (which is what the offsets are used for). This gave a little speed-up.

* CenterNet uses a gaussian around the the centers. I am not sure this is needed. I still use the following 3x3 kernel: 
```
pos_kernel = np.float32([[0.5, 0.75, 0.5], [0.75, 1.0, 0.75], [0.5, 0.75, 0.5]])
```
But using only the exact center gave very similar results (i.e. ```
pos_kernel = np.float32([[0.0, 0.0, 0.0],
                             [0.0, 1.0, 0.0],
                             [0.0, 0.0, 0.0]])
```). One just needs to reduce the threshold.

A single ResNet101 that I trained for 125 epochs could reach: `0.938`. I used the improved version from the Bag of Tricks for Image Classification paper: https://arxiv.org/abs/1812.01187. Thanks to `timm` this is really simple: `timm.create_model('gluon_resnet101_v1d', pretrained=pretrained)`.

Albumentations was also super useful. Getting the geometric transforms for bounding boxes correct is [not trivial](https://github.com/poodarchu/learn_aug_for_object_detection.numpy). I used the following augmentations (without validation):
```
    self.aug = Compose([
      ShiftScaleRotate(p=0.9, rotate_limit=10,
          scale_limit=0.2, border_mode=cv2.BORDER_CONSTANT),
      RandomCrop(512, 512, p=1.0),
      ToGray(),
      CLAHE(),
      GaussNoise(),
      GaussianBlur(),
      RandomBrightnessContrast(),
      RandomGamma(),
      RGBShift(),
      HueSaturationValue(),
    ], bbox_params=BboxParams(format='coco', min_visibility=0.75))
```

A high `min_visibility` is set to not predict partial letters (that is how the data was labeled).

Finally, scale TTA (with scales `[0.75, 1.0, 1.25]`) helped a bit `0.938` -&gt; `0.939`.

**What did not work**

* Multi-stage approaches with separate detection and classification. I only got ~`0.85`. One stage worked always better. I think this makes sense as the model can learn some kind of language model from the images.

* Increasing the resolution even further. I am running predictions at 1536x1536 resolution but I didn't see any improvement  from higher resolutions.

* Creating more letters. This was a popular trick in the whale competition. We double the number of classes by adding flipped versions. However, the validation score was about the same so I removed it as it added code &amp; complexity.

**Hardware**

The final model can be trained in ~8 hours on a single V100 VM. I mostly used vast.ai and GCP.

Thanks for reading. You can find the code and trained weights on GitHub:

* https://github.com/see--/kuzushiji-recognition
* https://github.com/see--/kuzushiji-recognition/releases/download/v0.1/f00-ep-0125-val_hm_acc-0.9944-val_classes_acc-0.4986.pth