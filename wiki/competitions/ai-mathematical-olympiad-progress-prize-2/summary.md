# AI Mathematical Olympiad - Progress Prize 2 (2024)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** mathematics · **Prize:** $2,117,152 · **Teams:** 2,212

The competition required classifying solutions to advanced mathematical problems under severe latency and hardware constraints. Winning approaches balanced reasoning accuracy with inference efficiency, leveraging techniques such as speculative decoding, quantization, and dynamic branching. Success critically depended on aggressive latency management, KV cache optimization, and robust post-processing to stabilize outputs under tight evaluation server limits.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [mathematics](../../by_domain/mathematics.md) · [2024](../../by_year/2024.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)

This competition focused on solving advanced math problems under strict latency and hardware constraints, pushing participants to balance reasoning accuracy with inference efficiency. Winning approaches diverged between heavy fine-tuning pipelines with speculative decoding and quantization, and lightweight inference-time optimizations like dynamic branching, early stopping, and prompt engineering. Across all top solutions, success hinged on aggressive latency management, KV cache optimization, and strategic sampling rather than relying solely on raw model scale.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_itahiro-deepseek-r1-distill-qwen-7b](notebooks/votes_01_itahiro-deepseek-r1-distill-qwen-7b/deepseek-r1-distill-qwen-7b.ipynb)
- [votes_02_ryanholbrook-aimo-2-submission-demo](notebooks/votes_02_ryanholbrook-aimo-2-submission-demo/aimo-2-submission-demo.ipynb)
- [votes_03_mbmmurad-lb-20-qwq-32b-preview-optimized-inference](notebooks/votes_03_mbmmurad-lb-20-qwq-32b-preview-optimized-inference/lb-20-qwq-32b-preview-optimized-inference.ipynb)
- [votes_04_yekenot-aimo-2-deepseek-r1-distill-qwen-7b-awq](notebooks/votes_04_yekenot-aimo-2-deepseek-r1-distill-qwen-7b-awq/aimo-2-deepseek-r1-distill-qwen-7b-awq.ipynb)
- [votes_05_haoruili-lb24-deepseek-r1-with-more-prompt-engineering](notebooks/votes_05_haoruili-lb24-deepseek-r1-with-more-prompt-engineering/lb24-deepseek-r1-with-more-prompt-engineering.ipynb)
- [votes_06_octaviograu-lb-27-aimo-2-deepseek-r1-distill-qwen-7b-awq](notebooks/votes_06_octaviograu-lb-27-aimo-2-deepseek-r1-distill-qwen-7b-awq/lb-27-aimo-2-deepseek-r1-distill-qwen-7b-awq.ipynb)
- [votes_07_haoruili-lb22-deepseek-r1-distill](notebooks/votes_07_haoruili-lb22-deepseek-r1-distill/lb22-deepseek-r1-distill.ipynb)
- [votes_08_huikang-qwen2-5-72b-instruct-with-tir](notebooks/votes_08_huikang-qwen2-5-72b-instruct-with-tir/qwen2-5-72b-instruct-with-tir.ipynb)
- [votes_09_boristown-qwen-qwq-32b-preview-deepreasoning](notebooks/votes_09_boristown-qwen-qwq-32b-preview-deepreasoning/qwen-qwq-32b-preview-deepreasoning.ipynb)
- [votes_10_quannguyn12-lucky](notebooks/votes_10_quannguyn12-lucky/lucky.ipynb)

The community's top-voted notebooks exclusively focus on inference-only pipelines for mathematical reasoning, leveraging quantized large language models (e.g., Qwen, DeepSeek, QwQ) via vLLM. They emphasize prompt engineering, multi-sequence self-consistency voting, regex-based answer extraction, and strict latency management to comply with Kaggle's evaluation server constraints. Rather than training or feature engineering, the solutions prioritize efficient batched generation, iterative code execution, and robust post-processing to stabilize outputs under tight time limits.
