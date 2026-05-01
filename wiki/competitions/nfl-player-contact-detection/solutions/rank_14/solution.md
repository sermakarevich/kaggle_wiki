# 14th Place Solution

- **Author:** kurupical
- **Date:** 2023-03-02T00:22:07.663Z
- **Topic ID:** 391609
- **URL:** https://www.kaggle.com/competitions/nfl-player-contact-detection/discussion/391609

**GitHub links found:**
- https://github.com/kurupical/nfl_contact_detection

---

First of all, I would like to thank our hosts for organizing the competition.
It was a task I've never solved before, and it was both educational and a lot of fun trying different approaches!

# Summary
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1146523%2Fe323a35a9255e8e50131807aa19b56ef%2Fsolution.png?generation=1677715798541475&alt=media)

# Model Detail
## 3D-CNN (cv: 0.770)
- backbone: r3d_18 (from torchvision: https://pytorch.org/vision/stable/models/generated/torchvision.models.video.r3d_18.html#torchvision.models.video.R3D_18_Weights)
- use 63 frames(20fps)
- predict 19 steps
- train every 9 steps
- StepLR Scheduler(~2epochs: lr=1e-3/1e-4)

## 2.5D3D-CNN (cv: 0.768)
- Almost same as DFL's 1st solution by Team Hydrogen (https://www.kaggle.com/competitions/dfl-bundesliga-data-shootout/discussion/359932)
- backbone: legacy_seresnet34
- use 123 frames(20fps)
- predict 3 frames
- down sampling (g: 10%, contact: 30%)
- label smoothing (0.1-0.9)

## Both 3D, 2.5D3D
- Linear layers for g and contact
```python
# x: (bs, cnn_features)
x_contact = model_contact(x)  # (bs, n_predict_frames)
x_g = model_g(x)  # (bs, n_predict_frames)
not_is_g = (is_g == 0)
x = x_contact * not_is_g + x_g * is_g  # (bs, n_predict_frames)
```
- output 3 prediction and calculate loss: only sideline, only endzone, concat sideline-endzone feature.
```python
# pseudo code
def forward(self, x_sideline_image, x_endzone_image):
  x_sideline = cnn(x_sideline_image) 
  x_endzone = cnn(x_endzone_image)
  return fc(torch.cat([x_sideline, x_endzone])), fc_sideline(x_sideline), fc_endzone(x_endzone)
```

## LGBM (cv: 0.740)
- about 1100 features
- feautres
    - player's distance (tracking, helmet)
    - lag, diff
    - top_n nearest player's distance (n: parameters)
    - number of people within distance n (n: parameters)
- groupby
    - game_play
    - is_g
    - is_same_team
    - number of people within distance n 

## ensemble
Weighted ensemble, G and contact respectively.

## What worked for me
- image preprocessing
  - draw bbox -> draw bbox and paint out
  - use 2 colors(g, contact) -> use 3 colors(g, same team contact, different team contact)
  - crop the image with keeping the aspect ratio
  ```python
  bbox_left_ratio = 4.5
  bbox_right_ratio = 4.5
  bbox_top_ratio = 4.5
  bbox_down_ratio = 2.25
  for col in ["x", "y", "width", "height"]:
      df[col] = df[[f"{col}_1", f"{col}_2"]].mean(axis=1)
  df["bbox_size"] = df[["width", "height"]].mean(axis=1)
  df["bbox_size"] = df.groupby(["view", "step", "game_play"])["bbox_size"].transform("mean")

  series = df.iloc[0]  # sample
  left = int(series["x"] - series["bbox_size"] * bbox_left_ratio)
  right = int(series["x"] + series["bbox_size"] * bbox_right_ratio)
  top = int(series["y"] + series["bbox_size"] * bbox_top_ratio)
  down = int(series["y"] - series["bbox_size"] * bbox_down_ratio)
  img = img[down:top, left:right]
  img = cv2.resize(img, (128, 96))
  ```
  
- StepLR with warmup scheduler
- label smoothing (worked for 2.5D3D, but not worked for 3D)

## What not worked for me
- Transformers
  - use top 100~400 features of lgbm feature importances
  - tuned hard but got cv 0.02 lower than lgbm.
- 2D->1D CNN
  - contact score is same as 2.5D3D, 3D but very poor G score in my work.
- interpolate bbox


## Other
- tools: I make tools to investigate wrong inference and make a hypothesize to improve score.
https://github.com/kurupical/nfl_contact_detection/blob/master/58218_003210_contact_0.506591796875_score0.0_H23_V10.gif
