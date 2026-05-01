# Best single model CV-LB

- **Author:** DrHB
- **Date:** 2022-04-23T00:19:21.867Z
- **Topic ID:** 320692
- **URL:** https://www.kaggle.com/competitions/uw-madison-gi-tract-image-segmentation/discussion/320692

**GitHub links found:**
- https://github.com/Project-MONAI/MONAI

---

just starting common topic about `CV` and `LB` correlation of best single model. I will go first:

```
framework: torch
model: B0
split: by patient (80, 20)
epoch: 20
schedule: Cosine (1 epoch warm up)
LR: 1e-3
Image Size : (224, 224)
Aug: Rotate (-60, 60), Flips
Competition Metric: 0.871
LB Score: 0.828
```

There seems to be a big gap between my CV and LB

