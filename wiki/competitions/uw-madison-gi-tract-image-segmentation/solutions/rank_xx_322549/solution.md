# 2.5D Image Training (LB:0.86+)

- **Author:** Awsaf
- **Date:** 2022-05-02T19:48:12.847Z
- **Topic ID:** 322549
- **URL:** https://www.kaggle.com/competitions/uw-madison-gi-tract-image-segmentation/discussion/322549
---

# 2.5D Image
<img src="https://i.ibb.co/sgsPf4v/Capture.png">
<img src="https://i.ibb.co/KKtZ7Gn/Picture1-3d.png" width=500>

Even though we can do easy straight-forward 2D training, we can utilize ct slices for extra depth information. For example, we can stack consecutive slices of the scans to get a 3D volume. But one of the reasons why I'm inferring them as 2.5D is that we'll be training 3D images like 2D images. Those who haven't come across this method may get confused at first but let me explain. When we train 2D images like RGB images we actually pass a 3D tensor ex:`[None, channel, height, width]` to a model. For PyTorch, the last two dimensions are spacial(height & width) and the first one is the **channel** dimension. Now for the ct image, we don't have any channel information so we can use that dimension to **stack multiple ct scans as channels and train them as 2d images**. This method has some cool advantages over 3D training, for instance (low GPU/memory cost, easier pipeline, easier augmentation, easier inference, many open-source models, and so on). In my notebook, I've stacked 3 slices with stride=2, you can check the demo image above for example. It kinda looks like **3d movie scene in the theatre**. 

> This method currently results in good lb & cv scores perhaps due to extra **depth information** that we're feeding it through stacking multiple consecutive slices in channels. In my notebook [here](https://www.kaggle.com/awsaf49/uwmgi-2-5d-train-pytorch/), instead of resizing images, I simply did padding to keep the aspect ratios the same and avoid data loss. So the image size for training is `320x384`.

##  Links
📌 **2.5D**:
* Train: [UWMGI: 2.5D [Train] [PyTorch]](https://www.kaggle.com/awsaf49/uwmgi-2-5d-train-pytorch/)
* Infer: [UWMGI: 2.5D [Infer] [PyTorch]](https://www.kaggle.com/awsaf49/uwmgi-2-5d-infer-pytorch/)(LB: 0.86+)
* Data: [UWMGI: 2.5D stride=2 Data](https://www.kaggle.com/code/awsaf49/uwmgi-2-5d-stride-2-data/)
* Dataset: [UWMGI: 2.5D stride=2 Dataset](https://www.kaggle.com/datasets/awsaf49/uwmgi-25d-stride2-dataset)

## Some Useful Links

📌 **UNet**:
* Train: [UWMGI: Unet [Train] [PyTorch]](https://www.kaggle.com/code/awsaf49/uwmgi-unet-train-pytorch/)
* Infer: [UWMGI: Unet [Infer] [PyTorch]](https://www.kaggle.com/code/awsaf49/uwmgi-unet-infer-pytorch/)(LB:0.84+)

📌 **MMDetection**:
* Train: [UWMGI: MMDetection [Train]](https://www.kaggle.com/code/awsaf49/uwmgi-mmdetection-train)

## WandB
<img src="https://i.ibb.co/KjVyR3M/wandb-ss.png">


All of the training notebooks above come with **WandB** integration. Hence you can monitor all your training at ease.

I hope you find these materials useful. Happy Kaggling :)

