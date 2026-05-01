# 6th place solution

- **Author:** DatNT
- **Date:** 2021-03-17T05:20:21.860Z
- **Topic ID:** 226616
- **URL:** https://www.kaggle.com/competitions/ranzcr-clip-catheter-line-classification/discussion/226616
---

I will publish the kernel first then write the solution later today when I have time ;)

key factors: image size, additional classes, auxiliary head training, self-distillation, and noisy student.

https://www.kaggle.com/moewie94/975-with-fixes


For this competition, I did not use segmentation mask information because I got quite a good local CV and public LB scores from early without it, and training with segmentation masks cost a lot of time and computation resources so I decided to leave it. I'm still wondering if I can have any boost if I dedicate time and efforts to train models with segmentation masks 😂

1. Image size: To be honest, I doubt if anyone can finish in the gold medal zone with anything less than 1024-by-1024. Firstly I do experiments with small image sizes (448-by-448) but after 1 month, I focused on 1024-by-1024 or bigger image sizes to get high scores. My final models use and collections of sizes (1024, 1280, 1344, and 1408) to improve diversification. I also try to fit as much model as possible into the ensemble and use big boys like efficient-net b6 and b7 😂
2. Additional classes: I do not train with no-ETT class and cross-entropy loss but I create 3 more classes: CVC present, NGT present, and ETT present. This improves the local CV score a little bit.
3. Auxilliary heads: To make training more efficient, I also add output layers to the intermediate blocks of the classification model and train them with the same ground truth as the final output layer (some guys call this the Supervision technique).
4. Self-distillation: I detach the output of deeper blocks and use them as extra ground-truth to train the shallower blocks (weight 0.5)
5. Noisy student: Every time I finished training k-fold, I generate OOF prediction soft-labels and use the soft-labels to train the model in the next cycle. This boost my local CV and leaderboard score quite a lot (0.004-0.005) and I think this is the reason I can get myself a high position finish :D

P/S: Thank @underwearfitting for the quick submission tricks and @roydatascience, @ttahara for the multi head implementation. I benefitted a lot from you guys's ideas and tricks :)