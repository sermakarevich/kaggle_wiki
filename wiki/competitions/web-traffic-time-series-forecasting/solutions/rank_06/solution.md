# 6th-Place Solution Overview

- **Author:** sjv
- **Date:** 2017-09-12T20:22:02.450Z
- **Topic ID:** 39370
- **URL:** https://www.kaggle.com/competitions/web-traffic-time-series-forecasting/discussion/39370

**GitHub links found:**
- https://github.com/sjvasquez/web-traffic-forecasting

---

I didn't have too much time to work on this competition, but I was able to implement a convolutional model that produces reasonable predictions.  Unfortunately I didn't have time to properly handle nans, so all my forecasts on pages that ended with a nan are total garbage.   Most of the other forecasts look good for the most part.  On the whole though, I think this was a very promising approach to this problem.  I've posted my code along with a more thorough description of the model on github:  https://github.com/sjvasquez/web-traffic-forecasting.