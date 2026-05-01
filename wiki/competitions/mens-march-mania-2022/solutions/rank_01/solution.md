# 1st Place Magic Explained

- **Author:** James Trotman
- **Date:** 2022-04-06T12:34:28.697Z
- **Topic ID:** 317316
- **URL:** https://www.kaggle.com/competitions/mens-march-mania-2022/discussion/317316

**GitHub links found:**
- https://github.com/fakyras/ncaa_women_2018

---

Thanks very much to Amir Ghazi to for [sharing his approach](https://www.kaggle.com/competitions/mens-march-mania-2022/discussion/317145) (which is to re-run @raddar's 2018 [womens submission](https://www.kaggle.com/competitions/womens-machine-learning-competition-2018/discussion/53597)! *Edit*: [Github code here](https://github.com/fakyras/ncaa_women_2018/blob/master/win_ncaa.R))

I noticed [on his bracket](https://www.kaggle.com/competitions/mens-march-mania-2022/discussion/317143) that Baylor's first match is a real outlier, for a top seed vs 16 seed it should surely be a darker green? His winning score is 0.51577 but when I run the code I get 0.66334, and a bracket like this:

![](https://i.postimg.cc/h40R1cLN/raddar-rerun-season-2022-bracket-66334.png)

Here is a heatmap view:

![](https://i.postimg.cc/T1TMv46k/raddar-rerun-season-2022.png)

This looks similar to raddar's 2018 (Women's) winning solution:

![](https://i.postimg.cc/26QRJfPb/ncaaw-winning-2018.png)

So, where did I go wrong? There is a line near the end to select season statistics to be merged before scoring the xgboost models, I used:

	sub$Season = 2022

If we re-use the 2018 code ***exactly*** as it was:

	sub$Season = 2018

We merge in 2018 season statistics, to get 0.51577:

![](https://i.postimg.cc/hjWRpG3R/raddar-rerun-season-2018.png)

That explains why Amir's submission does not favour Baylor at all, but does rate teams like both Michigan's, who were better in 2018 (simple five38 baseline for 2018):

![](https://i.postimg.cc/kXX3jzwG/five38-mens-2018.png)

So... Continuing the meme theme, for anyone reading in 2023 :)

![](https://i.postimg.cc/hvMFD14K/win-mm-2022.png)

(Or is it [Year-5](https://www.kaggle.com/competitions/mens-march-mania-2022/discussion/317316#1748185)?)