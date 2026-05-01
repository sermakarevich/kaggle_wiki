# 1st place solution in ISIC 2019 challenge (w/code)

- **Author:** alxndrkalinin
- **Date:** 2020-05-29T11:21:08.053Z
- **Topic ID:** 154683
- **URL:** https://www.kaggle.com/competitions/siim-isic-melanoma-classification/discussion/154683

**GitHub links found:**
- https://github.com/ngessert/isic2019
- https://github.com/lukemelas/EfficientNet-PyTorch

---

ISIC 2019 challenge 1st place solution [paper](https://doi.org/10.1016/j.mex.2020.100864) and [PyTorch code](https://github.com/ngessert/isic2019)

Key insights:
- preprocessing: cropping + Shades of Gray color constancy
-  EfficientNets ([EfficientNet-PyTorch](https://github.com/lukemelas/EfficientNet-PyTorch)) + SENet154
- extensive augs + CutOut
- ensembling that maximizes the mean sensitivity
- MLP for meta-data

![network architecture](https://ars.els-cdn.com/content/image/1-s2.0-S2215016120300832-gr2.jpg)
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F66669%2Fb08311fcc713bc4796fe24ab28872b93%2FScreen%20Shot%202020-05-29%20at%201.25.47%20PM.png?generation=1590750836068470&amp;alt=media)


[ISIC 2019 leaderboard](https://challenge2019.isic-archive.com/leaderboard.html) contains links to papers describing various other approaches. E.g. 3rd place built  an ensemble of leave out classifiers.
