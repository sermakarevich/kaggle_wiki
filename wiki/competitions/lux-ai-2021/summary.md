# Lux AI (2021)

**Modality:** image · **Task:** generation · **Metric:** other · **Domain:** game_ai · **Prize:** $10,000 · **Teams:** 1,178

The competition required developing autonomous agents for the multi-agent strategy game Lux AI 2021, processing normalized 32x32 observation grids. Winning solutions utilized deep reinforcement learning, combining fully convolutional networks and U-Net variants with Monte Carlo Tree Search. Success hinged critically on rigorous feature normalization, strict action masking, and advanced reward shaping or policy distillation to manage sparse rewards and complex coordination.

---

**Tags:** [image](../../by_modality/image.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [game_ai](../../by_domain/game_ai.md) · [2021](../../by_year/2021.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_xx_294993](solutions/rank_xx_294993/solution.md)
- [rank_xx_300844](solutions/rank_xx_300844/solution.md)

This competition centered on developing autonomous agents for the Lux AI 2021 strategy game, characterized by slow simulation speeds, massive multi-agent coordination, and sparse win/loss rewards. Winning approaches predominantly leveraged imitation learning and deep reinforcement learning, utilizing fully convolutional networks, U-Net variants, and Monte Carlo Tree Search to process normalized 32x32 observation grids. Success heavily depended on rigorous feature normalization, strict action masking, test-time spatial augmentations, and careful reward shaping or policy distillation to overcome computational and credit assignment bottlenecks.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_stonet2000-lux-ai-season-1-jupyter-notebook-tutorial](notebooks/votes_01_stonet2000-lux-ai-season-1-jupyter-notebook-tutorial/lux-ai-season-1-jupyter-notebook-tutorial.ipynb)
- [votes_02_huikang-lux-ai-working-title-bot](notebooks/votes_02_huikang-lux-ai-working-title-bot/lux-ai-working-title-bot.ipynb)
- [votes_03_robga-simulations-episode-scraper-match-downloader](notebooks/votes_03_robga-simulations-episode-scraper-match-downloader/simulations-episode-scraper-match-downloader.ipynb)
- [votes_04_aithammadiabdellatif-lux-ai-reinforcement-learning](notebooks/votes_04_aithammadiabdellatif-lux-ai-reinforcement-learning/lux-ai-reinforcement-learning.ipynb)
- [votes_05_stonet2000-lux-ai-season-1-jupyter-notebook-quickstart](notebooks/votes_05_stonet2000-lux-ai-season-1-jupyter-notebook-quickstart/lux-ai-season-1-jupyter-notebook-quickstart.ipynb)
- [votes_06_glmcdona-reinforcement-learning-openai-ppo-with-python-game](notebooks/votes_06_glmcdona-reinforcement-learning-openai-ppo-with-python-game/reinforcement-learning-openai-ppo-with-python-game.ipynb)
- [votes_07_ilialar-lux-ai-risk-averse-baseline](notebooks/votes_07_ilialar-lux-ai-risk-averse-baseline/lux-ai-risk-averse-baseline.ipynb)
- [votes_08_dwight9339-rule-based-q-learning-agent](notebooks/votes_08_dwight9339-rule-based-q-learning-agent/rule-based-q-learning-agent.ipynb)
- [votes_09_huikang-lux-ai-agent-evaluation](notebooks/votes_09_huikang-lux-ai-agent-evaluation/lux-ai-agent-evaluation.ipynb)
- [votes_10_aithammadiabdellatif-lux-ai-deep-learning-imitate-the-strategy](notebooks/votes_10_aithammadiabdellatif-lux-ai-deep-learning-imitate-the-strategy/lux-ai-deep-learning-imitate-the-strategy.ipynb)

The top-voted notebooks for Lux AI Season 1 primarily focus on establishing foundational tutorials, rule-based baselines, and reinforcement learning pipelines for a grid-based strategy game. Contributors emphasize spatial and temporal feature engineering, reward shaping, and custom environment wrappers to bridge the gap between raw game states and machine learning models. The community also provides practical utilities for replay data collection, agent evaluation, and submission packaging.
