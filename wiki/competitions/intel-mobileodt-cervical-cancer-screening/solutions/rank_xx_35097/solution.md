# Forum/Kernel based solution scoring 0.87401/0.83271

- **Author:** Mike Kim
- **Date:** 2017-06-22T06:18:26.190Z
- **Topic ID:** 35097
- **URL:** https://www.kaggle.com/competitions/intel-mobileodt-cervical-cancer-screening/discussion/35097
---

Here's a slightly modified public forum/kernel based solution that scores 0.87401/0.83271 (private/public)
Modifications include:
1) BatchNormalization
2) Bagging
3) A few more layers of Conv and Dense. 4) Slightly larger input image resize.
Should run in maybe an hour or so on AWS P2. Props to whoever made the original public leaderboard script.