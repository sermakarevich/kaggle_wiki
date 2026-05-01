# 1st Place Solution. Sequential model wins

- **Author:** SeuTao
- **Date:** 2019-11-14T00:04:37.180Z
- **Topic ID:** 117210
- **URL:** https://www.kaggle.com/competitions/rsna-intracranial-hemorrhage-detection/discussion/117210

**GitHub links found:**
- https://github.com/SeuTao/RSNA2019_1st_place_solution

---

The key module of our pipeline is a sequence model. It works well and there is no shakeup.
Code : https://github.com/SeuTao/RSNA2019_1st_place_solution

# Overview
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F1025985%2F550d2dfb85771f93e0f2c8f1dbc2f62c%2Fsequence%20model%20with%20big%20bar%20align.png?generation=1574528142297990&amp;alt=media)

# 2D CNN Modeling

**Data pre-processing &amp; augmentation**
Our team has three 2d classifier pipelines. The three pipelines share different input settings (3 channels):
```
1. Single sclice with 3 windows.
2. Spatially adjacent 3 slices with one window.
3. Combination of 1 and 2: Spatially adjacent 3 slices with three windows.
```
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F1025985%2Fd22fed8b4fba54c637627bacb41666ad%2F2019-11-24%203.51.01.png?generation=1574582336956604&amp;alt=media)

The windows we use are:
```
Brain Window[40, 80],
Subdural Window[80, 200],
Bone Window[600, 2800]
```
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F1025985%2F93bbbae12be594c19554a35956fe85be%2F1.png?generation=1574581640882170&amp;alt=media)

Augmentations:
- Random ShiftScaleRotate
- Random resize crop 
- Random HFlip

Training strategy
- Randomly sample images form different SeriesInstanceUID
- Each epoch was trained on 4 times SeriesInstanceUIDs
- Adam optimiser with cycle learning rate (5e-4~1e-5)

# Sequence Model Development

**Sequence model 1:  MLP + LSTM** 
Input: 
- Slice embeddings from multi models (num_models*feature dim) 
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F1025985%2Fcdc6c8d3af12a81695dd50da3d930cb8%2Fsequence%20model%201.png?generation=1574645166546352&amp;alt=media)


**Sequence model 2:  1d CNN + LSTM**
Input: 
- Logits from multi 2D CNN models (num_models*6 class output) 
- Logits from sequence model 1 (6 class output) 
- Meta info (Position)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F1025985%2F4b20e615b4331031628e2b27f5a9ddf2%2F2.png?generation=1574582851737685&amp;alt=media)
