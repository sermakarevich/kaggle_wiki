# TamakEri: 5th place solution ⚽️

- **Author:** kyazuki
- **Date:** 2020-12-15T06:48:34.750Z
- **Topic ID:** 203412
- **URL:** https://www.kaggle.com/competitions/google-football/discussion/203412

**GitHub links found:**
- https://github.com/YuriCat/TamakEriFever
- https://github.com/DeNA/HandyRL

---

> TamakEri (“球蹴”) means “play with ball” in Japanese.

Congratulations to the winners! 🎉
Thanks to all participants, Kaggle team, Manchester City and Google Research for exciting games! ⚽️

Our team participated in this competition with about three weeks left to the deadline. We have been working towards winning by using reinforcement learning (RL). Fortunately, we got 5th place and we are happy to share our solution and [code](https://github.com/YuriCat/TamakEriFever) with the kaggle community.

Special thanks to my teammate @yuricat !!


# Overview

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F263142%2F9e44f206976c657267718188cd130bfb%2Foverview.png?generation=1608013227102716&alt=media)

We mainly trained our agents with (deep) reinforcement learning on a learner-actor architecture like [IMPALA](https://arxiv.org/abs/1802.01561). Our neural network model is trained through self-play combined with single-play games against various opponent agents (rule-based bots, built-in AI, etc).

In the early steps of learning, we simultaneously used supervised learning (SL) with the top players' replays for the purpose of helping with the start of RL. The effect of supervised learning decayed as the training progressed, and the model was finally being trained only with reinforcement learning.

Our model consists of multi-head self attention, CNN, GRU, and MLP networks. The detailed model and input features are described later.

Our agents were mainly evaluated against a hard-level built-in AI (i.e. team difficulty = 1.0) that is implemented in the football game engine. On the last day of the competition, the win-rate of the latest model reached ~90% against the built-in AI and was still getting higher!
(However we found out just before the deadline that we couldn't submit the next model while scoring the previous model, so we couldn’t submit the latest (ensemble) model 😭😭😭 . We will make use of this experience at the next BIG match!! ⚽️)

[Our implementation script](https://github.com/YuriCat/TamakEriFever) is based on OSS RL library [HandyRL](https://github.com/DeNA/HandyRL).


# Algorithm and Training

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F263142%2F5ebb310566f08e2fee190c4fba6c1e24%2F2020-12-13%2013.15.36.png?generation=1608013364797563&alt=media)

## Main algorithm
* Off-policy distributed reinforcement learning
* TD(λ) + importance sampling (clipped variant)


We used an off-policy distributed reinforcement learning to efficiently update an agent’s policy from the results of a large number of games. The learning algorithm is based on a policy gradient algorithm. The model learns policy, value, and return. Our value estimates final game outcome, and our return estimates discounted score reward. Then our policy maximizes both of them. In other words, the policy learns to maximize the expectations of scoring a next goal and winning a game. In our training, when one of the teams scores, the calculation of return is reset to break the episode down into before and after scores.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F263142%2F1d347faa39aa3b6cc75ceae55e65f4c1%2F2020-12-11%2017.08.35.png?generation=1608013435775391&alt=media)


## Losses

#### RL loss
* Policy loss
  * importance sampling (1-step Retrace) * advantage * log(policy)
  * advantage = (value advantage + return advantage) / 2
  * value advantage = UPGO(λ)
  * return advantage = TD(λ)
* Value loss
  * MSE
  * target = λ-value (TD(λ))
* Return loss
  * Huber loss (SmoothL1Loss)
  * target = λ-return (TD(λ))
* Entropy loss
#### SL loss
* Policy loss 
  * NLL (Negative Log-Likelihood) loss
  * target = replays’ action
* Value loss
  * MSE
  * target = outcome

The advantage, which is used in the RL policy loss, is an average of value and return advantages. The value advantage is calculated based on UPGO(λ), which is combined with upgoing policy update (UPGO) and λ-value. The return advantage is calculated based on λ-return. The policy loss is calibrated by using a clipped importance sampling weight between behavior policy and target policy (1-step Retrace). The value target is computed based on a score difference with tanh to consider the degree of win/lose. That means when the score is 4-1, the outcomes of both players are tanh(4-1)=0.995 and tanh(1-4)=-0.995. When the score is 2-1, the outcomes are 0.76 and -0.76. In the beginning of the competition, we trained the model only with the outcome, so the above idea was used to encourage the agent to go for more scores. After that, we introduced the score as an immediate reward at the end of the competition. Now, we expect that the naive outcome -1(lose), 0(tie), 1(win) with immediate score rewards will also work fine.

The score reward (+1/-1) is used to calculate the return target with a discount factor. Note that we also tried a checkpoint reward similar to the one described in [the original paper](https://arxiv.org/pdf/1907.11180.pdf).

The percentage of supervised data in an experience buffer started with 10%. We manually reduced the ratio of supervised learning through training by removing the supervised data from the buffer. When the accuracy of the predicted action in supervised learning saturated, the ratio was set to 0%. From that timing, the model was trained only with reinforcement learning.

## Training settings (see [the code](https://github.com/YuriCat/TamakEriFever/blob/master/config.yaml) for details)

* learning rate with decay (default=3e-8 x batch size)
* optimizer: Adam
* batch size: 156 ~ 400
* buffer size: 3000 (min) - 30000 (max)
* action repetitions: 4 (if an agent choose the action “→” at time t, “→” is repeated next four time steps t, t+1, t+2, t+3)
* SL loss coefficient: 0.01

## Computational resources

* small experiment
  * worker: 96-core CPU
  * learner/trainer: 24-core CPU + 1 GPU (NVIDIA T4) 
* large experiment
  * worker: 96-core CPU x8
  * learner/trainer: 96-core CPU + 4 GPU (NVIDIA T4) 

We used the small setting per experiment in the early phase. In the last three days, we leveraged large amounts of resources in parallel to accelerate multiple experiments (total ~4000 CPUs and ~20 GPUs). The final agent has played a total of ~700k games through the training.


# Features and Model

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F263142%2Fc9f3326262984ded006e46effe668f0e%2Ffeatures_model2.png?generation=1608013747792952&alt=media)

Our model consists of several input features and modules.
* Attention between players (encoder, multi-head self attention, control module)
  * The encoder module embeds the index of all players and game modes, and then encodes the embedding and some features to a fixed tensor
  * The tensor is fed to the multi-head self attention modules to get features considering attentions between all players
  * The control module mainly extracts (decodes) the feature of the active player using like an encoder-decoder attention mechanism based on the output from the previous modules
  * We also tried RNN as control module to manage a long horizon memory, but it didn't improve the performance so much
* Action history (GRU)
  * The latest action history (sequence length = 8) is input to GRU for acquiring the context of actions
  * GRU outputs the latent features of the sequence
* Left vs right player tensor (CNN)
  * This CNN is expected to learn the relationships between left vs right-side players with 1x1 conv and pooling (not for spatial structure)
  * This approach is based on [1st solution](https://www.kaggle.com/c/nfl-big-data-bowl-2020/discussion/119400) of the NFL Big Data Bowl competition
* Head modules (fully-connected networks)
  * Concatenates the features of the previous stages and feeds them into the policy, value, and return networks


# Agents

Our neural network was trained through self-play combined with single-play games against various opponent agents. To keep the winning percentage at 50%, the weights of opponent agents were dynamically changed depending on the progress. The ratio of strong opponents increases when the training agent becomes stronger.

* Self-play agent
    * The latest model is always used for self-play
    * The training is started with 10% self-play and finally ended up with 80%
* Opponent agents when not self-play
    * Simple agents
        * Idle (do nothing), random, run right
    * Rule-based agents (Great kernel agents. Thanks to the authors!)
        * https://www.kaggle.com/yegorbiryukov/gfootball-with-memory-patterns
        * https://www.kaggle.com/eugenkeil/simple-baseline-bot
        * https://www.kaggle.com/mlconsult/1149-ish-bot-rl-approximation
        * https://www.kaggle.com/mlconsult/best-open-rules-bot-score-1020-7
        * https://www.kaggle.com/shotaro/optimizing-tunable-bot-with-optuna
    * Built-in AI
        * Hard-level AI (right_team_difficulty = 1)
    * Past trained agents
        * Agents created by multiple experiments
    * Mixed agents
        * e.g., built-in AI + RL agent, built-in AI + rule-based agent

### Ensemble agent

By the end of the competition, multiple agents had been created. To further improve the accuracy of the policy, we tried an ensemble agent. The ensemble methods may include, for example, (weighted) voting of each agent and (weighted) policy averaging. We adopted the weighted policy averaging for the ensemble agent.

```
policy(agentA) = [0.1, 0.8, 0.1]
policy(agentB) = [0.2, 0.5, 0.3]
policy(agentC) = [0.3, 0.6, 0.1]
weight = {A: 3, B: 1, C: 2}
ensemble policy = (policy(agentA) * 3 + policy(agentB) * 1 + policy(agentC) * 2) / 6 = [0.183, 0.663, 0.133]
```

The win-rate of the ensemble agent achieved a highest score against the built-in AI in the local environment.


# Evaluation

## vs. various agents (1000-step game)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F263142%2F431834d169b7ea12429fdb28579cb707%2FFigure_1-15.png?generation=1608014159413305&alt=media)

Some workers were assigned for evaluation to get the win rate during training. Some of the opponent agents are rule-based agents and the others are trained agents. The above figure shows the win-rate curves of a certain model at the time of saving the model. This graph shows our model was still getting stronger even at the deadline.


## vs. built-in AI (full 3000-step game)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F263142%2Ffe90aaf906feea39281bf57c8c47214a%2Fvs_builtin.png?generation=1608014208575876&alt=media)

The win rate against built-in AI was used as a main metric to evaluate the performance of the agent. We evaluated 1,000-2,000 games to improve the reliability of the win-rate for the submission agents. We found that the rating of leaderboard is highly correlated to the win-rate against the built-in AI. The higher the win-rate against the built-in AI is, the higher the rating of the submission agent is. The win-rate of our final model reached ~90% against the built-in AI.

# Additional features

## New action set

In football, the direction of passing and shooting is important. We analyzed some matches and found that the kick and pass actions might be related to the sticky direction. So, we created a new action set that combined the two actions (Pass/Shot + Direction). With this extension, the quality of pass and shot was enhanced qualitatively, for example  crossing from side space, shot direction, free kicks, and so on.

New action set is like the following.
```
20 = LongPass + Left
21 = LongPass + TopLeft
...
28 = HighPass + Left
...
36 = ShortPass + Left
...
44 = Shot + Left
…
51 = Shot + BottomLeft
```

## Skipping initial steps

In a certain percentage of games during training, the initial frames were skipped by using the rule-base agents (e.g. 30% skipped games and 70% full games). This is expected to increase the variety of the states for the exploration and robustness of the agent. The number of the skipping steps was determined randomly at the start of a match After skipping, the training started from the state on the way.

## Model distillation

We came up with a lot of ideas, but we didn't have much time left to create a new model from scratch. RL from scratch would take too much time! Therefore, we used a technique of model distillation (a.k.a knowledge distillation) to transfer the skills from the past model to the new one. At the start-up of training, the output of a pre-trained model was used as a teacher with reinforcement learning. As a result, the agent was able to beat the rule-based and other agents in a few hours. Note that it’s only applied in the early stages of training.

## Deterministic opponent in self-play

We also used a deterministic policy for the opponents in self-play without frame skip (action repetition). As a result, the trained agent could always play against opponents who are stronger than itself, and it could be balanced with weaker rule-base agents and past models to achieve 50% winning rate.

# Code

https://github.com/YuriCat/TamakEriFever

The implementation code is based on [HandyRL](https://github.com/DeNA/HandyRL), which is an open-source library for distributed reinforcement learning. The library can be applied to many problems of reinforcement learning. Because of its good parallelism, neural network training and episode data generation can scale easily. The simple implementation makes it easy to incorporate your game environments and algorithms into the library. We recommend this RL library for future simulation competitions, if you like it ❤️


-----

P.S. The early agent prefers Marie Curie and Rosalind Franklin to quickly get behind a defender and score a goal.  
<div align="center">
<img src="https://raw.githubusercontent.com/YuriCat/TamakEriFever/master/curie.gif" alt="cuire" width="800px">
</div>

