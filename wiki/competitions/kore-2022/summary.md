# Kore 2022 (2022)

**Modality:** image · **Task:** other · **Metric:** other · **Domain:** simulation_games · **Prize:** $15,000 · **Teams:** 469

The competition required managing shipyards and fleets in a real-time, toroidal grid-based strategy simulation. Winning approaches were dominated by highly tuned rule-based heuristics and economic modeling that leveraged look-ahead simulations. The most critical technical insight is the necessity of dynamic thresholding and robust toroidal state management to optimally balance aggressive expansion with defensive fleet maintenance.

---

**Tags:** [image](../../by_modality/image.md) · [other](../../by_task/other.md) · [other](../../by_metric/other.md) · [simulation_games](../../by_domain/simulation_games.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_20](solutions/rank_20/solution.md)
- [rank_34](solutions/rank_34/solution.md)

This Kaggle competition focused on a real-time grid-based strategy simulation where agents manage shipyards, fleets, and resource mining across a toroidal board. Winning approaches were overwhelmingly dominated by highly tuned rule-based heuristics and economic modeling, leveraging look-ahead simulations and scoring functions to balance aggressive expansion with defensive fleet management. A minority of top solutions explored neural architectures, framing the action space as causal language modeling or graph-based prediction tasks.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_bovard-kore-intro-i-the-basics](notebooks/votes_01_bovard-kore-intro-i-the-basics/kore-intro-i-the-basics.ipynb)
- [votes_02_lesamu-reinforcement-learning-baseline-in-python](notebooks/votes_02_lesamu-reinforcement-learning-baseline-in-python/reinforcement-learning-baseline-in-python.ipynb)
- [votes_03_bovard-kore-intro-ii-mining-kore](notebooks/votes_03_bovard-kore-intro-ii-mining-kore/kore-intro-ii-mining-kore.ipynb)
- [votes_04_bovard-kore-intro-iv-combat](notebooks/votes_04_bovard-kore-intro-iv-combat/kore-intro-iv-combat.ipynb)
- [votes_05_bovard-kore-intro-iii-expanding-the-empire](notebooks/votes_05_bovard-kore-intro-iii-expanding-the-empire/kore-intro-iii-expanding-the-empire.ipynb)
- [votes_06_huikang-kore-2022-match-analysis](notebooks/votes_06_huikang-kore-2022-match-analysis/kore-2022-match-analysis.ipynb)
- [votes_07_edwardcrookenden-kore-starter-6th-in-beta-rule-based-agent](notebooks/votes_07_edwardcrookenden-kore-starter-6th-in-beta-rule-based-agent/kore-starter-6th-in-beta-rule-based-agent.ipynb)
- [votes_08_gabrielmilan-drl-ga-starter](notebooks/votes_08_gabrielmilan-drl-ga-starter/drl-ga-starter.ipynb)
- [votes_09_robga-kore-episode-scraper-match-downloader](notebooks/votes_09_robga-kore-episode-scraper-match-downloader/kore-episode-scraper-match-downloader.ipynb)
- [votes_10_solverworld-kore-beta-1st-place-solution](notebooks/votes_10_solverworld-kore-beta-1st-place-solution/kore-beta-1st-place-solution.ipynb)

The community's top-voted notebooks primarily focus on foundational tutorials for the Kore Fleets game mechanics, alongside rule-based heuristic baselines and reinforcement learning approaches (PPO and GA-optimized CNNs). They also provide essential utility scripts for replay parsing, match analysis, and episode downloading, culminating in a complete 1st-place rule-based solution that emphasizes dynamic thresholding and toroidal grid state management.
