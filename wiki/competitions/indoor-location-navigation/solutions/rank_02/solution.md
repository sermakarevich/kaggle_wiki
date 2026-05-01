# 2nd Place Solution (Overall)

- **Author:** mamas
- **Date:** 2021-05-19T12:03:56.303Z
- **Topic ID:** 240342
- **URL:** https://www.kaggle.com/competitions/indoor-location-navigation/discussion/240342
---

Thank you my briliant teammates ( @ymatioun, @vaghefi, @demonen, @rsakata ), all teams who competed with us, and all people who participated in this competition. Congrats @tvdwiele @areehdot @dott1718, who won this competition with an incredible performance!

I'm happy because I finally became Kaggle Grandmaster with 5 gold medals, and @ymatioun became kaggle Master in this competition. 
It's my 5th competition and it was fun to compete with my past teammate ( @vicensgaitan ) and people who I competed with past competitions ( @takoihiraokazu )!

Here, I will explain the overall approach of our team's solution. For more details of (especially) absolute position prediction models and delta prediction models, please check our teammate's solutions. 
- Youri's part: https://www.kaggle.com/c/indoor-location-navigation/discussion/239880
- Reza's part: https://www.kaggle.com/c/indoor-location-navigation/discussion/240197
- Christoffer's part: https://www.kaggle.com/c/indoor-location-navigation/discussion/240025
- Jack's part: https://www.kaggle.com/c/indoor-location-navigation/discussion/240141

Code and the visualization of our prediction are here. 
- Discrete optimization code (simple version):  https://www.kaggle.com/mamasinkgs/discrete-optimization-in-2nd-place-solution
- The valid/test predictions of our team (public 1.41, private 2.18) : https://drive.google.com/drive/folders/1lxC0DYc9K84mKaNZoFdRVk9n8YCIrQbf

For our solution, **our team does not use any leakage (e.g. start/end point leakage, raw timestamp leakage, device leakage)**. We tried to use these leakages, but none of them improved the score and sometimes degraded the score, because our floor model and our WIFI model are already very good without leakage. 
 
# Validation Set Construction
By EDA, I found the samples of the test set meet these conditions: 
1. No non-standard floor is used, as stated in the evaluation section.
2. Brand is always OPPO.
3. max(timestamp) - min(timestamp) is larger than 60310.
4. TYPE_ACCELEROMETER_acc is not all nan.
5. TYPE_ACCELEROMETER_UNCALIBRATED_acc is not all nan.
6. TYPE_GYROSCOPE_UNCALIBRATED_acc is not all nan.
7. TYPE_WIFI_ssid is not all nan.

I made these 7 masks and mulitiply them and get one mask. I chose the samples from training set using this mask. Then, from those samples, I chose 548 paths and use these 548 paths as validation set. LB and CV was always correlated using this validation set. I guess the host wants to use the good and clean paths for the evaluation of the performance, which is reasonable. 

# Absolute/Delta Prediction Models
We have 5 absolute position prediction models, and 3 delta prediction models. 
These are the lists of our absolute position prediction models: 
- Reza's WKNN model (euclid distance)
- Reza's WKNN model (correlation distance)
- Jack's floor-level multiclass classification model
- Youri's Fingerprinting model 
- Mamas's RNN model 

These are the lists of our delta prediction models: 
- Youri's PDR model
- Christoffer's LSTM
- Mamas's MLP

For our ensembled delta prediction, we simply tried weighted average of these 3 models:
`ensemble_delta_prediction = Mamas_MLP * 0.2 + Youri_PDR * 0.33 + Christoffer_LSTM * 0.47`
Our delta prediction is not so good, MAE = 1.06 in CV.

For our ensembled absolute position prediction, we tried weighted average of these 5 models after applying [akio's cost minimization](https://www.kaggle.com/saitodevel01/indoor-post-processing-by-cost-minimization) using the ensembled delta prediction. When applying akio's cost minimization to Youri's Fingerprinting model and Reza's WKNN models, we consider the uncertainty of the prediction in akio's cost minimization. To be more specific, I modified the code of akio's cost minimization as follows. 
```
def get_xy_star_weight(delta_xy_hat, xy_hat, a, b, w):
    N = xy_hat.shape[0]
    alpha = w * a * np.ones(N)
    beta  = b * np.ones_like(delta_xy_hat[:, 0])
    A = scipy.sparse.spdiags(alpha, [0], N, N)
    B = scipy.sparse.spdiags( beta, [0], N-1, N-1)
    D = scipy.sparse.spdiags(np.stack([-np.ones(N), np.ones(N)]), [0, 1], N-1, N)
    Q = A + (D.T @ B @ D)
    c = (A @ xy_hat) + (D.T @ (B @ delta_xy_hat))
    A = scipy.sparse.block_diag((Q, Q))
    b = np.r_[c[:,0], c[:,1]]
    xy_star = scipy.optimize.nnls(A.toarray(), b)[0].reshape(2,-1).T
    return xy_star
```
where w is given by
```
w = (Reza or Youri's prediction's uncertainty) ** (-2)
```
Finally, the ensembled prediction is given by 
```
ensembled_absolute_prediction = akio_costmin(mamas_RNN) * 0.04 + akio_weighted_costmin(youri_fingerprint) * 0.17 + akio_weighted_costmin(reza_WKNN_euclid) * 0.11 + akio_costmin(Jack_multiclass) * 0.34 + akio_weighted_costmin(reza_WKNN_corr) * 0.34
```
The ensembled absolute prediction scored 4.206 in CV and 3.171 in LB.

# Iterative snap to corridor & akio's cost minimization
After the weighted averaging, We tried to move the prediction to the corridor. Because we didn't use additional generated waypoints unlike the 1st team, **the predictions before the discrete optimization must be in the corridor**, because some of these predictions will be used as the final prediction when no grid is selected in the discrete optimization process.
First, we fixed the incorrect map according to @chris62's [great thread](https://www.kaggle.com/c/indoor-location-navigation/discussion/230558). Then, Christoffer automatically eliminated the stores on which the grids are present. This is the example of the problematic cases: The left image shows the map before the Christoffer's fixing map and the right image shows the map after the Christoffer's fixing map. 
<img src=https://user-images.githubusercontent.com/23468935/118794357-775b9400-b8d4-11eb-9a50-90d4b1df4fbb.PNG width=300><img src=https://user-images.githubusercontent.com/23468935/118794352-762a6700-b8d4-11eb-8f52-73460a67ae21.PNG width=300>
This is the only case we didn't eliminate the store, because we thought it can give a bad effect in snap-to-corridor. The effect should be smaller than 0.005, though. 
<img src=https://user-images.githubusercontent.com/23468935/118797511-a1628580-b8d7-11eb-823b-50961db36ef5.PNG width=300>

After fixing the maps, We applied snap to corridor and the akio's cost minimization iteratively (100 iterations). After the iterative snap to corridor & akio's cost minimization, CV score is 3.882 and LB score is 2.740. 

# Discrete Optimization
Like the 1st place solution, Discrete optimization using proper penalties is the true key of this competition. We used these 6 penalties and corresponding 6 parameters (alpha, beta_1, beta_2, gamma, kappa, tau). However, kappa and tau is not so important and they didn't improve the score a lot. Gamma is really important and this is the reason our method worked well without additional generated grids. 

1. alpha * (euclid distance between grids and the absolute prediction)
2. beta_1 * abs(**the angle of predicted delta** - **the angle of the delta between two grids**.)
3. beta_2 * abs(**l2-norm of the predicted delta** - **l2-norm of the delta between two grids**)
4. gamma * (1 when no grid is chosen, 0 otherwise)
5. kappa * abs(**actual distance estimated by dijkstra algorithm** - **manhattan distance between 2 grids**)
6. tau * (1 when the delta between two grids are zero, 0 otherwise)

The reason we estimated the actual distance using dijkstra algorithm between 2 grids are, the predictions are sometimes strange like this. 
<img src=https://user-images.githubusercontent.com/23468935/118803259-1d5fcc00-b8de-11eb-9745-1e17358f1ae5.png width=600>

After applying a cost that considers actual distance, the prediction became like this. 
(I'm sorry these predictions are not the one from our best submissions, but the very old predictions. These are just examples)
<img src=https://user-images.githubusercontent.com/23468935/118801914-7dee0980-b8dc-11eb-817f-a667dfd594b2.png width=600>

This is the example of the actual distance calculated by dijkstra algorithm (by Jack)
<img src=https://user-images.githubusercontent.com/23468935/118803499-63b52b00-b8de-11eb-8cee-5e6bc505913c.png  width=600>

In the optimizaiton process, I used a simple greedy optimization algorithm, while the 1st team used the beam search, which is I guess one of the reason we lost. I have no experience in heuristics contest like Santa and couldn't do better in the optimization process. To be more specific, I split the paths by chunksize = 7, and I searched the 8 closest grids for each prediction. Then, I calculated the cost for all the possible patterns ((8 + 1) ** 7 = 4782969) and chose the grids (or sometimes original predictions) that minimize the cost. For the calculation of the backward delta of the first sample of a specific chunk, mamas's discrete optimization uses the last sample of the previous chunk.
After mamas's discrete optimization, CV score is 2.523 and LB score is 1.392, which is our final solution. 

# Comments
I told I would become the winner in the next competition in the [2nd place solution of Riiid competition](https://www.kaggle.com/c/riiid-test-answer-prediction/discussion/210113), which was held 4 months ago, but I couldn't keep my promise. However, I have no regret because I did my best with really great teammates with the clean and completely no leakage solution and I really enjoyed this competition. Moreover, I learned a lot from @tvdwiele's team's great solution, which I think is one of the greatest solution I saw in the kaggle. 
I agree with Reza that hiding LB score should not become a habit in Kaggle competitions, because if we all hide a score the competition will become not enjoyable for participants and probably will give a not good effect on the kaggle community. However, I sincerely respect the 1st team, because I'm sure we couldn't have won if they didn't hide a score, and their great solution is clearly a tremendous contribution to the community!
Anyway, I really enjoyed this competition. I will take a rest for a while, and will surely come back to Kaggle again !!!  

# Thanks all, see you again!