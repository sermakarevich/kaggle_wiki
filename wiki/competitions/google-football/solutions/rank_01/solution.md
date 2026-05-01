# WeKick: Temporary 1st place Solution

- **Author:** fenngming
- **Date:** 2020-12-09T02:45:20.490Z
- **Topic ID:** 202232
- **URL:** https://www.kaggle.com/competitions/google-football/discussion/202232

**GitHub links found:**
- https://github.com/openai/baselines

---

It is a wonderful journey and we learned  a lot from this competition. First of all, let's give all our thanks and respects to the competition holders: Kaggle team, Manchester City and Google research.  I believe your work including the google-football environment and the this competition will inspire the research of multi-agent reinforcement learning, and I look forward to more chanllenging football competitions in the future.

We also want to say thanks to other teams in this competition, especially **SaltyFish**， **Raw Beast** and **kangaroo**.  Your are respectable opponents and we learned and improved a lot by watching games from your agents. 

We totally build our agents using  reinforcement learning and selfplay. Now let's introduce how we made it.

### 1. Training framework
Our training framework is very similar to framwork desribed in  [Deheng Ye, et al](https://arxiv.org/abs/1912.09729); By   sacrificing part of real-time ability, this asynchronous archarchitecture gives us  big flexibility to use  and change computer resources during training.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F5918754%2Fa8debcc5ec7176409dd6484cbb40b243%2Ftapd_20391742_1606986270_41.png?generation=1607481859853081&alt=media)



### 2. Network Architecture

Our model consists of a few dense layers (256 dim each) and a LSTM block(32 steps, 256 hidden size).  PPO from [openai baseline](https://github.com/openai/baselines) is adjusted to our framework for the training. Learning rate is 1e-4 and is fixed. Adam optimizer is used for paramater update. 

SMM feature and CNN block were tested at the very early stage, but soon abandonded due to low traning speed and high memory consumption. Fast adaptation and iteration play more important role in our solution.

To decrease variance of value estimation, we introduce multi-head value(MHV) (as is done in [Deheng Ye, et al 2020](https://arxiv.org/abs/2011.12692)). Rewards are decomposed to different heads, and accumulated with various discount factors. Idea behind is that some events are only highly correlated with recent actions, such as intercepts, offsides and slides, while some events are achieved by sequential decisions on a longer horizon, like goal.

The total value estimation is then the weighted sum of the head value estimates:

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F5918754%2Fa8907af432daa3dfd919bc2e5dfe9c66%2Ftapd_20391742_1607425003_39.png?generation=1607481895547235&alt=media)

### 3. Feature Engineering

We extend the standard 115 dim vectors with some more features :
- relative pose(position, direction) among teammates and opponents
- relative pose between active player and ball
- offside flag to mark potential offside teammates
- sticky actions/card/tried factor status

**Efficiency Gain：**   about 30% training speedup.
**Performance Gain：** No ablation study on performance though, but it is reasonable to believe more features should help the agent make better decisions.

### 4. Reward shaping
Since the scoring rewrad is too sparse, we designed serveral dense rewards to speed up the training and adjust agent play style. During the designing of reward, we thought making it **zero-sum** is very important for self-play.

- intercept & outside & offside: zero-sum, +0.2 for getting possession, -0.2 for losing possession.
- slide: zero-sum, +0.2 for our successful slide, -0.2 for opponent successful slide. We found slide is useful for defence, so we added this reward during early training.
- hold ball: zero-sum, +0.001 if team holds the ball('ball_owned_team' = 0), -0.001 if opponent holds the ball('ball_owned_team' = 1).
- pass: +0.1 for each pass before a goal. This reward is added to scroing reward, because we just want to encourage passing which is helpful for the goal.

Above are general rewards that we used. We also designed some specialized rewards to increase diversity, e.g., reward that encourges agent attacks in middle way (most of our other models prefer attack from the wings).

Besides handcrafted reward shaping, we also utilized GAIL([Jonathan Ho et al](https://proceedings.neurips.cc/paper/2016/file/cc7e2b878868cbae992d1fb743995d8f-Paper.pdf)) to learn from other teams. For example, when we first matched kangaroo, their 'counter attack' style(take ball and go backwards -> pass to golie -> golie high pass to front court) really impressed us. We found it was hard to write a reward to imitate them, so we used GAIL to learn from their replays. Models trained with GAIL were then played as fixed opponents in furthering training, which can enhance robustness of our models. 

### 5. Opponent pool

Although our base models have led the LB from the beginning, and only need to upload models with larger traing epoch to keep advantage from time to time, we still have concerns that naive selfplay converges to local optimum and does not generalize well. To add diversity and robustness to our strategy, League training similiar to that in [Vinyals et al. 2019](https://www.nature.com/articles/s41586-019-1724-z) is adopted. Models with distinct preferences are created independently by reward shaping or learning from demonstrations in the first stage, and further evolve simoutanously by combating with each other. A final model is then trained, with the aim to beat all league. Typical styles include:

1. counter-attack favoured: inspired by [kangoroo](https://www.kaggle.com/c/google-football/leaderboard?dialog=episodes-episode-3997253), submission id 18338177, [demo episode](https://www.kaggle.com/c/google-football/submissions?dialog=episodes-episode-6492181) 

2. short pass favoured: inspired by [SaltyFish](https://www.kaggle.com/c/google-football/submissions?dialog=episodes-episode-5638437), not uploaded

3. holding ball favoured: very interesting one, submission id 18336333, [demo episode](https://www.kaggle.com/c/google-football/submissions?dialog=episodes-episode-6377044).

Since models from different league also improve in themselves, these sub-optimal stratagies exhibit competative skills as well and achieve high elo. Till 8th Dec, kaggle elo for the 1st and the 3rd style are 1705 and 1706 respectively. Internal LB indicates that our final model taking all styles as opponents can get extra 100 elo in advance, compared to our silver candidate.



### 6. Evaluation
Due to the limited play frequency of LB, it usually took 2~3 days to see the real rank of a newly uploaded model. To efficiently evaluate our models, we maintained a model pool and set up a local LB. Each time a new model is trained, it will be added to the model pool and play against with each other. The score of models were calculated accoriding to the standard ELO algorithm. Although the ELO result is not fully transitive (models with lower score may beat those with higher score), the rank of our local LB was highly correlated with the public LB.



