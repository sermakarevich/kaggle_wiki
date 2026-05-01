# AI Mathematical Olympiad - Progress Prize 1 (2024)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** mathematics · **Prize:** $1,048,576 · **Teams:** 1,161

This competition required classifying mathematical reasoning problems using text modalities, demanding robust multi-step problem-solving capabilities. Winning solutions combined large language models with iterative code execution, self-consistency decoding, and majority voting to minimize arithmetic errors. The most critical technical insight involved optimizing inference pipelines using quantization and FP16 to manage strict hardware and latency constraints.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [mathematics](../../by_domain/mathematics.md) · [2024](../../by_year/2024.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)

This competition focused on mathematical reasoning and code generation tasks, where top solutions leveraged large language models fine-tuned or adapted for multi-step problem solving. Winning approaches consistently combined iterative code execution with feedback, custom scoring mechanisms, and majority voting to aggregate multiple candidate solutions. Hardware constraints on Kaggle's infrastructure heavily influenced technical choices, driving the use of quantization, FP16 optimizations, and efficient sampling strategies.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_lewtun-updated-code-interpretation](notebooks/votes_01_lewtun-updated-code-interpretation/updated-code-interpretation.ipynb)
- [votes_02_awsaf49-aimo-kerasnlp-starter](notebooks/votes_02_awsaf49-aimo-kerasnlp-starter/aimo-kerasnlp-starter.ipynb)
- [votes_03_abdurrafae-improved-code-interpretation](notebooks/votes_03_abdurrafae-improved-code-interpretation/improved-code-interpretation.ipynb)
- [votes_04_yuanwangzhang-updated-code-interpretation-n-repetitions-17](notebooks/votes_04_yuanwangzhang-updated-code-interpretation-n-repetitions-17/updated-code-interpretation-n-repetitions-17.ipynb)
- [votes_05_olyatsimboy-aimo-zero-shot-sc-deepseekmath](notebooks/votes_05_olyatsimboy-aimo-zero-shot-sc-deepseekmath/aimo-zero-shot-sc-deepseekmath.ipynb)
- [votes_06_thedrcat-aimo-mixtral-baseline](notebooks/votes_06_thedrcat-aimo-mixtral-baseline/aimo-mixtral-baseline.ipynb)
- [votes_07_lewtun-numina-1st-place-solution](notebooks/votes_07_lewtun-numina-1st-place-solution/numina-1st-place-solution.ipynb)
- [votes_08_mbmmurad-submission-with-the-best-nb-new-api](notebooks/votes_08_mbmmurad-submission-with-the-best-nb-new-api/submission-with-the-best-nb-new-api.ipynb)
- [votes_09_quan0095-more-diversity-in-output-improve-score](notebooks/votes_09_quan0095-more-diversity-in-output-improve-score/more-diversity-in-output-improve-score.ipynb)
- [votes_10_ryanholbrook-aimo-submission-example](notebooks/votes_10_ryanholbrook-aimo-submission-example/aimo-submission-example.ipynb)

The top-voted notebooks primarily focus on zero-shot and fine-tuned inference pipelines for mathematical reasoning, leveraging large language models like DeepSeekMath-7B, Gemma 2B, and Mixtral. A dominant theme is combining self-consistency decoding with dynamic code execution and majority voting to mitigate arithmetic hallucinations. Contributors also share practical guides on adapting the Kaggle streaming evaluation API, applying parameter-efficient fine-tuning, and optimizing inference latency under strict time constraints.
