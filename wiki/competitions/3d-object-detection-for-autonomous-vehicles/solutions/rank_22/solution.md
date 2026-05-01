# 22th place solution

- **Author:** toshi_k
- **Date:** 2019-11-27T11:11:56.263Z
- **Topic ID:** 119220
- **URL:** https://www.kaggle.com/competitions/3d-object-detection-for-autonomous-vehicles/discussion/119220

**GitHub links found:**
- https://github.com/toshi-k/kaggle-3d-object-detection-for-autonomous-vehicles

---

Hi Everyone,

Ending final validation, I share my solution.
I converted points clouds into RGB images and applied simple SSD (Single Shot Multibox Detector).
The Brightness corresponds to the density of clouds, and the Hue corresponds to the weighted center of z-position.

Code: https://github.com/toshi-k/kaggle-3d-object-detection-for-autonomous-vehicles

![conceptual diagram][1]

  [1]: https://raw.githubusercontent.com/toshi-k/kaggle-3d-object-detection-for-autonomous-vehicles/master/img/concept.png