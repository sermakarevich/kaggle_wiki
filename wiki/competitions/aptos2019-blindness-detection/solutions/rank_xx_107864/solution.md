# Thank you for this wonderful competition : My Personal Write up

- **Author:** Neuron Engineer
- **Date:** 2019-09-07T13:54:54.867Z
- **Topic ID:** 107864
- **URL:** https://www.kaggle.com/competitions/aptos2019-blindness-detection/discussion/107864
---

(I wrote this thread before the deadline end just not to lose inspiration to write due to potential shake up :) 

APTOS 2019, really, had been a magical competition for me. Never in my dream that I would be able to compete head-to-head with top kagglers until the end (at least according to the public LB); we have at least Data Science Bowl champion, Jigsaw champion, Whale champion, Quora champion and many gold/silver/bronze-awards computer vision experts as well as many new rising stars; all of them I have learned so much from their sharing in the past as well as new things I have learned from many kernel / discussion contributors here in APTOS too! (I tried to vote your topics/kernels as much as I could)

I have to thanks to all my four teammates, and I am honor to be team up with them. I will write in details how each one of them help me improve my own solution below. (hopefully not too much shaken up)

I also thank every participant in this competition to have loved all my kernels &amp; discussions. As you can see that in other competitions, I have completely normal performances :) , so I will treat my performance here as approximately 63% lucky factor (1 - 1/e).

Before going to my solution, I would like to share some secret : “before” this competition, my philosophy in competition “in the past” is to find some secret magic, i.e. finding secret architectures / secret loss functions / secret training process / hyperparameters etc. …. However, as I **failed** all of these in previous competitions, (and having read/talked with others) I have changed my philosophy to “finding basics” and “sharing to community” (as I thought that I have no chance anyway :), 

and when I gave up to find magic, ironically, that was, how real “magic” experience happen to me …

—————
This is a night-time in Thailand, and I am going to sleep with my 3-year old daughter. Deadline is at 7.00AM of my tomorrow morning, so when I wake up I will see the results, and I will add my personal write-up here :) 

No matter how much shake-up will happen, this is not the end of our journey … It’s just a new beginning to the new challenge.

Good Luck to You All!

-----
**updated** the result is out, we didn't choose robust enough choice :)) 
Congratulations to all winners!!!
What I wrote above didn't change. I recieve overwhelming learning and friendship experience and great teamwork from these 2-3 months. Thank you all my friends.

My personal best model regarding stage1 got satisfiable results of Pub850/Priv929 and quite consistent CV.

### Update: it is quite surprising (or not) that many top solutions use similar methods as my models esp. the pseudo labelling which seems to be everyone key ingredient. Beside this trick, I almost share all of my ideas with kernels / discussions ... So maybe I will just briefly mention my solution here: 

I use very similar model to Gary's (8th place) with 2-heads (regression/classification) and also pseudo labelling. Preprocessing / augmentations are exactly the same as my kernels. By using iterative pseudo labels very similar to this post by @bibek777 

https://www.kaggle.com/c/aptos2019-blindness-detection/discussion/106177#latest-610648

By iterating 3 times and ensemble them I was able to boost from Public 0.82x --&gt; 0.850

I could continue but I was also afraid to overfit ( but I did not see overfitting sign by my CV and my Grad-CAM visualization)

It turns out that this model is not overfit but got a very little boost in private (926 --&gt; 929), this is understandable since public is not like private at all :) Since this is my personal model, we didn't select it and rather try more promising combination to others

## Finally and most importantly, congrat to Aravind to have many high-quality model reaching 0.93x!!