# Google Research Football with Manchester City F.C. (2020)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** sports_simulation · **Prize:** $6,000 · **Teams:** 1,138

This competition required developing advanced agents for the Google Football simulation environment, focusing on complex strategic classification. Winning solutions predominantly utilized deep reinforcement learning combined with curriculum learning and self-play to manage the sparse reward structure. The most critical technical insight was the necessity of combining custom reward shaping with robust distributed training architectures to effectively model environmental asymmetries.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [sports_simulation](../../by_domain/sports_simulation.md) · [2020](../../by_year/2020.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_25](solutions/rank_25/solution.md)
- [rank_xx_200879](solutions/rank_xx_200879/solution.md)

This competition centered on developing high-performing agents for the Google Football simulation environment, with top solutions heavily leveraging deep reinforcement learning, curriculum learning, and self-play. Winning approaches consistently combined custom reward shaping, dynamic feature engineering, and distributed training architectures to overcome sparse rewards and environmental asymmetries, while a minority explored gradient-boosted models or rule-based heuristics as viable alternatives.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_piotrstanczyk-gfootball-template-bot](notebooks/votes_01_piotrstanczyk-gfootball-template-bot/gfootball-template-bot.ipynb)
- [votes_02_yegorbiryukov-gfootball-with-memory-patterns](notebooks/votes_02_yegorbiryukov-gfootball-with-memory-patterns/gfootball-with-memory-patterns.ipynb)
- [votes_03_piotrstanczyk-gfootball-train-seed-rl-agent](notebooks/votes_03_piotrstanczyk-gfootball-train-seed-rl-agent/gfootball-train-seed-rl-agent.ipynb)
- [votes_04_sx2154-gfootball-rules-from-environment-exploration](notebooks/votes_04_sx2154-gfootball-rules-from-environment-exploration/gfootball-rules-from-environment-exploration.ipynb)
- [votes_05_garethjns-convolutional-deep-q-learner](notebooks/votes_05_garethjns-convolutional-deep-q-learner/convolutional-deep-q-learner.ipynb)
- [votes_06_tchaye59-gfootball-ppo-agent](notebooks/votes_06_tchaye59-gfootball-ppo-agent/gfootball-ppo-agent.ipynb)
- [votes_07_mlconsult-1149-ish-bot-rl-approximation](notebooks/votes_07_mlconsult-1149-ish-bot-rl-approximation/1149-ish-bot-rl-approximation.ipynb)
- [votes_08_devanshu125-starter-notebook](notebooks/votes_08_devanshu125-starter-notebook/starter-notebook.ipynb)
- [votes_09_eugenkeil-simple-baseline-bot](notebooks/votes_09_eugenkeil-simple-baseline-bot/simple-baseline-bot.ipynb)
- [votes_10_garethjns-deep-q-learner-starter-code](notebooks/votes_10_garethjns-deep-q-learner-starter-code/deep-q-learner-starter-code.ipynb)

The top-voted notebooks for the GFootball competition primarily focus on educational tutorials and utility templates, establishing rule-based baselines and exploring environment physics. Participants extensively experiment with reinforcement learning architectures, including DQN, PPO, and transformer-based models, while also demonstrating supervised approximations using historical play data. A strong emphasis is placed on observation preprocessing, environment API integration, and practical training workflows tailored to Kaggle's compute constraints.
