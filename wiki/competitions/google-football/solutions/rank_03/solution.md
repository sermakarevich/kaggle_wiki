# Raw Beast 3rd place solution

- **Author:** Tom Van de Wiele
- **Date:** 2020-12-01T14:03:06.763Z
- **Topic ID:** 200709
- **URL:** https://www.kaggle.com/competitions/google-football/discussion/200709

**GitHub links found:**
- https://github.com/facebookresearch/torchbeast

---

This has been fun! A big thank you to the Kaggle team, Manchester City and Google research for making the challenge an incredible learning experience. Your support has been excellent throughout the entire period. Simulation competitions give an extra dimension to Kaggle and we were very excited to participate in the first competition that really required reinforcement learning (RL) to excel.

We would like to thank the teams WeKick and SaltyFish for raising the bar for all of us. Your agents are truly impressive and we can’t wait to find out how you approached the exploration problem. Yegor @yegorbiryukov did another great job at building a conceptually simple but highly effective rule based agent which served as an excellent sparring partner for our initial RL agents.

During the past two months we tried hard to master the world’s most popular sport. Let us tell you about our journey that touched on rule based strategies, behavior cloning of top submissions and deep reinforcement learning.

We started this competition with an open mind after both having independently topped the two previous Simulations competitions with a rule-based approach ([@dott1718](https://www.kaggle.com/dott1718) in [ConnectX](https://www.kaggle.com/c/connectx) and @tvdwiele in [Halite](https://www.kaggle.com/c/halite)). Initially, we tried out a rule-based approach to get familiar with the game but it quickly became clear that this was not going to scale, so we moved to the RL setup described next.
 
## Summary of the final strategy
Our final approach is very similar to the effort of the [AlphaStar publication](https://www.nature.com/articles/s41586-019-1724-z.epdf) (see [nature link](https://www.nature.com/articles/s41586-019-1724-z?proof=trueMay) - pseudocode.zip for the implementation details).

We initially train a network using supervised learning to predict the action probabilities of one or more submission ids, given the current state. In our setup, this can already lead to a relatively strong agent (around the 20th place on the leaderboard).

The network from the behavior cloning is then used as the starting point for the actor component of our actor-critic RL approach. During RL, we add a Kullback-Leibler (KL) distribution loss to the original result of the cloning to make sure we don’t completely forget about the policy of the original submissions. Adding the KL stabilizes learning and helps to add diversity to our agents pool, since the resulting RL agents are constrained not to move too far away from the starting point in policy space. We also experimented with an ongoing cloning loss which worked similarly to the KL to the clone.

When learning slows down, we pick the point it ends up with as the starting point for the next round and train it with a KL to that new reference policy.

In our experiments, just like in the AlphaStar effort, it turned out that the strength of the cloned agent correlated highly with the strength of the agent after RL.

## Behavior cloning
We train the cloning policy with the cross-entropy loss of the actions that were selected by the target submissions. We also add an entropy bonus to the loss.

The performance of the cloning gets better as it is fed more data. Assuming that the strategy is [symmetric about the x-axis](https://www.purplemath.com/modules/symmetry.htm), data augmentation can double the amount of data. We used this type of data augmentation for some runs and it typically helped. But it was not always the case, as many agents had clearly asymmetrical behavior, counting also the agents we produced with RL.

Combining different submissions is less obvious since it only really makes sense to combine similar strategies. To decide what submissions are similar, we looked at marginal action frequencies of the agents based on replays of their games and MDS embeddings of action distribution distances of single-submission clones:
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F582611%2Fc2971e87e05265c5fde2fe65490e921f%2Fmarginal_a_probs.png?generation=1606830852270582&alt=media)
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F582611%2F8400b61fc9bfc4dd5ddc99fe8e177df6%2Fmds.png?generation=1606830887009791&alt=media)

Due to limited data available for cloning an agent's behavior, we tried simple ways of transfer learning and experienced a significant boost of the clone performance. In the first approach, the torso of the network was trained to be able to predict the action probabilities of 20 different submissions after concatenating the torso outputs with a one-hot encoding of the submission id. That way, the network is forced to learn generic features which then in turn allows for faster learning in subsequent cloning efforts. Another approach is to pre-train the model on a larger set of other submissions and continue training the network on the data from the target submission.

## Feature engineering
We add a couple of features to the game state to make the observations more Markovian. Some actions, including passing, can take several steps before they are executed. In order to make the agent aware of such actions, we add an encoding of the time since the last pass, shot and sliding.

Additionally, we add several features to reduce the variance during RL:
- Features related to the opponent controlled player - only provided to the value network since this information is not readily available at inference time
- Offside boolean flag for all friendly players. This summarizes the relevant past to know if a player will be penalized with a free kick upon controlling the ball due to the offside rule. That way, the value network can better assess the value of a state, since it learns on unrolls of size 32/64 and we use temporal difference learning for credit assignment.

## Network architecture
We tried several shapes of convolutional networks and made an attempt of using transformers, but quite quickly converged to convolutions-based architecture as a good balance between speed and size of the model. The model consists of blocks of dense layers, 1-D and 2-D convolutions across players, which are concatenated before the last set of dense layers.
- “Active player block” with the features from the active player’s point of view: location, direction of movement and sticky actions.
- “Opponents block” with the 1-D convolution over 11 opponents using their positions and velocities relative to the active player as features.
- “Teammates block” with the same structure as for the opponents.
- “Pairs block” with a 10x11 tensor containing location and velocity of each opponent relative to each teammate and a 2-D convolution over it with average pooling per teammate.
- “Main opponent” with the features of the opponent closest to the ball using the same features.
- “Game data” with the indicator of the team in possession, ball location and speed, game mode.
- “Historical features” like time since last passing or shooting action
- “Active opponent data” for value function only

Building a wider network didn’t bring much benefit and cost quite a lot of resources, but a deeper version was quite efficient and became our final choice. We adjusted the number of layers to get the most out of the network performance, while keeping the runtime and learning time low enough. According to the logs, our submissions take only 0.01-0.15 seconds per action, so we were safe from timeout risk.

## Assessing the agents 
One could have used the public leaderboard to assess the strength of the agents, but, even though it gives a good picture of how the agent behaves against the real opponents, this strategy has a major flaw. The variance of the LB scores is too high. For instance, we had 2 identical agents submitted with 1 day distance between them and after a week they had close to 90 points LB score difference.

In order to judge on the RL progress and to assess the performance of produced agents, we maintained and constantly updated a set of agents, with as diverse strategies as possible. This set included rule based agents we developed, publicly available agents, clones and RL agents. This way we maintained a more flexible and reliable internal LB, where we played enough games to lower the variance, and this way ensured the progress.

## Core Reinforcement Learning 
### General setup
We implemented a custom version in PyTorch of the [IMPALA](https://arxiv.org/abs/1802.01561) architecture for the core RL logic: asynchronous acting and learning with an off-policy correction for the actor-critic agent. That allows us to be data efficient through the use of a replay buffer since acting is relatively slow compared to learning.

Figure from the IMPALA paper:
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F582611%2F1025232766170c8c1e24a496d21e7a4f%2FIMPALA.png?generation=1606830927172363&alt=media)

### Environment
It was only two weeks before the deadline that we realized we were training on an old version of the environment (2.6) where passing was fundamentally broken. After upgrading to 2.8, our agent became a big fan of passing.

### Reward
Initially, we used complex hand crafted rewards with a disjoint setup (1 RL agent per mode) where we had separate rewards for each of 4 game modes: distant from goal/close to goal attack/defense. This was a bad idea and I should have known (Tom in this paragraph). During my time at DeepMind, a common theme was that the solutions got better as the reward was simplified by making it a more straightforward mapping of the real objective (as long as there is at least some reward). When we moved to a straightforward single mode reward for scoring/conceding a goal, RL started working. It turns out that temporal difference learning actually works!

### Acting
Half of the experience in our experiments comes from self-play. Self-play is nice because it always ensures a well matched opponent, is twice as data efficient as playing against other agents and allows for detecting the local blind spots in the current policy. The downside of only doing self-play is that it can lead to cycles.

The second half of the experience comes from playing against a pool of fixed opponents. In our experience, we got better results with a big (about 10) pool of diverse opponent strategies.

The combination of the two data modes made sure we saw few cycles in policy space and typically saw a reliable up going performance trend.

Towards the end of the competition, we experimented with a third data mode: leaderboard experience of our agents - this would allow the agent to become robust against the actual opponents it is matched with. This was added too late and did not end up making it to our best submissions.

### Learning
The discount factor is set to 0.999 and we only use terminal rewards of -1, 0 (end of a half) or 1 for scoring or conceding a goal. The unrolls are set to 32 or 64 and we use a batch size of 1024 transitions. We use a similar loss as the one used in AlphaStar, except for the latent variable which we don’t have in our setup:
- TD-lambda value loss (lambda 0.9)
- IMPALA policy loss. Thank you FAIR and “Heiner the hero” in specific for providing [torchbeast](https://github.com/facebookresearch/torchbeast) - this was key to get the IMPALA policy loss right.
- UPGO policy loss
- Entropy bonus
- KL loss to the initial policy

Additionally, we add a trust-region style KL loss to make sure that the policy does not change too much during a learning iteration (single pass through the data of the replay buffer of 800,000 transitions). Adding this was important to stabilize learning, especially when training without a KL to the original policy.

We use a separate actor and critic architecture without any parameter sharing. The actor and critic parameters are optimized with different Adam optimizers and the learning rate of the critic was typically set to two times the learning rate of the actor. When starting from a clone, it was important not to start updating the actor until the critic was at least fairly decent. Otherwise, the agent would tend to greedily update the policy, especially when training without a KL to the original policy.

### Debugging
Getting RL right is hard. Therefore we spent a lot of effort into developing adequate tools to inspect the learning dynamics. A video of the evolution of the policy and value function while learning is attached for the first 300 steps of a game of self-play.
<a href=https://www.youtube.com/watch?v=QvMgcCJ6iZM&feature=youtu.be&ab_channel=TomVandeWiele" target="_blank">YouTube network probabilities</a>

### Taking it further
We have reasons to believe that the limiting factor in learning progress is the actor data rate. The next step would be to distribute our data gathering across several machines, rather than using the current multi threading data collection which is limited by the number of cores on the learning machine.

## Engineering setup to scale up our experiments
RL is resource greedy and needs hours and days of running to get a good lift in the performance, so getting all the pieces of code as efficient as possible is a must. But RL has even more moving parts to tweak in order to find the best setup: tons of hyperparameters of the NN fitting and the acting-learning routine, NN structure and input features, actor and critic initialization points, pool of the opponents. Therefore we needed an easy way to trigger multiple experiments across the machines at our disposal and the ability to oversee the progress to make necessary corrections. First step was to automate as many steps as possible, starting from setting up and installing the environment (which is not easy), and as we had to use machines with different setups and OS versions, we ended up running all the experiments in docker containers. The code base was relatively static, while experiment setups were constantly changing, therefore we synchronized the work through an s3 bucket: experiment configurations, execution progress and checkpoints, agents, replays.

Given the hardware limits and the necessity to tweak and tune the parameters, each experiment was running in a single container (actor and learner in separate threads), but the next step would have been to synchronize the experience buffer across multiple machines and take the learning to a larger scale.

## Curated list of ideas we couldn’t get to work
- Train with an architecture that shares the torso between the actor and the critic.
- Transformer-based network architecture
- Add summary of the recent past as additional inputs (beyond the features mentioned above). Example: summarize the ball trajectory to be better able to project where the ball will end up.
- Start from a mixture distribution of different initial strategies - and perhaps use a reverse KL to allow the RL to pick the most promising mode
- DQN type agents (we used a margin loss in behavior cloning instead of a cross entropy loss)
- Train RL agents without self-play and without a KL (leads to overfitting)
- Hierarchical reinforcement learning to combine several of our reinforcement learning agents. It turned out that our single best RL agent was better than any combination of our top RL agents.
- Combine the RL agents with rule based strategies - it turns out that it was hard to improve on what our RL agents came up with.
- Overwriting the logits to -infinity for actions that are stated to have no effect (except for the idle action). For example: the right action when the player is already going right. The hope was that this would reduce the search space.
- Mirroring the observation (and correctly translate the actions) to make sure that the player always has a y-value > 0, and that way cut the data space in half. We think that this did not work because either the game or the agents we clone are not symmetric about the x-axis.

## Final remarks
We are happy to [share the submissions of our best WeKick and SaltyFish based agents](https://www.kaggle.com/dott1718/raw-beast-grf-agents).
