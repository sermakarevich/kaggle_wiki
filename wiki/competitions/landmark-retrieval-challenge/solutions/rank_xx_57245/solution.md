# My solution (Public LB 0.046)

- **Author:** OsciiArt
- **Date:** 2018-05-21T13:28:24.617Z
- **Topic ID:** 57245
- **URL:** https://www.kaggle.com/competitions/landmark-retrieval-challenge/discussion/57245

**GitHub links found:**
- https://github.com/OsciiArt/GoogleLandmarkRetrieval

---

I tried this competition for a week. But I didn't go well and I have no idea anymore. So, I publish everything I tried here.

Thanks to  
@Eric for publishing small dataset. (https://www.kaggle.com/c/landmark-retrieval-challenge/discussion/56194)  
@old-ufo for introducing faiss. (https://www.kaggle.com/c/landmark-retrieval-challenge/discussion/56710#328388)  

### What I did  
- extract features using pretrained VGG. (requires 30min with 1GPU)  
- calculate distances between features by faiss. (requires 1min with 1GPU)  

### What I did (but didn't work)  
- train RotNet (https://openreview.net/forum?id=S1v4N2l0-) to learn features in unsupervised manner. (requires 12h with 1GPU)  
But the score is getting worse than imagenet pretrained model.  

### Result
model/conv3_block3/conv3_block4/conv3_block5	 
VGG /0.015/0.046/0.043  
RotNet /0.012/0.010/0.010  

All my codes available at here(https://github.com/OsciiArt/GoogleLandmarkRetrieval)

### Update 2018/5/24
fatal bug fixed in codes