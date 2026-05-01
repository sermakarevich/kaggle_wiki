# #9 solution

- **Author:** raddar
- **Date:** 2016-12-22T07:15:59.427Z
- **Topic ID:** 26809
- **URL:** https://www.kaggle.com/competitions/santander-product-recommendation/discussion/26809
---

First of all, we only modelled only on top 15 largest products based on Panos public LB scores. Our approach considered 3 models only.

1) mlogloss model for all 15 products for >=2016-01 period, using lag1-lag12 features

2) seperate model for "cco" product on months 2015-06-28, 2015-12-28, using lag1-lag5 features

3) seperate model for "reca" model on month 2015-06-28 using lag1-lag5 features

Then cco and reca models were combined with 1st model predictions taking maximum probability for each "cco" and "reca" product. Such approach helped to adjust both to seasonal component and general trend for these products.

And finally some LB based ad hoc calibrations for "cco" and "reca" products, which was very significant to our score; Calibration was done on logit transformations.

For me the most interesting observation was, that non-product related features were almost irrelevant (except probably age and renta) - score is 95%+ based on previous products usage.





