# 0.51 public LB approach

- **Author:** Evgeny Nekrasov
- **Date:** 2017-03-08T14:30:22.667Z
- **Topic ID:** 29767
- **URL:** https://www.kaggle.com/competitions/dstl-satellite-imagery-feature-detection/discussion/29767
---

**Preprocessing**

All images were rescaled to RGB image size and concatenated into 20 channel images.

**ANNs**

I used two UNET-like ANNs with 160x160 input and binary cross-entropy objective. The first one (7c) learned to predict simultaneously: Buildings, Misc Manmade structures, Road, Track, Trees, Crops, Waterway + Standing water as one class. The second ANN (2c) learned to predict simultaneously: Vehicle Large, Vehicle Small.

**Training**

For ANN 7c I made corresponding autoencoder and trained it on random patches from all images. Then I transferred encoder part weights to ANN 7c, fixed the weights, and trained the net on random rotational patches. Then I unfixed the weights and trained the net for some additional time  on random rotational patches. I started train ANN 2c on random rotational patches that contain vehicle with probability ~0.5. Then I trained  ANN 2c on random rotational patches for additional time.

**Predicting**

To construct prediction on entire image I used only the central part of ANN predictions. The coverage was 4x (varied offsets, rotations). To predict Waterway and Standing water I used ANN predictions and CCCI index from awesome kernel by Vladimir Osin. To separate Waterway from Standing water I used not just area, but a bit more complex score which includes shape properties (Waterway more likely elongated).