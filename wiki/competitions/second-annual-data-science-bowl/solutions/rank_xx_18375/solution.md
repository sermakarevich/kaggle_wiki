# 0.036023 score without looking at the images

- **Author:** Paul Jurczak
- **Date:** 2016-01-13T08:37:04.247Z
- **Topic ID:** 18375
- **URL:** https://www.kaggle.com/competitions/second-annual-data-science-bowl/discussion/18375

**GitHub links found:**
- https://github.com/pauljurczak/Second-Annual-Data-Science-Bowl

---

Before starting with image processing, I've built the basic infrastructure for my C++ application: DICOM and CSV file I/O, submission generation and evaluation, machine learning pipeline, etc. Having it all working, I wanted to generate a few preliminary results staying close to the physical reality and far away from deep learning.

I noticed that patient data contains age and sex information in DICOM tags. Common sense supported with a quick web search confirmed that female hearts are smaller than male hearts and normal heart growth stops at adulthood. I created a model for LV volume based on piecewise-linear functions of patient's age, one for each of {male, female}x{systole, diastole} domains. Each function has a positive slope for age arguments in child range and zero slope at median value for arguments in adult range. Here are the parameters of the best scoring model I found with supervised training using a simple brute force minimum value search:

 - female child systole: 		2.41x + 15
 - female child diastole: 		7.61x + 22
 - female adult median systole: 	53.6
 - female adult median diastole: 	144
 - female adult age: 		16
 - male child systole: 		4.69x + 0
 - male child diastole: 		10.8x + 9
 - male adult median systole: 	75
 - male adult median diastole: 	181
 - male adult age: 		16

The next step was generating the CDF (cumulative distribution function). Simple step function evaluates to 0.050397 on the training set. Replacing it with piecewise linear CDF (horizontal-slope-horizontal) with a slope of 0.01 improves the result significantly to 0.038542. The best scoring CDF uses approximation of [Normal Distribution Function][1] given by equation (13) on that page, but the gain is very tiny with final result of 0.036023.


  [1]: http://mathworld.wolfram.com/NormalDistributionFunction.html