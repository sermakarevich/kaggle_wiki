# 3rd place [after the first update] solution is based on kNN

- **Author:** Radu Stoicescu
- **Date:** 2017-09-22T20:10:51.277Z
- **Topic ID:** 39876
- **URL:** https://www.kaggle.com/competitions/web-traffic-time-series-forecasting/discussion/39876
---

I wish my solution was a fancy RNN, but it is not, is the not so glanorous kNN.

Also, it only has 2 key components:

1. nn = NearestNeighbors(n_neighbors=k, metric='canberra')
2.  y_pred is the median of the neighbors

The only other things that I did was to split the predictions in two, for the first few days I used fewer training days, for the last days I used more training days. Also split the training data by traffic type.