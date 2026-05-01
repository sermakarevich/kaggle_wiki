# [LB 0.579] Yolov5(higher resolution) is all you need

- **Author:** sheep
- **Date:** 2022-01-13T13:33:15.507Z
- **Topic ID:** 300638
- **URL:** https://www.kaggle.com/competitions/tensorflow-great-barrier-reef/discussion/300638

**GitHub links found:**
- https://github.com/ultralytics/yolov5
- https://github.com/obss/sahi

---

Proper training of yolov5 can give decent score, will release train code later.
https://www.kaggle.com/steamedsheep/yolov5-is-all-you-need 👉

I release this merely due to that I find modifying several parameters(resolution, vflip and cutmix) then I can get a score looks good.  Higher resolution DO benefit small object's detection. you can try classifier like Heng's to boost score further.

Update:
Train notebook: https://www.kaggle.com/steamedsheep/yolov5-high-resolution-training
Since I overestimated the performance of P100 and 2T cpu in kaggle, to reproduce the score, you need change back the size to `3600` and epochs to 15. This setup will yield a 0.33 mAP@.5:.95 

Update 2:
I successfully kick myself out of the bronze zone, which is not my intention😭