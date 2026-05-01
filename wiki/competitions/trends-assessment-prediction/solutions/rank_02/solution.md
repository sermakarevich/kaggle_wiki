# 2nd place solution

- **Author:** ONODERA
- **Date:** 2020-06-30T02:52:17.510Z
- **Topic ID:** 162765
- **URL:** https://www.kaggle.com/competitions/trends-assessment-prediction/discussion/162765
---

First of all, thanks to the competition organizers for interesting and leak-free competition!
And  congrats to winners!

# Overview
My solution is 2nd stage stacking, and then applied weight optimization.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F317344%2F4117c544c79b1e8f34a3b8287e07f0a7%2F2nd%20place%20pipeline.png?generation=1593488007825961&amp;alt=media)


# OOF correlation heatmap
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F317344%2Fa4f1dddd12d18ef0d623d34af62cea07%2FOOF%20corr%20hm.png?generation=1593484113552540&amp;alt=media)

These names stands for below
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F317344%2F625b974272f82c8b1f52da3036664979%2Foofs.png?generation=1593484633888789&amp;alt=media)


# Findings
- SVM and linear model works well in tabular data, but tree-based model doesn’t work as well as KNN
- 3D ResNet18 is best CNN here for me. Comparing to that, ResNet50, ResNext50, ResNext101 doesn’t work well.
- Splitting 3D fMRI into 3~6 pieces gave me boost, but 8 pieces are useless.
- I'm loved by 2nd place

# Appendix
脳 means brain in Japanese, and pronounced / nou /, so **脳 brainer** stands for **No Brainer**.
Actually I joined this competition 2 weeks ago.