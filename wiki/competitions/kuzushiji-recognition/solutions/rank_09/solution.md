# Top 9th Solution: Simple but complete approach.

- **Author:** Nanashi
- **Date:** 2019-10-15T13:57:19.560Z
- **Topic ID:** 112807
- **URL:** https://www.kaggle.com/competitions/kuzushiji-recognition/discussion/112807

**GitHub links found:**
- https://github.com/mv-lab/kuzushiji-recognition
- https://github.com/see--/keras-centernet
- https://github.com/albu/albumentations

---

&gt; **GitHub:** https://github.com/mv-lab/kuzushiji-recognition

First of all I'd like to thank my mates @ollieperree and @tikutiku, we couldn't work a lot of time together but the experience was amazing as the result!

Also congrats to the winners @tascj0 @lopuhin @knjcode @linhui @seesee 
@kmat2019 your kernel is amazing!

And obviously the organization! @tkasasagi  @sohier and @anokas this competition was perfect! I think kaggle should reconsider medals.
We don't receive medals, and we are only 293 teams... I think the people here competed because of the big prize and the challenge itself, not medals :) In our case, the biggest impediment was the GPU quota...

Anyway, I'll explain our approach. Please check the notebook: **[Kuzushiji Recognition Starter](https://www.kaggle.com/jesucristo/kuzushiji-recognition-starter)** where we are going to update the inference and the public dataset with 256x256 images for training classifier.

---
From the beginning @ollieperree was using a **2-stage approach.** 
Our approach to detection was directly inspired by [K_mat's kernel](https://www.kaggle.com/kmat2019/centernet-keypoint-detector), with the main takeaway being the idea of predicting a heatmap showing the centers of characters. Initially, we used a U-Net with a resnet18 backbone to predict a heatmap consisting of ellipses placed at the centers of characters, with the radii proportional to the width and height of the bounding box, with the input to the model being a 1024x1024 pixel crop of the page resized to 256x256 pixels. 
Predictions for the centers were then obtained by picking the local maxima (note that the width and height of the bounding box were not predicted). Performance was improved by changing the ellipses to circles of constant radius.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2779868%2Fa81b20efc933fcdfd877b0636e229da6%2Fumgy012-042___000_002.png?generation=1571161817145901&amp;alt=media =200x*)


We tried using *focal loss* and binary *cross-entropy* as loss functions, but using mean squared error resulted in the cleanest predictions for us (though more epochs were needed to get sensible-looking predictions).

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2779868%2F97924b78f0393a6e162cb477ba51c5e1%2Fimage(1).png?generation=1571161817778557&amp;alt=media =500x*)

One issue with using 1024x1024 crops of the page as the input were **"artifacts"** around the edges of the input. We tried a few things to try to counteract this, such as moving the sliding window over the page with a stride less than 1024x1024, then removing duplicate predictions by detecting when two predicted points of the same class were within a certain distance of each other. However, these did not give an improvement on the LB - we think that tuning parameters for these methods on the validation set, as well as the parameters for selecting maxima in the heatmap, might have caused us to "overfit".

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2779868%2F2cd1d021e43de8c00e5f641c6e91586c%2FScreenshot%20from%202019-10-15%2019-53-12.png?generation=1571162065651936&amp;alt=media)

These artifacts were related with the drawings and annotations!
(See carefully the *red* dots at the images)
How did we fix this? Check **ensemble** and **pseudolabels**

---

We have a **2 stage** model: detection and classification.

# Detection

We used as starter code the great kernel: [CenterNet -Keypoint Detector-](https://www.kaggle.com/kmat2019/centernet-keypoint-detector) by @kmat2019
Then I realized that @seesee had his own [keras-centernet](https://github.com/see--/keras-centernet).
At the end we used Hourglass and the output are boxes instead of only the centers (like the original paper).

**Model**
- Detection by hourglassnet
- Output heatmaps + width/height maps
- generate_heatmap_crops_circular(crop1024,resize256)
- Validation: w/o outliers GroupKFold
- resnet34
- MSELoss, dice and IOU (oss=0.00179, dice=0.6270, F1=0.9856, iou=0.8142)
- Augmentations: aug(randombrightness0.2,scale0.5)
- Learning rate: (1e-4:1e-6)
- 20epochs

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2779868%2F4d84f42553ac59551b480d883ad8f33b%2Fvalid_pred.png?generation=1571146402846083&amp;alt=media =300x*)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2779868%2F9c032decbf330957fd2b25c6a34a73bd%2FScreenshot%20from%202019-10-15%2011-05-12.png?generation=1571146515196023&amp;alt=media =500x*)


# Classification

The classification model was a **resnet18**, pretrained on ImageNet, with the input being a fixed *256x256* pixel area, scaled down to *128x128*, centered at the (predicted) center of the character. 
The training data included a *background class*, whose training examples were random 256x256 crops of the pages with no labelled characters. 
Training was done using the **fastai** library, with [standard fastai transforms](https://docs.fast.ai/vision.transform.html#get_transforms) and MixUp. 
This model achieved a Classification accuracy of **94.6%** on a validation set (20% of the train data, group split by book).

# Augmentations

Like @lopuhin  said: *I'm using standard augmentations from https://github.com/albu/albumentations/ library, including adjusting colors that helps simulate different paper styles*

&gt; Can you tell me wich one is the real one?

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2779868%2F89c2cd2e945352655b1932b8d6ce1378%2Fimage.png?generation=1571146446903717&amp;alt=media =500x*)

**Code**

```
import albumentations

colorize = albumentations.RGBShift(r_shift_limit=0, g_shift_limit=0, b_shift_limit=[-80,0])

def color_get_params():
    a = random.uniform(-40, 0)
    b = random.uniform(-80, -30)
    return {"r_shift": a,
            "g_shift": a,
            "b_shift": b}

colorize.get_params = color_get_params

aug = albumentations.Compose([albumentations.RandomBrightnessContrast(contrast_limit=0.2, brightness_limit=0.2),
                              albumentations.ToGray(),
                              albumentations.Blur(),
                              albumentations.Rotate(limit=5),
                              colorize
                             ])
```

# Ensemble

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2779868%2F3d45fceb5c94db4071d6ef4e53990e1b%2Fensemble.jpg?generation=1571162716740190&amp;alt=media)

We had a problem... our centers weren't ordered! so in order to improve the accuracy and delete *false positives* we thought in the following ensemble method.
For the image IMG we take the most external centers from 3 predictions: 
```
(xmin, ymin), (xmin, ymax), (xmax,ymin), (xmax,ymax)
``` 
At the picture this boxes are represented by 3 different colours (yellow, blue, red). 
Finally, we take the **intersection** of those 3 boxes, the black rectangle defined as (X,Y,Z,W), and we drop all the centers out of the black box! with this technique we could eliminate artifacts like predictions at the edges.
I have to say that the idea is cool, but I found 2 bugs and this technique didn't work properly :(

# Pseudolabels

We realized that train had only **276** with no-chars and we thought that was the reason why our model had so many problems with drawings. 
The solution? we set the as threshold= 5 chars. All the predictions with &lt;=5 chars where used as pseudolabels with labels= *NaN*.

# Bonus

A samurai with 3 swords... that emblem... this reminds me to something :)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2779868%2Fd7568f09270098f7a80994266db642e0%2Fkozuki.jpg?generation=1571164389635754&amp;alt=media)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2779868%2F7989d65dc8ad606d2cfa51dc08fd87d5%2FFamiglia_Kozuki_simbolo.webp?generation=1571164245190855&amp;alt=media =100x*)
