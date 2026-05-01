# 2nd place summary

- **Author:** nvnn
- **Date:** 2021-08-10T01:47:06.210Z
- **Topic ID:** 263674
- **URL:** https://www.kaggle.com/competitions/siim-covid19-detection/discussion/263674

**GitHub links found:**
- https://github.com/nvnnghia/siim2021

---

Thanks to SIIM, FISABIO, RSNA and Kaggle for hosting this interesting competition. I am grateful to my teammates @steamedsheep @haqishen @dvtoan7997 and @underwearfitting all did a very good job and finally we finished in 2nd place. 

*The following is our approach to this competition.*

**Study level:** we mainly work on 2 pipelines and then ensemble.

***Pipeline 1:*** NFnet, Cait: eca_nfnet_l1, eca_nfnet_l2, dm_nfnet_f2, dm_nfnet_f3, cait_xs24_384.
- Pretraining on NIH dataset: Similar to other team, pre-training improves our CV and LB
- 5 class classification: we added none as a 5th class.
- We didn’t use aux heads in this pipeline since it does not improve our CV score.
- To add diversity we use different preprocessing methods (histogram equalization, ben’s preprocessing, and adding a lung segmentation channel) and different model architectures: 
- No external data
- All model are trained at 384x384

***Pipeline 2:*** EfficientnetV2m 
- Use segmentation aux head
- To add diversity we use 5 different augmentation, 4 models trained with external data and BCE loss, 5 models training with CE loss.
- Model are trained at 512x512.

**Image level**
***None:*** We ensemble none probability from 3 sources.
- 2 class classification model to detect none
- None probability from pipeline 1.
- Negative probability from pipeline 2.

***Opacity:***
- Yolov5: we use 5 different backbone (resnet52, resnet101, yolov5m, yolov5x, eca_nfnet_l0). All models are train at 384x384
- YoloX: We use 2 backbone (yolox-m and yolox-d). Model are trained at 384x384
- EffDet D5: trained at 512x512

#Result
**Study Level**
Pipeline| CV| Public LB 
--- | --- | --- 
Pipeline 1| 0.596 | 0.406
Pipeline 2| 0.598 | 0.407
Ensemble| 0.604| 0.410

**None**
Pipeline| CV| Public LB 
--- | --- | --- 
Ensemble| 0.822| 0.134

**Opacity**
Pipeline| CV| Public LB 
--- | --- | --- 
yolov5| 0.56| 0.098
yolox| 0.55| -
effdetD5| 0.53| 0.093
Ensemble| 0.59| 0.100

**Final submission**
Pipeline|None CV|opacity CV|study level CV| CV| Public LB | Private LB 
--- | --- | --- | --- | --- | --- 
ensemble| 0.82| 0.59| 0.604| 0.636| 0.645| 0.634

#Source code: 
* Training: https://github.com/nvnnghia/siim2021
* Inference: https://www.kaggle.com/nvnnghia/siim2021-final-sub2
