# Solution(4th place)

- **Author:** QingnanTang
- **Date:** 2016-12-03T02:48:32.473Z
- **Topic ID:** 26098
- **URL:** https://www.kaggle.com/competitions/melbourne-university-seizure-prediction/discussion/26098

**GitHub links found:**
- https://github.com/GainaTang/Melbourne-University-AES-MathWorks-NIH-Seizure-Prediction-4th-solution-

---

Hi all, as now the private LB scores are available, I can better see which submission yield a higher score on the whole data set. I want to share with you my best submission(0.79458private and 0.79650public)'s method:

 1. **model**: gradient boosting classifier
 2. **feature**: original data(denote as D) were firstly split into 75s windows, then resampled to 100Hz. Real fft was applied to the resampled data, which result in a frequency spectrum from 0-50Hz(denote as F) . 
1)F was then divided into 50 equally spaced bands from 0.67-46.67 Hz , the power of these bands as well as their correlation matrix between channels and eigenvalues were extracted as first feature. 2)The second feature was extracted by dividing F into five frequency bands: delta (0.1-4Hz), theta (4-8Hz), alpha (8-12Hz), beta (12-30Hz), low-gamma (30-50Hz). High gamma was not included as they exceed max frequency of F. Then the power and entropy of five bands serve as the second feature.  3) Spectral edge power of 50% power up to 50Hz was added as the third feature. 4）time correlation matrix between channels of D and their eigenvalues were fourth features. 5) **The last but not least**, all the features were squared and added as the last feature. 
 3. **data used:** all data with safe label=1
 4. some comments: only best score solution is here, if anyone interested in the things I tried and their relative performance, I'd like to share. Overall the performance of these features should be very stable, as you can see the private and public LB are very close.