# 86th place solution, with full source code of keras-yolo3

- **Author:** Jiun-Kuei Jung
- **Date:** 2018-09-02T12:08:35.803Z
- **Topic ID:** 64796
- **URL:** https://www.kaggle.com/competitions/google-ai-open-images-object-detection-track/discussion/64796

**GitHub links found:**
- https://github.com/jkjung-avt/keras-yolo3

---

This is the first Kaggle competition I formally participated in. I used a Keras implementation of YOLOv3 on the problem. Limited by time and GPU resources, I did not do particularly well in the end. My final private leaderboard score is only 0.16889 (86th place).

Anyway, I wrote a blog post about what I've learned from this competition. And I'm willing to share all source code I used to work on the problem. That includes:

* code to convert Open Images dataset annotations to YOLOv3 format.
* use of LRFinder to find better learning rate ranges for training the model.
* use of Cyclic Learning Rate (CLR) scheduler.
* use of SGDAccum to accumulate gradients over multiple batches (which is not formally supported by Keras). 
* code to test, visualize and verify the trained YOLOv3 model.
* code to generate the csv files for Kaggle submission.

Hopefully, the code could benefit other people who are new to Kaggle competitions. You could find links to my blog post and GitHub repo below.

[Kaggle 2018 Google AI Open Images - Object Detection Track][1]

[jkjung-avt/keras-yolo3][2]

  [1]: https://jkjung-avt.github.io/kaggle-open-images/
  [2]: https://github.com/jkjung-avt/keras-yolo3