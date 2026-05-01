# NeurIPS 2024 - Lux AI Season 3 (2024)

**Modality:** graph · **Task:** regression · **Metric:** other · **Domain:** space_simulation · **Prize:** $50,000 · **Teams:** 701

The competition required developing autonomous agents for a partially observable, multi-agent strategy game involving resource management and combat. Winning solutions utilized deep reinforcement learning and imitation learning, employing advanced architectures like Transformers and UNets to process complex spatial and temporal game states. Success critically depended on robust state representation techniques and strategic ensembling to effectively navigate the fog-of-war constraints.

---

**Tags:** [graph](../../by_modality/graph.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [space_simulation](../../by_domain/space_simulation.md) · [2024](../../by_year/2024.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_29](solutions/rank_29/solution.md)
- [rank_65](solutions/rank_65/solution.md)
- [rank_92](solutions/rank_92/solution.md)
- [rank_xx_568621](solutions/rank_xx_568621/solution.md)
- [rank_xx_568721](solutions/rank_xx_568721/solution.md)

The Lux AI Season 3 competition centered on developing autonomous agents for a partially observable, multi-agent strategy game involving resource harvesting, relic discovery, and tactical combat. Winning approaches predominantly leveraged deep reinforcement learning and imitation learning pipelines, utilizing advanced neural architectures like UNets, Transformers, and recurrent models (xLSTM, ConvLSTM) to process complex spatial and temporal game states. Success hinged on sophisticated data augmentation, dynamic reward shaping, rigorous simulation engineering, and strategic ensembling or dual-model deployment to navigate fog-of-war constraints and opponent imitation.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_stonet2000-lux-ai-season-3-python-starter-notebook](notebooks/votes_01_stonet2000-lux-ai-season-3-python-starter-notebook/lux-ai-season-3-python-starter-notebook.ipynb)
- [votes_02_egrehbbt-relicbound-bot-for-lux-ai-s3-competition](notebooks/votes_02_egrehbbt-relicbound-bot-for-lux-ai-s3-competition/relicbound-bot-for-lux-ai-s3-competition.ipynb)
- [votes_03_yizhewang3-ppo-stable-baselines3](notebooks/votes_03_yizhewang3-ppo-stable-baselines3/ppo-stable-baselines3.ipynb)
- [votes_04_sangrampatil5150-nuralbrain-v0-5-1-model-train-and-win](notebooks/votes_04_sangrampatil5150-nuralbrain-v0-5-1-model-train-and-win/nuralbrain-v0-5-1-model-train-and-win.ipynb)
- [votes_05_kuto0633-lux-ai-s3-download-episodes-from-meta-kaggle](notebooks/votes_05_kuto0633-lux-ai-s3-download-episodes-from-meta-kaggle/lux-ai-s3-download-episodes-from-meta-kaggle.ipynb)
- [votes_06_junhanzangai-simple-ppo-training](notebooks/votes_06_junhanzangai-simple-ppo-training/simple-ppo-training.ipynb)
- [votes_07_stephenmurph-neurips-heuristic-logics-added](notebooks/votes_07_stephenmurph-neurips-heuristic-logics-added/neurips-heuristic-logics-added.ipynb)
- [votes_08_zakirkhanaleemi-lux-ai-season-starter-notebook](notebooks/votes_08_zakirkhanaleemi-lux-ai-season-starter-notebook/lux-ai-season-starter-notebook.ipynb)
- [votes_09_tsuyoshichiba-relicbound-bot-for-lux-ai-s3-competition](notebooks/votes_09_tsuyoshichiba-relicbound-bot-for-lux-ai-s3-competition/relicbound-bot-for-lux-ai-s3-competition.ipynb)
- [votes_10_scchuy-lux-s3-simpledoubledqn](notebooks/votes_10_scchuy-lux-s3-simpledoubledqn/lux-s3-simpledoubledqn.ipynb)

The top-voted notebooks primarily focus on establishing foundational workflows, ranging from official tutorials and baseline rule-based agents to advanced reinforcement learning pipelines. Contributors extensively explore heuristic navigation with dynamic A* pathfinding and state-tracking, alongside custom RL architectures like PPO and DQN that leverage hand-crafted local-view state representations and delta reward shaping. Additionally, practical utility scripts are provided to streamline replay data acquisition and environment setup for the competition.
