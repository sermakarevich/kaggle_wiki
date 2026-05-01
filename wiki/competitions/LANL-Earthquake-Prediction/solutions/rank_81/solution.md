# Congrats, and my 5 min lottery tickets (81th place/silver medal)

- **Author:** Shize Su
- **Date:** 2019-06-04T01:37:51.777Z
- **Topic ID:** 94324
- **URL:** https://www.kaggle.com/competitions/LANL-Earthquake-Prediction/discussion/94324
---

First, congrats to all the winners, especially Zoo team and my previous great teammate Danijel! All of you have done an amazing job!

This competition is such an unstable competition that I previously didn't plan to spend any time on it. About 2 hour before the deadline, I got a bit of free time and decided to buy 2 lottery tickets for this competition and spent 5 mins to make 2 submissions. 

Basically, what I did is just: 1) take  the  old public LB1.456 benchmark solution (shared 2 months ago in the kernel's section https://www.kaggle.com/gpreda/lanl-earthquake-eda-and-prediction, credits to Gabriel); 2) multiply the prediction by 1.08 and 0.96 respectively, and made these 2 submissions. That's it. 

As a result, the 1.08 adjusted submission gave private LB score 2.45 and 81th place.

It seems that the scale/magnitude of prediction in the private LB part (compared with train data and public LB data) might probably be the largest uncertainty in this competition (in terms of public/private LB ranking), and applying a scale-up and scale-down factors adjustment might increase the chance to finish in the very top of the LB (though also increase the risk of finishing in the very bottom of the LB when factor adjustment is too aggressive)

Btw, I also found that if we simply multiply 1.1 with the PublicLB 1.50 catboost benchmark solution (shared one month ago in kernel https://www.kaggle.com/hsinwenchang/mfcc-randomforestregressor-catboostregressor/output), it will score 2.336 on the private LB (11th place) and gave a gold medal. Without any adjustment, the benchmark solution gave 2.45 private LB score.

I guess that most of top 15 competitors might possibly win (or close to) top 1 place prize with some simple factor adjustment.

Finally, I am in particular very interested in the top 1 solution, who seems to have a good winning margin on the private LB compared with all other teams. Good job!