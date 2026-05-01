# AJ and Matt's Solution Details

- **Author:** Alan "AJ" Pryor, Ph.D.
- **Date:** 2016-12-21T23:46:02.400Z
- **Topic ID:** 26785
- **URL:** https://www.kaggle.com/competitions/santander-product-recommendation/discussion/26785

**GitHub links found:**
- https://github.com/apryor6/Kaggle-Competition-Santander

---

Hi all,

Thanks to Kaggle and Santander for making this competition possible. It was my first time seriously competing in a machine learning competition, and although I'm not sure where we will end up on the private leaderboard, I had a lot of fun. Special thanks to @BreakfastPirate, @Russ W., and @AMZ, each of whom publicly provided information which directly benefited us.   

I posted a full writeup of our solution on my blog/portfolio [here](http://alanpryorjr.com). You can also find the source code along with instructions to run it [on my github page](https://github.com/apryor6/Kaggle-Competition-Santander).  

Tl;dr single XGBoost model trained on June/December 2015 accounts that added products combined with 11 month lagged ownership features and several other engineered features gets you pretty far. I then built a 100 model ensemble and got an additional, albeit minimal, increase.

EDIT: I should also add that for any of you interested in making submissions after the competition ends, it's very easy to run my best single models (both repeated single class with `binary:logistic` and multiclass with `multi:softprob`). It's explained on the github page that I linked to. You just   

1. download the code from my github   
2. change a path name on the first line of the master script   
3. run the script  
4. Collect your > 0.0305 public lb solution