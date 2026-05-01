# Open-sourcing my final submission kernel

- **Author:** Liao
- **Date:** 2020-08-13T08:10:57.233Z
- **Topic ID:** 174334
- **URL:** https://www.kaggle.com/competitions/global-wheat-detection/discussion/174334
---

Without knowing what the final result would be, I've decided to open-source one of my final submission kernels. It is a combination of two EfficientDet-D6 models with pseudo-labeling.

First model: EfficientDet-D6, pretrained with coco, trained 1st round with original data, second round with cleaned jigsaw data and STAC procedure (\lambda_1 = 0.6, \lambda_2 = 0.4)

Second model: EfficientDet-D6, pretrained with coco, trained 1st round with original data, second round with cleaned jigsaw data and SplitBatchNorm from the AdvProp paper (splits = 2)

the kernel is available here: https://www.kaggle.com/alexanderliao/effdet-d6-pl-s-bn-r-bb-a3-usa-eval-94-13-db

the cleaned jigsaw dataset is here: https://www.kaggle.com/alexanderliao/wheatfullsize ; I fused all boxes over the edge by an automatic procedure. This brought about a significant change in model performance.

I also re-labeled the SPIKE dataset with a weaker model here because I thought the original quality was too poor: https://www.kaggle.com/alexanderliao/spike-pseudolabel . I did not succeed in incorporating them into my pipeline.

