# MMsegmentation end-to-end notebook

- **Author:** Carno Zhao
- **Date:** 2022-05-09T09:36:36.093Z
- **Topic ID:** 323921
- **URL:** https://www.kaggle.com/competitions/uw-madison-gi-tract-image-segmentation/discussion/323921

**GitHub links found:**
- https://github.com/CarnoZhao/Kaggle-UWMGIT

---

One month after competition started, there is almost no mmsegmentation codes sharing.

Although from my own experiments, simple Unet from `segmentation_models_pytorch` performs pretty good in this medical segmentation task. It is undeniable that `mmseg` is a strong tool to do hyperparameter tuning with its various configs.

Thus I made a mmseg end-to-end notebook for you all, based on my own `mmseg` code github repo, in which I have added some codes for this multi-channel label segmentation. 

Besides, I also integrated `segmentation_models_pytorch`'s Unet in my `mmseg`, for a unified training pipeline when doing model comparison, located in `./mmseg/models/segmentors/smp_models.py`.

This notebook is **only a simple baseline**. It used `smp.Unet` with efficientnet-b0, 2.5d data, simple augs and trained with 1000 iters. You need larger backbone, larger image size, at least 20k iters training and more augs to get a good score.

My single model submission scored 0.878 also used this code (trained on my own machine).

**[Notebook]** [https://www.kaggle.com/code/carnozhao/uwmgit-mmsegmentation-end-to-end-submission](https://www.kaggle.com/code/carnozhao/uwmgit-mmsegmentation-end-to-end-submission)

**[Github repo]** [https://github.com/CarnoZhao/Kaggle-UWMGIT](https://github.com/CarnoZhao/Kaggle-UWMGIT)

😃Please gimme a star or an upvote if you like!