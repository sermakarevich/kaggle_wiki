# SaltyFish:  Current 2nd place solution

- **Author:** Hank
- **Date:** 2020-12-13T02:25:03.693Z
- **Topic ID:** 202977
- **URL:** https://www.kaggle.com/competitions/google-football/discussion/202977
---


It has been a great pleasure to join this football competition on Kaggle! We thank the **Kaggle team**, **Manchester City**, and **Google research** for the effort of making this happen! It seems that the gfootball team launched this competition in early 2020 and was intended to hold the final on ICML. Unfortunately, it is a tough year...... and we hope everybody is okay. Back to the competition, we also wanna thank all the participants, and it is you guys that make this competition wonderful and exciting! Special thanks to **Wekick**, your agents are really impressive and we also learned a lot from you.

### Summary
Generally speaking, we train our agents through **reinforcement learning** by integrating **PVE** and **Selfplay**. Under **limited computation resources**, it is hard for the agents to learn from scratch (selfplay) in such a difficult environment (long-time horizon and sparse reward). By first training against the easy bot (difficulty_level = 0.05) and then the hard bot (difficulty_level = 1.0) until convergence, our agents get some clue on offense (e.g., dribbling the ball from backcourt to frontcourt, shooting skill). The selfplay phase then enables the agents to learn defense skills and further enhances the offense skill by learning passing skills. Let's get into some details.

### Algorithm
We use distributed IMPALA implemented in our framework **RLEase**. RLEase is a highly efficient reinforcement learning based library developed by [Netease Fuxi Lab](https://fuxi.163.com/en/), which both incorporates state-of-the-art algorithms (such as IMPALA, APEX-rainbow, PPO, VDN, QMIX, etc.) and supports distributed training, models' auto testing, imitation learning and offers an easy API to incorporate new game environments. The framework looks like this:
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F939404%2Fa38228598d92a6254426204c2f03b026%2FRLease_struc.png?generation=1607673598249995&alt=media)

### Feature
We first tried the simple115 wrapper that is mostly based on absolute values, which turned out to be lacking generalization capabilities. Then we extended it to the multi-head vector input by adding relative information and grouping related features into one head. Besides, **surgery** is also used to add extra features since training from the very beginning is both costly and not feasible under limited resources, just like what [OpenAI Five](https://openai.com/projects/five/) did. The figure below shows what the multi-head vector inputs look like, where the blue columns represent the original input and the red columns and texts represent the surgery part.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F939404%2Ffacb024666627b89576cfb62618efe2d%2Fmulti_head_vec.png?generation=1607668154777146&alt=media)

### Network
We use several fully-connected layers. See Figure below:
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F939404%2F892538fb2739d7d96dd4059fc8e4be87%2Fnetwork.png?generation=1607667587785648&alt=media)

### Action
 <br />We use different action sets for the algorithm in different 'ball_owned_team' modes (i.e., 0, 1, and -1). The main purpose is to ignore the unnecessary actions and reduce the exploration space. For example, when one player of our team has the ball, there is no need to choose the SLIDING action. For each 'ball_owned_team' mode, we simply generate a corresponding legal/illegal mask vector to indicate which of the 19 actions can be or cannot be taken. The output of the policy network (i.e., the probability of taking each action) will be updated according to the mask vector. We list the illegal actions in each 'ball_owned_team' mode as follows:
&nbsp; &nbsp; *ball_owned_team* = 0: SLIDING
&nbsp; &nbsp; *ball_owned_team* = 1: LONG_PASS, HIGH_PASS, SHORT_PASS, SHOT, DRIBBLE, STOP_DRIBBLE
&nbsp; &nbsp; *ball_owned_team* = -1: LONG_PASS, HIGH_PASS, SHORT_PASS, SHOT, DRIBBLE, STOP_DRIBBLE, SLIDING

 <br />Although such a trick can accelerate learning by avoiding unnecessary actions, it also makes our algorithm unable to learn some strong policies. For example, in the last few weeks of this competition, we found that one entry of WeKick had learned the skill of passing the ball between players without stopping the ball. When the ball was flying from the passer to the receiver, the receiver had already chosen the most appropriate position and facing direction for performing the next pass. Once the ball got very close to the receiver (we found that the `ball_owned_team' at that time was still -1), the ball would be passed to the next receiver. This kind of ball-passing tactic really impressed us and we realized that our model cannot pass the ball in the same way. Therefore, in the last week, we trained another model without legal action masks. This no-legal-action model actually has the highest score (1597.5) among all our submitted models at the end of the extra evaluation week. Interestingly, the highest score achieved by our legal-action models is 1597.0. The no-legal-action model successfully learned the ball-passing skill, though not as skillful as WeKick. We expect it will perform better if there are another extra week and more computation resources for training...

### Reward
For the PVE training, we use the scoring reward and checkpoint reward. The latter is also provided by the gfootball environment (please refer to the gfootball paper). We found that using the checkpoint rewards is really helpful in the early training stage because such rewards are the most straightforward for encouraging the player to take the ball from the backcourt to the frontcourt and make a goal. At the end of the PVE training phase, our model can beat the hard bot (difficulty_level = 1.0) with a goal difference higher than 10. However, the disadvantage of the checkpoint rewards is that the behavior of the player output by the model is always dribbling the ball (maybe with sprint). In fact, the PVE-trained model is not a strong model and the learned policy is very easy to exploit. The only purpose of using the checkpoint rewards is to let our agent get some clue on the offense.<br />

For selfplay training, we use the scoring reward and abandon checkpoint reward to let our model learn more sophisticated behaviors. Note that the model is based on the PVE-trained model, which is good at dribbling, shooting, and scoring. Therefore, the reward signals are not that sparse in selfplay.<br />

We also tried different shaping rewards in order to learn models with different behavior styles, such as using ball possession rewards (e.g., 0.1 for getting the ball and -0.1 for losing the ball possession) to encourage tighter defense and using ball passing rewards (e.g., 0.01 for a successful pass and -0.01 for an unsuccessful one) to get a pass-favored policy. The positive result is that with different shaping rewards, the behavior styles learned by the models are quite different. For example, with the ball passing rewards, the number of passes executed and the number of passes completed of the corresponding model in a match is at least two times higher than those of the other models. However, none of the shaping rewards adopted were able to train very strong models. The reasons are two-fold. Firstly, setting an appropriate value for each type of reward is a difficult problem and needs tedious tuning. Secondly, our shaping rewards actually are not directly related to the goal of scoring, which is also pointed out by the **Raw Beast** team.

### Resource
During the first several months before the Kaggle competition, we only have 80 CPU cores and it takes ages to get the model to work (around 190k episodes per week). The training scale is similar to that of [liveinparis](https://www.kaggle.com/c/google-football/discussion/201376)) and after training for two weeks, the model can reach up to 1400+ on the previous leaderboard before Kaggle. For the Kaggle competition, we use 1000 CPU cores for each experiment (20k+ fps in our framework) and a maximum of 2500 CPU cores in the last two weeks (1000 for non-legal action masks training, 1000 for adding pre-16 steps action surgery training, and 500 for curriculum training and imitation learning). In addition, GPUs are not necessary since we use vectors as inputs.

### Other methods we tried:
1. ELO-based Opponent Selection: We tried to select the opponent by using the Elo rank during selfplay, which turns out to be similar to the performance of selecting the newest opponent with a certain ratio (70%) in this football environment.
2. Curriculum Learning and Imitation Learning：We also used curriculum learning to help our agents to learn useful skills such as shooting from the middle of the field during freekick (see the gif bellow). Besides, we also cloned the behavior of Wekick and put the model in our opponent pools.
![](https://pic1.zhimg.com/50/v2-ead94061921f49028929cc30cdf10afc_r.gif)
3. Action Semantics Network: We tried the action semantics network (ASN), which is proposed in an ICLR2020 paper (https://openreview.net/forum?id=ryg48p4tPH). The motivation of using ASN is that in this football scenario, different actions of a player may require differnt observations. For example, for applying the SLIDING action, a player should pay more attention to the ball and the player controlling the ball. And for applying the SHOT action, the player should take the ball, the opponent goalkeeper, maybe the opponent players nearby as well into consideration. However, our computation resources are limited and this model is still in the training process.
4. Behavior Tree as Macro Action: We extended the action space size from 19 to 20 by adding a new action 'behavior tree' and trained a new model. This new action means to get the behavior of the player controlled according to a behavior-tree AI. You can simply treat a behavior-tree AI as a rule-based AI. Most importantly, such a behavior-tree AI is a python version of the **eliza_controller** in the internal C++ code of the gfootball_engine, namely the internal bot provided by the environment. The motivation for utilizing the internal bot is that such a bot is good at ball passing and ball controlling. We believe that a stronger model can be obtained if it has the ball passing and ball controlling skills of the internal bot. However, this model is still in the training process under limited resources.
5. Graph Neural Networks: We also tried the graph neural networks (such as GCN and GAT) to extract features. The features of the players are designed as a fully connected graph, where we represent the players' information with the graph's nodes and relations between players with edges. However, this model is still being trained under limited resources.

### Some interesting stuff:
1. We found that the goalkeeper may keep dribbling from its own goal to the opponent's goal in one of the early models we trained, LOL...
![](https://pic4.zhimg.com/50/v2-ecf0fe0cde3aaf27035fa4d31dd42373_r.gif)

2. The game version changing from 2.6 (left) to 2.8 (right) replaces the guards with the fronts during the kickoff, which makes one of our models' kicking-off strategy (see the gif below) useless since the guards tend to run back while the fronts tend to kick forward.
![](https://pic4.zhimg.com/50/v2-7626e3f78b67489adc87965e9d13976d_r.jpg)
![](https://pic3.zhimg.com/50/v2-63591ea9d7262b08f18b6cbdaa67a66a_r.gif)
