# 3rd place solution, the simplest way is the best way (full training/inference code)

- **Author:** Shujun
- **Date:** 2021-05-11T01:13:57.947Z
- **Topic ID:** 238013
- **URL:** https://www.kaggle.com/competitions/hubmap-kidney-segmentation/discussion/238013

**GitHub links found:**
- https://github.com/Shujun-He/Hubmap-3rd-place-solution

---

Congrats to everyone who participated in this competition! It's been a roller coaster of emotions for me. Thanks to the organizers for hosting an interesting competition with meaningful data. I also would like to specially thank @iafoss without his starter notebooks, I would never have been able to do anything here, since I've never worked on segmentation before. BTW, congrats on getting one step closer to gm! It seems like we have both been doing ok in this shakeup business

Near the end of the competition, I was getting really tilted by the labeling issues, thinking nothing could be done. But i didn't want to give up either, so I took the path of just doing the simplest things which I think would generalize as well as possible. Here I will discuss the most important details and also release all code used to produce the final result. 

Full training code: https://github.com/Shujun-He/Hubmap-3rd-place-solution/
Inference code (forked from @iafoss) https://www.kaggle.com/shujun717/hubmap-3rd-place-inference?scriptVersionId=62198789

# Preprocessing
We used reduce=2, and sz=1024 in our final ensemble. The notebook we used was originally released by iafoss: https://www.kaggle.com/iafoss/256x256-images

# Augmentation
We used cutout in all our training:

```python
def cutout(tensor,alpha=0.5):
    x=int(alpha*tensor.shape[2])
    y=int(alpha*tensor.shape[3])
    center=np.random.randint(0,tensor.shape[2],size=(2))
    #perm = torch.randperm(img.shape[0])
    cut_tensor=tensor.clone()
    cut_tensor[:,:,center[0]-x//2:center[0]+x//2,center[1]-y//2:center[1]+y//2]=0
    return cut_tensor 
```

In addition, we used the following albumentation augmentations:

```python
def get_aug(p=1.0):
    return Compose([
        HorizontalFlip(),
        VerticalFlip(),
        RandomRotate90(),
        ShiftScaleRotate(shift_limit=0.0625, scale_limit=0.2, rotate_limit=15, p=0.9,
                         border_mode=cv2.BORDER_REFLECT),
        OneOf([
            ElasticTransform(p=.3),
            GaussianBlur(p=.3),
            GaussNoise(p=.3),
            OpticalDistortion(p=0.3),
            GridDistortion(p=.1),
            IAAPiecewiseAffine(p=0.3),
        ], p=0.3),
        OneOf([
            HueSaturationValue(15,25,0),
            CLAHE(clip_limit=2),
            RandomBrightnessContrast(brightness_limit=0.3, contrast_limit=0.3),
        ], p=0.3),
    ], p=p)

```


# Models
Starting from iafoss's starter notebooks and changing them to pure pytorch with heavier augmentation, I ensembled 2  sets of 5-fold models: one with resnext50 and one with resnext101. Effnets have never worked for me, and here that trend continues. Not much more could be said here tbh.

# Inference
We used something we called expansion tiles but only during inference, which my teammate jj originally came up with in the PANDA competition. You can see how this is done in our inference notebook and also in the graphic below. The basic idea is to eliminate edge effects. To achieve this, for each tile we run the model on, we expand the tile by a certain number of pixels in all 4 directions, but only use the center region's predictions which do not have edges. Effectively there are no edge effects. For the threshold, I decided to simply use 0.5 to minimize any sort of bias the training data might have.

![](https://raw.githubusercontent.com/Shujun-He/Hubmap-3rd-place-solution/main/expansion_tiles.PNG)



I wrote this very quickly since I'm eager to share my results/code, so lmk if you have any questions.
