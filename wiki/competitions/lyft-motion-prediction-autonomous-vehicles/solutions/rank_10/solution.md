# 10th place solution (vectornet)

- **Author:** bosskong
- **Date:** 2020-11-27T00:59:55.303Z
- **Topic ID:** 199711
- **URL:** https://www.kaggle.com/competitions/lyft-motion-prediction-autonomous-vehicles/discussion/199711
---

Thanks to Kaggle and Lyft for hosting the competition.
**Rule-base** is only my team name, but not a solution.😀

In this competition, I tested two papers from waymo & google research:
vector net:   https://arxiv.org/abs/2005.04259   (final solution)
tnt:                https://arxiv.org/abs/2008.08294  (hard to train, = =!)

vector net:
batch=1024, 1 * 1080 GPU + 8 core CPU, trained for 2 days
<=800 vectors

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F5513638%2Fdc1279adf7cddb1b4ad05a32e108d175%2F149.png?generation=1606437813920943&alt=media)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F5513638%2Fcb42ce425d35ec735107a2f2178e0985%2F12.png?generation=1606437866782123&alt=media)

tnt:
batch=128, 1 * 1080 GPU + 8 core CPU, trained for 0.5 day
<=800 vectors

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F5513638%2Fde8650eb8c219883afa0c64f65c51911%2Ftnt1.png?generation=1606438391638966&alt=media)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F5513638%2F97dd2340242bbc2ff9a1a8492b882d2e%2Ftnt2.png?generation=1606438403511527&alt=media)