# 26th Place solution

- **Author:** SolverWorld
- **Date:** 2022-07-30T14:17:40.817Z
- **Topic ID:** 340693
- **URL:** https://www.kaggle.com/competitions/smartphone-decimeter-2022/discussion/340693
---

Thank you to all the competition organizers and the participants who shared their knowledge with the rest of us learning about GNSS.  Who knew GPS positioning was so complicated?

**My solution was based on these 3 public notebooks and ideas:**

1. "WLS" A solution based on "Carrier-Smoothing-WLS-Kalman Filtering" from
@saurabhbagchi - https://www.kaggle.com/code/saurabhbagchi/carrier-smoothing-robust-wls-kalman-smootherv2
which was based on
@taroz1461 - https://www.kaggle.com/code/taroz1461/carrier-smoothing-robust-wls-kalman-smoother

2. "RTKLIB" An RTKLIB  solution @timeverett - https://www.kaggle.com/code/timeverett/getting-started-with-rtklib.  I would especially like to commend RTKLIBExplorer for all his explanations and patience in answering many people's questions on RTKLIB.

3. "OFFSET" An offset correction based on @saitodevelo01 - https://www.kaggle.com/code/saitodevel01/gsdc-bias-correction

**I used the above algorithms as follows:**

1. Starting with the WLS solution, which uses an L1 optimization at each point to determine the receiver clock bias and thus the best X,Y,Z ECEF coordinates, I replaced the Kalman smoother with a more complicated model as follows:
   There were 9 states: (3) x,y,z, (3) the velocities in x,y,z, (3) the accelerations in x,y,z.
   The measurements were position and velocity from the WLS algorithm (vel comes from doppler shift).
   The measurement noise was as determined from WLS, which comes from the device_gnss uncertainty in Pseudorange and Pseudorange velocity, using the Jacobian of the L1 solution.  I implemented Kalman Smoothing, which effectively runs the Kalman filter forward and backward, combining the results properly.  The authority for this is "Applied Optimal Estimation" by Art Gelb.  I tuned the process noise (Q) and thresholds (Mahalanobis) for throwing out measurements by simple trial and error.  I added the OFFSET solution above to this, but it seemed like the offset got smaller as my solutions got better, so in the end perhaps this did not make much difference.

2. I generated the RTKLIB solution, and initially replaced the Q!=2 bad points it found with my solution from #1.  Since my #1 was better than the other publicly available solutions, this solution put me ahead of all the other people trying out RTKLIB for the first time  (Public LB 2.593)

3. I wanted to be able to use the base positions from RTKLIB to improve point positioning so that I could run my Kalman smoother on it, but was never able to get that to work.

4. I tried using the Ionosphere and Troposphere correction functions from RTKLIB instead of the ones from the device_gnss file, but did not see an improvement from that.

5. I realized that some of the device_gnss entries has blanks for baseline prediction and pseudoranges, yet RTKLIB was able to make predictions.  Looking a little more closely, it seemed like you could generate pseudorange estimates from the timing numbers directly.  So I generated 2 new solutions using the RTKLIB observation data, but running it through the  WLS/Kalman Smoother algorithm.

6. I then developed a merge algorithm that took multiple solutions with weights W and computed the weighted mean, where the weights for each point were W divided by the variance estimate at each point. The tricky part here was dealing with NaNs properly.  This method allowed me to remove the "bad" measurements from the RTKLIB solution, and other points I deemed to be outliers.  I found small improvements by tweaking the variance estimates.

7. Running out of time, I did a simple search for the best weights to use, combining 4 solutions:
   (a) RTKLIB, (b) My WLS/Smoother soln, (c) WLS from RTKLIB's observation data, and (d) Kalman Smoothed WLS
   from RTKLIB.

8. Then, really out of time and ideas, I did a quick computation to see if there was any lat/lon offset in my solution vs. the ground truth.  I found a very small offset and added that in as a correction, which resulted in about a .04 improvement.

**Other notes:**
I never did any fitting to the Leaderboard.  All my calculations and improvements were done on the train set.  Every time (almost) I submitted a solution, it improved, roughly equaling the improvement on the train set.  I never picked parameters or methods based on feedback from the Leaderboard, I wanted to be "clean" from an overfitting perspective.
   
