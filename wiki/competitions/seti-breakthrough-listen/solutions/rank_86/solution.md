# 86th - Bronze Medal - with Silver Gold Magic Explained

- **Author:** Chris Deotte
- **Date:** 2021-08-19T12:58:51.797Z
- **Topic ID:** 266534
- **URL:** https://www.kaggle.com/competitions/seti-breakthrough-listen/discussion/266534
---

# Exciting Competition!
What an interesting competition and difficult puzzle! Thank you Kaggle and SETI for hosting. I started this competition last Wednesday and worked hard every day. In this time, I closed CV LB gap from 0.125 to 0.104. I would have liked to have more time and continue the puzzle of closing the CV LB gap. Below is my journey over the past 7 days.

# My Model - CV 0.890 - LB 0.765 - GAP = 0.125 (Days 1-3)
Last Wednesday, Thursday, and Friday, I built dozens of my own models without reading public discussions nor notebooks. I was excited when my best model achieved CV 0.890 but surprised and disappointed when I submitted and received LB 0.765 🙁This was a 0.125 gap between CV and LB. Something is going on!

My best model used only "on" cadence in a spatial stack resized to 768x768 and fed into a EfficientNetB4 backbone. The only augmentation was horizontal flip and vertical flip. It used cosine learning schedule and 15 epochs.

# Alternative Ideas (Days 3-4)
At this point, I thought the gap was caused by new pattens in test data. So, on Friday and Saturday, i starting building more creative models that used more than just classify train patterns.
* Use "off" cadence train images as more `target=0`. Increased CV 0.003 but decreased LB 0.010
* Use "off" cadence test images as more `target=0`. Did not affect CV but decreased LB like 0.050!
* Use test pseudo labels. Decrease LB like 0.030!
* Train model to classify "train" image versus "test" image. So discard target column and use `test image as target=1` and `train image as target=0`. The hope was that this model would find any new patterns in test data because that would be the difference between train and test. To my surprise the model achieved CV 0.99 but LB was terrible 🙁
* Train model to classify "on" cadence `img[::2]` versus "off" cadence `img[1::2]`. So discard target column and use `cadence on as target=1` and `cadence off as target=0`. The advantage here is that we can train directly on test data without train data!
* Sliding window over "on" cadence and compute cosine similarity with sliding window over "off" cadence. Take minimum cosine similarity value over all crops of "off" cadence. Then take maximum (of these minimums) over all crops of "on" cadence. One advantage here is that we can apply this to test data without using train data!

My favorite model was the last which achieved LB 0.550 and did not use any train data. It simply compared crops of test image "on" cadence with crops of test image "off" cadence and searched for dissimilarity.

# Public Notebook - CV 884 - LB 0.779 - GAP = 0.105 (Days 5-6)
By Saturday, i was frustrated that I couldn't reach Bronze zone. How was everyone doing it?  

I began reading discussions and notebooks. I found @tuckerarrants amazing "SETI - Learned Image Resizing" notebook [here][1]. What impressed me most was that his **GAP was only 0.102**! His CV was 0.846 and his LB was 0.744. This was a smaller gap than my model. 

Without understanding why, I quickly ran his notebook locally with larger models and larger image sizes to secure bronze position. The following table are results for fold 0 only. 

Note that Tucker's notebook has a resize module before the EfficientNet, so we put `image_in` into the resize module and `image_out` comes out. We then feed `image_out` into the EfficientNet backbone:
| Backbone | Image In | Image Out |CV - fold 0 | LB - fold 0 |
| --- | --- | --- | --- | --- |
| EB3 | 512 | 256 | 0.859 | 0.764 |
| EB3 | 640 | 320 | 0.870 | 0.768 |
| EB3 | 768 | 384 | 0.870 | |
| EB3 | orig | 448 | 0.872 | |
| EB4 | 640 | 320 | 0.873 | 0.770 |
| EB4 | 768 | 384 | 0.872 | |
| EB4 | orig | 448 | 0.869 | |
| EB6 | 640 | 320 | 0.872 | 0.770 |
| Ensemble| | | 0.883 | 0.777 |

Then 5-Fold was LB 0.778 and post process got LB 0.779

# Nvidia 4xV100 GPUs
For the past few days, Nvidia V100 GPUs were running constantly to train the models in the table above. I am learning PyTorch and discovered a great trick [here][2]. Using Tucker's notebook, you can add 1 line of code to train PyTorch with multiple GPUs (for large backbones and batch sizes). Just replace the one line `model.to(device)` with the three lines:

    import torch.nn as nn
    model = nn.DataParallel(model)
    model.to(device)

That's it! With 1 line of code, we can train larger models and larger batch sizes by using multiple Nvidia GPU. 

# The Secret of Timm Backbones
Many people (including @dragonzhang) were confused why they could not train efficientnet B4 with Tucker's notebook. That is because timm does not contain an imagenet pretrained efficientnet B4. (So if you use `model_name='efficientnet_b4'` you train with a not-pretrained effnet) 

Timm only contains pretrains of EB4, 5, 6, 7 of the TF converted weights, `tf_efficientnet_b4`, `tf_efficientnet_b4_ns`, `tf_efficientnet_b4_ap`. The first is original efficient net, the next two are pretrained with noisy student and adv prop.  To view the full list of available timm pretrained backbones, type

    import timm
    from pprint import pprint
    model_names = timm.list_models(pretrained=True)
    pprint(model_names)

# Model Difference - Mysterious "S" Shape! (Day 7)
After securing bronze medal position, I began to investigate the CV LB gap again. Four hours before competition deadline, I plotted the difference between my model and public notebook model. I sorted by test images where the difference between my model prediction and public model prediction were greatest. To my surprise, I found a mysterious "S" shaped test pattern!

The image on the left is original comp test data "on" cadence vertical stack. With time on x axis and frequency on y axis. The second image is pixel histogram. The third image is "on" cadence with emboss, blur, and adaptive histogram equalization. (Filter code shown below) The fourth image (right image) is the "off" cadence.
 
    import cv2
    clahe = cv2.createCLAHE(clipLimit=16.0, tileGridSize=(8,8))
    # FILTERS FOR BETTER IMAGE DISPLAY
    img = np.vstack(cadence[::2,])
    img = img[1:,1:] - img[:-1,:-1] #emboss
    img -= np.min(img)
    img /= np.max(img)
    img = (img*255).astype('uint8')
    img = cv2.GaussianBlur(img,(5,5),0)
    img = clahe.apply(img)

Above the left image we see the public notebook prediction value. And above the third image we see my model's prediction value.

![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/ex1b.png)
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/ex2b.png)
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/ex3b.png)
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/ex4b.png)
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/ex5b.png)
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/ex6b.png)
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/ex7b.png)
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/ex8b.png)

# Post Process - LB +0.001 - GAP = 0.104 (Last 4 hours!)
With only 4 hours remaining, I trained a model on the images that my model and public notebook model disagreed most on. I then inferred the entire test data. For all images with `p>0.6`, I increased their submission prediction. This post processed closed the CV LB gap by `0.001` and increased LB by `0.001`. Thus there is something special about these "S" patterns!

# UPDATE - Mixup is the Silver Medal Magic!
After the comp ended, i have been continuing with experiments to determine why my original model's CV LB is large. It appears that mixup is very important to teach your model to generalize to test data which is different than the train data. It both closes the CV LB gap and boosts CV LB. 

Using 1 fold of EB4 and image size 768x768 with only Hflip, Vflip, and Mixup (alpha=3, max target). One can achieve Silver medal with public LB 0.786 and private LB 0.781. Notebook [here][5]. (Also important is large image size and large backbone).
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/mixup3.png)

# UPDATE - "S-shape" and "Remove Noise" is Gold Medal Magic!
To climb from Silver medal to Gold medal, we need to detect "s-shapes" and remove noise. The first place winning solution [here][3] explains how. Additionally, repeatedly using test pseudo labels also helps climb to top of Gold Medals! (and using old data before reset can help too).

# UPDATE - Grad Cam
I posted a discussion [here][6] about grad cam and a notebook [here][5] using grad cam. Using grad cam can help us understand what makes a particular image a `target=1`. For example, our model can make a test prediction and then circle what it thinks is causing a `target=1` prediction. The image below is 100% generated by code and no human labeling!
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/grad_cam_3.png)

[1]: https://www.kaggle.com/tuckerarrants/seti-learned-image-resizing?scriptVersionId=68644223
[2]: https://pytorch.org/tutorials/beginner/blitz/data_parallel_tutorial.html#create-model-and-dataparallel
[3]: https://www.kaggle.com/c/seti-breakthrough-listen/discussion/266385
[4]: https://www.kaggle.com/c/seti-breakthrough-listen/discussion/266513#1483010
[5]: https://www.kaggle.com/cdeotte/silver-medal-with-grad-cam-lb-0-780
[6]: https://www.kaggle.com/c/seti-breakthrough-listen/discussion/268314