# Google Tunix Hack - Train a model to show its work (2025)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** llm_reasoning · **Prize:** $100,000 · **Teams:** 322

The competition involved fine-tuning open-weight LLMs for complex mathematical reasoning, requiring advanced techniques like reinforcement learning (GRPO) and structured prompt engineering. Winning approaches centered on maximizing throughput and stability on TPU hardware through custom backend patches and advanced attention mechanisms. The single most critical technical insight was the necessity of aggressively trading framework compatibility for memory efficiency to enable larger batch sizes and extended context windows.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [llm_reasoning](../../by_domain/llm_reasoning.md) · [2025](../../by_year/2025.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_664755](solutions/rank_xx_664755/solution.md)

This competition focused on large language model fine-tuning and inference optimization, with top solutions prioritizing memory efficiency and training stability on TPU hardware. Winning approaches centered on custom backend patches, advanced attention mechanisms, and strict context length management to maximize throughput without out-of-memory errors. The prevailing strategy emphasized trading framework compatibility for aggressive memory savings, enabling larger batch sizes and extended context windows.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_mpwolke-tt-tunix-on-tpu](notebooks/votes_01_mpwolke-tt-tunix-on-tpu/tt-tunix-on-tpu.ipynb)
- [votes_02_hemanthreganti-tunix-hack-winner-trajectory-reward-training](notebooks/votes_02_hemanthreganti-tunix-hack-winner-trajectory-reward-training/tunix-hack-winner-trajectory-reward-training.ipynb)
- [votes_03_tvmilitary-google-tunix-hack-starter-gemma-tunix-6-cell-b](notebooks/votes_03_tvmilitary-google-tunix-hack-starter-gemma-tunix-6-cell-b/google-tunix-hack-starter-gemma-tunix-6-cell-b.ipynb)
- [votes_04_danielwycoff-dsa-sft-grpo-nolora-tunix](notebooks/votes_04_danielwycoff-dsa-sft-grpo-nolora-tunix/dsa-sft-grpo-nolora-tunix.ipynb)
- [votes_05_marculera-supervised-fine-tuning-full](notebooks/votes_05_marculera-supervised-fine-tuning-full/supervised-fine-tuning-full.ipynb)
- [votes_07_yekahaaagayeham-guide-gemma-3-fine-tuning-with-tunix](notebooks/votes_07_yekahaaagayeham-guide-gemma-3-fine-tuning-with-tunix/guide-gemma-3-fine-tuning-with-tunix.ipynb)
- [votes_08_angelfencer-descriptive-and-solid-tt-tunix-on-tpu](notebooks/votes_08_angelfencer-descriptive-and-solid-tt-tunix-on-tpu/descriptive-and-solid-tt-tunix-on-tpu.ipynb)
- [votes_09_xreina8-tunix-grpo-gemma-math-reasoning](notebooks/votes_09_xreina8-tunix-grpo-gemma-math-reasoning/tunix-grpo-gemma-math-reasoning.ipynb)
- [votes_10_jayaprakashmurugan-teach-gemma-3-llm-to-reason-gpu](notebooks/votes_10_jayaprakashmurugan-teach-gemma-3-llm-to-reason-gpu/teach-gemma-3-llm-to-reason-gpu.ipynb)

The top-voted notebooks collectively focus on fine-tuning open-weight language models (primarily Gemma 2 and 3 variants) for mathematical reasoning on the GSM8K dataset using reinforcement learning via Group Relative Policy Optimization (GRPO) and supervised fine-tuning (SFT). They emphasize structured prompt engineering with XML-style reasoning tags, custom reward design, and efficient JAX/TPU deployment workflows. While several serve as educational tutorials or baselines, others introduce advanced techniques like trajectory-level rewards, QLoRA, and majority voting for robust evaluation.
