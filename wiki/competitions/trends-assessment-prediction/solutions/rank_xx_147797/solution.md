# Pure 3DConvNet baseline based on MONAI and MedicalNet [0.167 LB] 

- **Author:** SeuTao
- **Date:** 2020-05-01T21:47:29.233Z
- **Topic ID:** 147797
- **URL:** https://www.kaggle.com/competitions/trends-assessment-prediction/discussion/147797

**GitHub links found:**
- https://github.com/SeuTao/RSNA2019_Intracranial-Hemorrhage-Detection

---

TReNDS Neuroimaging competition provides 3D spatial maps of fMRI for us, It's interesting to see how CNN can perform in this challenge. I have prepared a 3D ConvNet baseline based on Tencent MedicalNet and [MONAI framework](https://monai.io/) which provides a series of 3D-ResNet pre-trained models and domain-optimized foundational capabilities for developing healthcare imaging training workflows. I trained a [3D-Resnet10 from scratch](https://github.com/SeuTao/RSNA2019_Intracranial-Hemorrhage-Detection/tree/master/3DNet)  with 5 fold cross validation which reached 0.167 public LB. I'll continue to polish the pure 3D ConvNet solution (train on spatial maps only) for this dataset (training with pretrained models; data augmentations; deep models; sota network structures;). I hope you will enjoy the competition! 

[Code and pretrained models on Github](https://github.com/SeuTao/RSNA2019_Intracranial-Hemorrhage-Detection/tree/master/3DNet)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F1025985%2Fd6ba9b022899833b38315bfa6862e954%2F2020-05-02%205.39.30.png?generation=1588369397705799&amp;alt=media)
