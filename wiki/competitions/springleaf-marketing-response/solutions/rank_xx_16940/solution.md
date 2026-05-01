# Blended sklearn classifiers, 0.7929 on LB

- **Author:** Loknar
- **Date:** 2015-10-10T12:31:04.703Z
- **Topic ID:** 16940
- **URL:** https://www.kaggle.com/competitions/springleaf-marketing-response/discussion/16940

**GitHub links found:**
- https://github.com/Strateus/dionis

---

I've made some code, which randomly selects predefined classifiers and optimize on blend AUC score. The code can be found here: https://github.com/Strateus/dionis .
You need to preprocess yourself, but with minimum preprocessing and about 100 randomly selected classifiers from sklearn (RF, GB, ET, Ada) with randomly sampled parameters blended by LogReg it gave me 0.7929 on LB (about 0.7940 locally).