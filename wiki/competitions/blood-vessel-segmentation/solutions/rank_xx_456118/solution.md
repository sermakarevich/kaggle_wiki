# [lb0.870 !!!] experiment results, hopefully open gold solution till 21-jan-2024

- **Author:** hengck23
- **Date:** 2023-11-18T05:54:29.643Z
- **Topic ID:** 456118
- **URL:** https://www.kaggle.com/competitions/blood-vessel-segmentation/discussion/456118

**GitHub links found:**
- https://github.com/LIVIAETS/boundary-loss
- https://github.com/sunfan-bvb/BoundaryDoULoss
- https://github.com/llmpass/medianDenoise
- https://github.com/JacobBumgarner/VesselVio
- https://github.com/PengyiZhang/RegionGrowth
- https://github.com/ylmzkaan/3DRegionGrowing
- https://github.com/Tencent/MedicalNet

---

more to come later ‎‏.... ㅤㅤㅤㅤㅤㅤ‎‏‏‎ ‎‏‏‎ ‎‏‎ ‎‏‏‎ ㅤ ㅤㅤㅤㅤㅤ‎‏‏‎ ‎‏‏‎ ‎‏‎ ‎‏‏‎ ‎‏

🦟 nov-21:
- a simple baseline notebook to check reading of images and model inferenceㅤㅤㅤ‎‏‏‎ ‎‏‏‎ ‎‏‎ ‎‏‏‎ ㅤ
https://www.kaggle.com/code/hengck23/lb0-534-baseline-simple-unet-seresnext26d-32x4

🦟 nov-28:
- advanced baseline with more augmentation and 3d post-processing ㅤㅤㅤ‎‏‏‎ ‎‏‏‎ ‎‏‎ ‎‏‏‎ ㅤ
https://www.kaggle.com/code/hengck23/lb0-808-resnet50-cc3d2d-unet-xy-zy-zx-cc3d
- this concluded my one-week feasibility study:
   - estimated upperbound: lb 0.93
   - identified key problems: miss (broken large vessels, missing small vessels), fp (noise, sometimes out of kidney volume)
   - solutions: multiscale and 3d model (i think 3d transformer/hybrid/cnn should work well, need long range attention)



i am obviously? overfitting the public LB data ...

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F113660%2F9d2a1890f2fb71476d7f68beb7c6bbfe%2FSelection_999(4173).png?generation=1701417195707587&alt=media)


---

here is a visualization of the target vessel we are segmenting:
 ![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F113660%2Fb10649f7ef86cac4a3a7fd5b8d72126d%2FSelection_999(4053).png?generation=1700993033873139&alt=media)

obviously, 3d segmentation will get better results. you probably can't just rely on deep net, and need some very smart 3d image post processing to win.
