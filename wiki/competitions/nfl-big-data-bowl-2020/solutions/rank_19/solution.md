# how a newbie got to public 19th place

- **Author:** Jiayang Gao
- **Date:** 2019-12-07T02:13:14.810Z
- **Topic ID:** 120568
- **URL:** https://www.kaggle.com/competitions/nfl-big-data-bowl-2020/discussion/120568
---

(First, I'm heartbroken to see what happened with the Zoo. Their solution is the most elegant one I've seen, and they do deserve a top place in this competition. Hope they will reappear on leaderboard after next week's rerun.)

I didn't share my solution earlier because there's no much highlight in my work. I'm new to ML, and this is literally my first NN project. **What I did was taking this [great kernel](https://www.kaggle.com/mrkmakr/neural-network-with-mae-objective-0-01381) by @mrkmakr (many thanks! You saved my life!)**, working very hard to learn all the magic done there, and making my small changes based on my intuition. 
 -- But then I thought it might be helpful to some other newbies to learn **how a newbie with minimum ML knowledge could approach this competition.** So here I am. 


**1. Data augmentation:**
- First flip all data so the play direction goes from left to right. This is a standard procedure.
- Train augmentation: flip the play along Y axis (so X'=X, Y'=53.3-Y, similarly for other variables).
- **Test augmentation**: flip the play along Y axis, predict it. And return the average of the original test prediction and the augmented test prediction. 

**2. FE**
- For all speed, distance features: it's helpful to split to x and y axis based on Dir
- Meet time with rusher, and the distance that the rusher could travel within such time
- Game dynamic: the relative distance after 0.5s, 1s, 2s if everyone goes according to current direction.
- Potential positions of rusher after 1s (if he runs at current S&amp;A towards: front left, front right, straight front) - and for each of those positions, calculate distance and travel time needed for each player from the current position. 
- For all distance, meet time features, for defend team and offense team, each calculate the 1, 3, 6 smallest values. Also calculate the difference between the 1,3,6th teammate and defender.  (This step produces a lot of features. I use them in the "Rank" layer as discussed below.)

- **Wind** + wind direction + stadium: am I the only one who finds wind directions useful? (About 0.00005 boost). 
 - The idea is to first split wind direction to only 2 dimensions (N, W) - and S, E are just negative N, W. Thus each wind direction can be represented by two numbers. For example, "NE" = (0.7, -0.7), "S" = (-1, 0), etc. Then multiply this by wind speed - gives the speed in each direction. 
 - This info is stadium specific - because it's relative to the angle between the stadium and earth. 
 - Also it matters whether the stadium is indoor or outdoor.
 - I had to be very careful when doing all these wind speed with flipped/augmented data - wind speed needs to be flipped as well.

**3. NN structure**
- As mentioned earlier, mainly based on the kernel by @mrkmakr. But I did make it more complicated by adding more layers.
- "Game" layer: game features (except for the ones listed below) + player features for the closest defend player and closest teammate.
- "Rusher", "Offense", "Defend" layers: rusher/offense/defend team specific features. For offense and defend, there're multiple players, so I do AveragePooling. It helped to have several dense layers for these, before concatenating results with other layers.
- "Wind" layer: directional wind speed (North, West) +  embedding of Stadium + embedding of Stadium type (outdoor or indoor)
- "Rank" layer: lots of calculated features based on the 1,3,6th rank of various of distance, speed, etc, as discussed in FE. This needs to be a separate layer because these are a lot of very strong but correlated features, thus needs to reduce dimension before concat with other layers.
- "All" layer: concat of all above, and 3 dense layers after concat before prediction.


**4. Control overfitting**
- Overfitting needs to be carefully controlled when I use a complicated NN structure with so few data. So I did the following.
- Set a small batch size. (128 for me - would be 64 if I didn't do BatchNormalization)
- Dropout: is super helpful. My dropout was pretty high (ranges from 0.3 after player layers to 0.6 after most other layers).
- BatchNormalization: can be very helpful when I use it in the right way, (or otherwise hurt me very badly when used improperly). It really helped me by enable me to use a large learning rate (0.01) and a larger batch size. It took me a whole day to figure out the right way of using BN: it has to be used after a dense layer, but before activation. This means I had to set activation=None in Dense layer, and then use an activation layer after BN.
- Early stopping

**5. Issue with 2017 data (hence overweight 2018)**
- As many others have noted, A and S has very different distribution in 2017 compared with 2018. I tried very hard to adjust the 2017 data, but failed. Then I decided to overweight 2018, which was super helpful.
- My best attempt in adjusting 2017 A,S data was to note that different types of players have very different A,S. Thus split the 2017 data by player type, and do a rank based mapping to the 2018 data of the same player type. (For example if a certain entry has S ranked 26% within 2017 rushers, the I replace it by the 26% ranked value within 2018 rushers.) This didn't work - I guess 2017 data has larger measurement error, so can't be adjusted in a systematical way.

**6. Small tricks**
- Post processing: Manually assign 0 probability to the "infeasible" yards that are beyond the boundaries of the field. 
- Bet anything &lt;-20 can't happen. So I'm predicting a vector with 129 dim instead of 199. 
- Try except in prediction stage: set a prior = distribution of train data. Return the prior if prediction fails for a certain play.

**7. My two submissions:**
- "Safe": only uses 2017/2018 data to train. Hence remove features that might be season specific, like team names, player names, etc. This one scored 0.01279 on original public leaderboard (19th place), and gets me 0.01145 after first week's rerun (13th place), 0.01153 after 2nd week's rerun (16th place), 0.01183 after 3rd week's rerun (17th place), and currently 0.01200 after 4th week's rerun (17th place). 
- "Aggressive": includes and overweights 2019 data, as well as season specific info. Also slightly overweights the later half of each season.  This one scored 0.01282 on originally, and drop to 0.01320 after first week's rerun. My guess is this one fails during the train process, and thus only outputs my "prior" estimates for all test plays. (Don't understand why as I almost try-except everywhere during FE. Anyway, the "safe" submission was designed for situations like this.)

 

Finally thank you everyone for sharing your thoughts via discussions and kernels. I couldn't imagine learning NN within 4 weeks without all those great resources you shared.






