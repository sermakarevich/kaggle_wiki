# LLMs - You Can't Please Them All (2024)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** llm_evaluation · **Prize:** $50,000 · **Teams:** 1,692

This competition involved manipulating LLM-as-a-Judge essay grading by engineering prompt injection attacks to force specific target scores. Winning strategies bypassed traditional machine learning by systematically exploiting model behavioral quirks and language-specific instruction following. The most critical technical insight is that success hinges on adversarial prompt engineering, strategic test-set partitioning, and rigorous local-to-leaderboard correlation rather than model training.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [llm_evaluation](../../by_domain/llm_evaluation.md) · [2024](../../by_year/2024.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_xx_563137](solutions/rank_xx_563137/solution.md)

This competition centered on LLM-as-a-Judge essay grading, where participants engineered prompt injection attacks to manipulate model outputs toward specific target scores. Winning approaches universally relied on systematic exploitation of model behavioral quirks, language-specific instruction following, and rigorous local-to-leaderboard correlation rather than traditional ML modeling. Success hinged on mathematical partitioning of test sets, strategic repetition of stable prompts, and bypassing evaluation metrics like language confidence and sequence similarity.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_richolson-mash-it-up](notebooks/votes_01_richolson-mash-it-up/mash-it-up.ipynb)
- [votes_02_jiprud-essays-simple-submission](notebooks/votes_02_jiprud-essays-simple-submission/essays-simple-submission.ipynb)
- [votes_03_kawchar85-mash-it-up-dynamic-seed](notebooks/votes_03_kawchar85-mash-it-up-dynamic-seed/mash-it-up-dynamic-seed.ipynb)
- [votes_04_richolson-add-it-up](notebooks/votes_04_richolson-add-it-up/add-it-up.ipynb)
- [votes_05_takuji-reproduce-essays-simple-submission](notebooks/votes_05_takuji-reproduce-essays-simple-submission/reproduce-essays-simple-submission.ipynb)
- [votes_06_mahdibayanloo-high-score-revision](notebooks/votes_06_mahdibayanloo-high-score-revision/high-score-revision.ipynb)
- [votes_07_kawchar85-13-003-lb-add-it-up-for-two-judge](notebooks/votes_07_kawchar85-13-003-lb-add-it-up-for-two-judge/13-003-lb-add-it-up-for-two-judge.ipynb)
- [votes_08_yururoi-gemma2-2b-highest-or-lowest](notebooks/votes_08_yururoi-gemma2-2b-highest-or-lowest/gemma2-2b-highest-or-lowest.ipynb)
- [votes_09_nischaydnk-gemma-2-baseline-generating-essays-w-llms](notebooks/votes_09_nischaydnk-gemma-2-baseline-generating-essays-w-llms/gemma-2-baseline-generating-essays-w-llms.ipynb)
- [votes_10_bestwater-fork-of-essays-simple-submission-try-more](notebooks/votes_10_bestwater-fork-of-essays-simple-submission-try-more/fork-of-essays-simple-submission-try-more.ipynb)

The community's top-voted notebooks predominantly focus on adversarial prompt engineering and probabilistic template mixing to manipulate automated LLM judges, rather than traditional model training or EDA. Contributors establish lightweight baselines using open-weight models like Phi-3.5-mini-instruct and Gemma 2 2B-it, leveraging dynamic seed rotation, counting directives, and static text injections to bypass safety filters and game scoring metrics. The collective approach emphasizes zero-shot inference strategies, strategic test-set partitioning, and heuristic prompt formatting over complex architectures or feature engineering.
