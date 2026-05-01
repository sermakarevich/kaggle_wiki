# GNN short GOLD solution LB=0.18345 PB=0.20139

- **Author:** Max2020
- **Date:** 2021-09-29T07:55:38.780Z
- **Topic ID:** 275185
- **URL:** https://www.kaggle.com/competitions/optiver-realized-volatility-prediction/discussion/275185

**GitHub links found:**
- https://github.com/pyg-team/pytorch_geometric

---

I am very happy to have the opportunity to introduce our solution to everyone.
We built a graph structure based on the distance of timeid, and used the GNN model.
Validation Strategy：The public time_id-based cross-validation method is used.

graphsage+5 neighbors=0.187xx

transformerConv+5 neighbors = 0.186xx

transformerConv+3 neighbors=0.185xx

transformerConv+3 neighbors+5 random number seeds=0.1843 A

transformerConv + 2 neighbors + 5 random number seeds = 0.1840 B

A+B=0.18345
[detail code](https://www.kaggle.com/max2020/0928-trans-5-topn-2)
