# 5th place solution

- **Author:** Qsj
- **Date:** 2019-01-14T07:04:59.830Z
- **Topic ID:** 77547
- **URL:** https://www.kaggle.com/competitions/traveling-santa-2018-prime-paths/discussion/77547
---

First, big congrats to the top teams and thanks Kaggle for hosting such a great competition. We learned a lot during this competition. Now we are going to share our strategy for your reference as following:

1)**LKH**
As our start, we ran LKH for several days and got a final score of 1516289.99 with considering prime cities scenario (pure tsp score 150269x).

2)**Kopt**
After the first step, we segmented our initial tour to several sub-tours and ran 2opt/3opt/4opt for each part, which helped us to achieve a score of 1515464.13.
As the improvement getting slower, we applied 5opt and reached to 1515325.46. Making random constructed sub-tours and applying several 6opt (sequential) cases helped us improve tens of points.

3)**Finetuning**
One thing we found interesting during applying Kopt is that, while the score considering prime cities scenario improved fast at the beginning, but meantime, the total cost of pure TSP increased badly worse, which lead us into a local minimum finally. The possible reason for that, based on our guesswork, is the total cost of pure TSP increasing too fast. This situation is also mentioned by several great Kagglers such as @Vlado BozaSo and @Luís Simões. Instead of increasing penalty weights strategy, which is a brilliant idea and we hope we can figure that out initially, we tried another strategy, which is to limit the increase speed of total cost for pure TSP. When found a move which improved our score considering prime cities a lot while caused pure tsp score increase too much, we refused to accept the move. As for your reference, we set the rate of prime improvement score to pure tsp changing score as 0.5 to -10^6. From my perspective, the intuition behind this strategy is similar to change the penalty weights. However, the performance of it is not as good as changing the penalty weights. The final score we got by applying this method is 1515118.03.

4)**Insert and Kernel**
We also applied some simple methods which were ignored by us initially, such as inserting and kswap methods, which brought us to a score of 1515024.30.
Thanks to great Kernels created by @Kostya Atarik @blacksix. By running and modifying their kernels (Not a k-and-k-halves-opt/DP shuffle strikes back) gave us a score of 1514976.90.

5)**EAX algorithm**
Finally, our secret weapon, EAX, which helped us achieve the final big jump on the leaderboard. ^_^, @Vlado Boza, sorry for the scary part. 
By applying this algorithm, we achieved our final improvement from 1514976.90 to 1514222.82. 
Same idea for Kopt, we segment the tour randomly (500/800/1000 cites) and run EAX algorithm for each sub-tour. 
First, the raw sub-tour and 199 random generated sub-tours were used as our initial input. 
Secondly, we constructed AB-cycles (max number of 2000/5000/8000 AB-cycles) and E-set randomly.
Thirdly, we combined AB-cycles in E-set and chose the sub-tour which has the lowest pure tsp cost.
Finally, we calculated the score considering prime cities of new sub-tours and selected best top n as the input for the next generation.

The reference paper can be found as following:
Nagata Y. The EAX algorithm considering diversity loss[C]//International Conference on Parallel Problem Solving from Nature. Springer, Berlin, Heidelberg, 2004: 332-341.
Nagata Y. New EAX crossover for large TSP instances[M]//Parallel Problem Solving from Nature-PPSN IX. Springer, Berlin, Heidelberg, 2006: 372-381.

Actually, we finished the EAX code merely during the last 3 days of the competition and the result was way more better than our expectations. If there were few more days left for us to ran the code, we could achieve a better score. We got a score of 15141xx using several hours right after the competition.  

We also tried to build mix integer problem model with penalty, did not succeed.

Thanks for reading. And big congratulations to the winners again. 
