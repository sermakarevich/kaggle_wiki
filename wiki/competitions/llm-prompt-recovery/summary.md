# LLM Prompt Recovery (2024)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** nlp · **Prize:** $200,000 · **Teams:** 2,175

The competition required optimizing text prompts to maximize cosine similarity, emphasizing prompt engineering over traditional model fine-tuning. Winning strategies combined adversarial trigger injection, greedy token optimization, and multi-model ensembling to manipulate evaluation scores. Success critically depended on understanding framework-specific tokenization behaviors and embedding space vulnerabilities.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [nlp](../../by_domain/nlp.md) · [2024](../../by_year/2024.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)

This competition centered on recovering or optimizing text prompts by maximizing a cosine similarity metric, heavily rewarding solutions that exploited tokenizer quirks and embedding space vulnerabilities rather than traditional model fine-tuning. Winning approaches predominantly combined adversarial trigger injection, greedy token optimization, and multi-model ensembling to manipulate evaluation scores. Success hinged on understanding framework-specific tokenization behaviors, leveraging synthetic data generation, and strategically blending mean prompts with cluster-based or gradient-optimized suffixes.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_wlifferth-starter-notebook-generating-more-data-with-gemma](notebooks/votes_01_wlifferth-starter-notebook-generating-more-data-with-gemma/starter-notebook-generating-more-data-with-gemma.ipynb)
- [votes_02_itahiro-perplexity-baseline-phi-2-gemma-7b-it](notebooks/votes_02_itahiro-perplexity-baseline-phi-2-gemma-7b-it/perplexity-baseline-phi-2-gemma-7b-it.ipynb)
- [votes_03_awsaf49-prompt-recovery-with-gemma-kerasnlp-starter](notebooks/votes_03_awsaf49-prompt-recovery-with-gemma-kerasnlp-starter/prompt-recovery-with-gemma-kerasnlp-starter.ipynb)
- [votes_04_aatiffraz-prompt-prediction-w-mixtral-mistral7b-gemma-llama](notebooks/votes_04_aatiffraz-prompt-prediction-w-mixtral-mistral7b-gemma-llama/prompt-prediction-w-mixtral-mistral7b-gemma-llama.ipynb)
- [votes_05_richolson-mistral-7b-prompt-recovery-version-2](notebooks/votes_05_richolson-mistral-7b-prompt-recovery-version-2/mistral-7b-prompt-recovery-version-2.ipynb)
- [votes_06_levantaokkz-llm-prompt-recovey-phi2-model](notebooks/votes_06_levantaokkz-llm-prompt-recovey-phi2-model/llm-prompt-recovey-phi2-model.ipynb)
- [votes_07_minhsienweng-prompt-recovered-by-gemma-mistral-phi](notebooks/votes_07_minhsienweng-prompt-recovered-by-gemma-mistral-phi/prompt-recovered-by-gemma-mistral-phi.ipynb)
- [votes_08_seifachour12-lb-score-0-63](notebooks/votes_08_seifachour12-lb-score-0-63/lb-score-0-63.ipynb)
- [votes_09_nischaydnk-gemma-asking-llm-to-generate-prompt](notebooks/votes_09_nischaydnk-gemma-asking-llm-to-generate-prompt/gemma-asking-llm-to-generate-prompt.ipynb)
- [votes_10_mozhiwenmzw-0-61-llmpr-phi2-sft-model-generate-infer](notebooks/votes_10_mozhiwenmzw-0-61-llmpr-phi2-sft-model-generate-infer/0-61-llmpr-phi2-sft-model-generate-infer.ipynb)

The top-voted notebooks primarily focus on zero-shot and fine-tuned baselines for prompt recovery, leveraging instruction-tuned LLMs like Gemma, Phi-2, and Mistral. Contributors emphasize memory-efficient inference via 4-bit quantization and parameter-efficient fine-tuning (LoRA/PEFT) to overcome Kaggle GPU constraints. The community also shares practical utility pipelines for synthetic data generation, perplexity-based scoring, and robust post-processing to handle model output quirks.
