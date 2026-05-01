# Code sharing, 13th place, no external data

- **Author:** Johan Manders
- **Date:** 2015-12-17T08:56:03.163Z
- **Topic ID:** 17979
- **URL:** https://www.kaggle.com/competitions/rossmann-store-sales/discussion/17979

**GitHub links found:**
- https://github.com/dmlc/xgboost

---

With this iPyton Notebook, using XGBoost, you achieve the 13th place in the Rossmann Store Sales competition with NO external data being used:

http://goo.gl/UUmyzb

If you would add Google Trends daily searches for 'Rossmann' in Germany, State data (by @dune_dweller) and Weather data per State, you can get to the 7th place with just one model. But because that model would be useless for real world usage, that data is kept out of this model.

This script uses about 8Gb of RAM and takes some hour to run.

Unfortunately I selected my two best public LB submissions and ended up being 72th :(

I hope some of you guys find it useful!