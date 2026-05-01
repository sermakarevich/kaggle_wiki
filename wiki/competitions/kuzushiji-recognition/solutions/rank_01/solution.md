# 1st place solution

- **Author:** tascj
- **Date:** 2019-10-15T11:47:00.913Z
- **Topic ID:** 112788
- **URL:** https://www.kaggle.com/competitions/kuzushiji-recognition/discussion/112788

**GitHub links found:**
- https://github.com/tascj/kaggle-kuzushiji-recognition

---

Thanks for this interesting challenge, and congrats to winners.

My solution is straightfoward. Not much beyond a detection baseline.

Cascade R-CNN with:
* Strong backbones
* Multi-scale train&amp;test

Due to limited GPU memory, models were trained on 1024x1024 crops and tested on full images(with a max size limit).

LB score 0.935 with:
* HRNet w32
* train scales 512~768
* test scales [0.5, 0.625, 0.75]

LB score 0.946 with:
* HRNet w32
* train scales 768~1280
* test scales [0.75, 0.875, 1.0, 1.125, 1.25]

Ensembling HRNet\_w32 and HRNet\_w48 results -&gt; 0.950.


Code: https://github.com/tascj/kaggle-kuzushiji-recognition

Trained weights: https://github.com/tascj/kaggle-kuzushiji-recognition/releases