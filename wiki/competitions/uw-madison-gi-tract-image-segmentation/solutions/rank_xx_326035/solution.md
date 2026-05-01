# TransUNet + 2.5D Training [TF] | Transformer Vs CNN?

- **Author:** Awsaf
- **Date:** 2022-05-19T19:32:49.773Z
- **Topic ID:** 326035
- **URL:** https://www.kaggle.com/competitions/uw-madison-gi-tract-image-segmentation/discussion/326035

**GitHub links found:**
- https://github.com/kenza-bouzid/TransUnet
- https://github.com/awsaf49/TransUNet-tf

---

Hi everyone, just published a notebook on **TransUNet** and **2.5D Training** using TensorFlow. In this notebook I have demonstrated both **2.5D training** and how to perform **Segmentation** tasks using `.tfrecord` and `tf.data`. 

## Notebooks:
📌 **2.5D-TransUNet**:
* Train: [UWMGI: TransUnet 2.5D [Train] [TF]](https://www.kaggle.com/awsaf49/uwmgi-transunet-2-5d-train-tf)

📌 **Data/Dataset**:
* Mask-Data: [UWMGI: Mask Data](https://www.kaggle.com/code/awsaf49/uwmgi-mask-data)
* Data: [UWMGI: 2.5D TFRecord Data](https://www.kaggle.com/code/awsaf49/uwmgi-2-5d-tfrecord-data)
* Dataset: [UWMGI: 2.5D TFRecord Dataset](https://www.kaggle.com/datasets/awsaf49/uwmgi-25d-tfrecord-dataset)

## 2.5D Training
In a nutshell, **2.5D Image Training** is the training of **3D** image like **2D** Image. To learn more about **2.5D Training** please refer to my discussion post [here](https://www.kaggle.com/competitions/uw-madison-gi-tract-image-segmentation/discussion/322549)

<img src="https://i.ibb.co/sgsPf4v/Capture.png" width=700>
<img src="https://i.ibb.co/KKtZ7Gn/Picture1-3d.png" width=400>

## TransUNet
In a nutshell, this method shows how to convert a **UNet** into a so-called **TransUNet** by using a visual transformer (ViT) network in the encoder.

<img src="https://i.ibb.co/fkQ0D2B/Trans-UNet.png" width=600>

I was very curious about the performance of **Transformer** in the **Segmentation** task and from the initial experiments, it seems **Transformer** is outperforming **CNN** by nearly **2%** **batch** `dice_coef`. It could be due to the fact that CNN don't account for spatial relationships between objects This makes me wonder, will there be another **Transformer Vs CNN** battle? You can check out **WandB** [dashboard](https://wandb.ai/awsaf49/uwmgi-tf) for result,

<img src="https://i.ibb.co/R7vRQkH/result-w-b.png" width=600>

For **TransUNet** codbase, I have modified this [repo](https://github.com/kenza-bouzid/TransUnet) and published [TransUNet-tf](https://github.com/awsaf49/TransUNet-tf) repo to load the model more easily.

## Installation
```shell
pip install transunet
```
## Usage
```py
from transunet import TransUNet
model = TransUNet(image_size=224, pretrain=True)
```

