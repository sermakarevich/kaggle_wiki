# 25th place Solution using Reinforcement Learning

- **Author:** Felix Yu
- **Date:** 2020-12-03T12:48:00.373Z
- **Topic ID:** 201161
- **URL:** https://www.kaggle.com/competitions/google-football/discussion/201161

**GitHub links found:**
- https://github.com/flyyufelix/google_research_football_kaggle

---

### Solution Summary

First I applied imitation learning (i.e. behavioral cloning) to train a good model, and then used it to initialize the weights of my reinforcement learning agent.

PPO was then used to train the agent again a fixed set of opponents from public kernels. a KL divergence term was added to stabilize training.

Last of all, I adopted self-play to allow the agent to self improve and used "league training" to avoid self-play from breaking down.

My final solution is RL agent + minor patch on defense using fixed rules. 

Detailed account of my solution can be found in this blogpost: https://flyyufelix.github.io/2020/12/02/google-football-rl.html 

### Source code

I used stable-baseline3 written in Pytorch for RL training. I made several minor changes to incorporate pre-trained models, better model saving, and added the KL term.

Other tools I used including hydra for managing hyperparameters, Weights & Biases for visualizing the rewards and logging, and docker for standardizing the dev environment.

My source code for imitation learning and reinforcement learning training can be found here: https://github.com/flyyufelix/google_research_football_kaggle