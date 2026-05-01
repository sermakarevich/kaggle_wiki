# New Luminide template: LB score 0.867

- **Author:** Anil Thomas
- **Date:** 2022-05-25T22:59:30.260Z
- **Topic ID:** 327166
- **URL:** https://www.kaggle.com/competitions/uw-madison-gi-tract-image-segmentation/discussion/327166

**GitHub links found:**
- https://github.com/luminide/example-gi-tract
- https://github.com/luminide/general

---

I have open sourced [my solution](https://github.com/luminide/general/discussions/7). With no further tuning, it should get a score around the top 10% mark on the current leaderboard. Refer to sweep.yaml for other possible backbones and model settings.

This solution uses the SMP library created by fellow kaggler @pavel92. After struggling to use the detectron2 library for this competition, SMP was like a breath of fresh air. All library writers could learn a few lessons from the clean API design of SMP.

If you are not using [**Luminide**](https://luminide.com) (you should!), use this [github repo](https://github.com/luminide/example-gi-tract).

My solution uses the [2.5D approach](https://www.kaggle.com/code/awsaf49/uwmgi-2-5d-train-pytorch) proposed by @awsaf49 . Instead of stacking 3 slices with a stride of 2, I am using 5 contiguous slices (labels from the middle slice are used to train). I have only tried the FPN model available in the SMP library. It is easy to try other models like Unet or DeepLabV3 by editing the config.yaml file. If anyone tries other models, please post your results.

Some cherry-picked examples below:
![](https://raw.githubusercontent.com/anlthms/image-repo/main/gi-tract/example0.png)
![](https://raw.githubusercontent.com/anlthms/image-repo/main/gi-tract/example1.png)
![](https://raw.githubusercontent.com/anlthms/image-repo/main/gi-tract/example4.png)
