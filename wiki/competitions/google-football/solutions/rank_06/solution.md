# Solutions of team "liveinparis" with codes (6th place) 

- **Author:** seungeun07
- **Date:** 2020-12-04T15:42:23.433Z
- **Topic ID:** 201376
- **URL:** https://www.kaggle.com/competitions/google-football/discussion/201376

**GitHub links found:**
- https://github.com/seungeunrho/football-paris

---


<br />
Hi, I'm Ross Seungeun Rho from the team "liveinparis". I'm a research engineer and worked three years for applying RL into the game world or game AI. This is my very first time participating in RL competition and it was a huge fun! Thanks for all the relevants including Kaggle Team, Google Research, Manchaster City F.C., and all the participants. I'd like to share our approach and [source code](https://github.com/seungeunrho/football-paris). I hope it might be helpful to someone. 


<br />
## Overview, self-play RL from scratch

I reckon the core value of our approach is its simpleness and straightforwardness. Not much of a tweaks or tunning. Our agents trained solely via self-play RL from scratch. Randomly initialized agents(neural network) starts training through the experiences from the matches against itself. The network is saved at every fixed interval (about an hour), and these saved models compose an opponent pool. Then the opponent is sampled from the pool. 50% of the opponent comes from the latest 10 models, and the others come from uniform random sampling from the whole pool. This means our agent is trained and reinforced against the whole agents in the pool. At the time of final submission, about 380 agents were in the pool. We used PPO(Proximal Policy Optimization, Schulman et al.) as our model-free optimization algorithm.  

<br />
## Hierarchical Action Space

Original action space has 17 actions in total. However, we thought that 17 actions does not have equal weight of importance. Agent could enjoy efficient exploration if it can explore according to each action's importance. Therefore, we combined 8 directional move actions into one "move action". This makes 17 actions to 10 actions total. Agent first choose action out of remaining 10 actions, and then the direction is chosen only in case the "move action" is selected. This means we have a hierarchy of action space.  
I think this helps more efficient exploration and it helps neural network to express more succint syntax, though I haven't conducted apple to apple comparison.  


<br />
## Reward Shaping

To deal with sparsity, we designed rewards beyong scoring. We thought it is very important to guarantee zero-sum rewards(sum of the rewards for our agent and the opponent is equal to zero). Otherwise, agent might be able to exploits the reward design. We gave three types of rewards : scoring, ball position, yellowcard. You can find more details [here](https://github.com/seungeunrho/football-paris/blob/main/rewarders/rewarder_basic.py).
1. scoring : +5 for our goal, -5 for opponent goal.
2. ball positoin 
We devided the field into 5 zones, and corresponding amount of reward is given every step. This reward gives a pressure for agents to carry the ball forward.
 our penalty zone(-0.006)
 our zone(-0.003), 
 middle(0.0)
 opponent zone(+0.003)
 opponent penalty zone(+0.006). 

3. yellowcard : -1 for our card, +1 for opponent card.


<br />
## Network architecture 

Embedding a ball features, controlling(active) player features, game status features were straight forward. We reckon a couple of linear layers with non-linear activations are enough. But we had to decide how to represent the features of 11 team players and opponent team players. To deal with multiple, but equally structured inputs, we tried a few architectures such as transformer based one, pooling based one, simple attention based one, and 1d-conv. We trained each network against a medium level rule-based AI and compared the learning curve(how fast each agent achieves 90% of win rate). According to the experiments, 1d-conv architecture outperformed others so we stick to it. 

<br />
## Action Blocking 

We can largely reduce the exploration space with the help of human insight. However, it is very important to not block the potential useful actions. Thus we carefully blocked some of the actions under certain situations. This means that the logits of blocked actions are masked to -inf before the softmax layer, so that corresponding action's probability goes to zero.

Some examples of our blocked actions is as follows:
- Too far, no shot  (shot is blocked until the ball is close enough to opponent goalpost)
- All types of pass actions are blocked unless we owns the ball (or close enough to the ball)
- Releasing sticky actions become available only if corresponding sticky action is active

<br />
## Distributed training with moderate computation 

Actor proceeds simulation and send rollouts(transition tuples of horizon length 30) to the central learner. Learner updates the agent with provided rollouts. Since we chose on-policy update algorithm, we used a trick to ensure perfect on-policyness(behavior policy and learning policy are equal). Actor periodically stops simulation process when the learner is updating the policy. Actor resumes simulation when it receives the newest model from the learner after training.
We used 1 actor per 1 cpu core.  Our final version of agent is trained with 30 cpu cores and 1 gpu for 370 hours (cpu: AMD Ryzen Threadripper 2950X, gpu : RTX 2080). This is equivalent to 450,000 episodes, and 133M times of mini batch updates(single mini batch composed of 32 rollouts, each rollout composed of 30 state transitions).



<br />
## Evaluation

It is hard to estimate exact performance of self-play trained agent. We used three metrics - LB score, average win rate against the pool, and rule-base AI. First, we regularly upload the agents and check the tendency of LB score. The optimization step of the model and LB score was surprisingly highly correlated(later model achieves higher score). Second, if the win rate against the whole pool of opponent is increase, we can assure that our training process is legit. Thus, we recorded every win rate against each of the opponent and checked the average value. Last, we allocate one "evaluator" actor for the evaluation purpose. Evaluator make matches between latest trained agent against rule-base AI. The data made from the evaluator never sent to the learner(similar to validation data in supervised learning). Although our agent never faced Hard level rule based AI during the training process, it achieved 92% of winrate.





<br />
## Why "liveinparis"? (Less important)

Before the competition, I traveled to Paris for three weeks and it was so romantic. Such a beautiful city. I came back to Korea, and two weeks of quanrantine started. During the period, I was looking for something fun and I found out this competition. 90% of the codes were written during the quarantine periods. I came up with the team name as such, since my mind is still left in Paris.

<br />
I welcome any type of questions or comments. Thank you for all.
