# WSDM Cup - Multilingual Chatbot Arena (2024)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** nlp_chatbots · **Prize:** $50,000 · **Teams:** 950

The competition required predicting human preferences in a multilingual chatbot arena by classifying model responses. Top solutions leveraged knowledge distillation from massive teacher models into smaller, efficient student LLMs, combined with sophisticated data curation from preference logs. The most critical technical insight involves optimizing inference through 4-bit quantization and LoRA adapters while stabilizing predictions using test-time augmentation like response swapping.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [nlp_chatbots](../../by_domain/nlp_chatbots.md) · [2024](../../by_year/2024.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_xx_547480](solutions/rank_xx_547480/solution.md)
- [rank_xx_561065](solutions/rank_xx_561065/solution.md)

The competition centered on chatbot preference prediction, where top performers heavily leveraged large language models fine-tuned on curated human preference data, external battle logs, and high-quality pseudo-labeled datasets. Winning approaches consistently combined knowledge distillation from 70B+ teacher models into smaller students (e.g., Qwen2.5-14B, Gemma2-9B), sophisticated data curation strategies, and targeted test-time augmentation or uncertainty-aware routing to maximize inference efficiency and leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_mbmmurad-gemma-2-9b-4-bit-qlora-lb-0-63](notebooks/votes_01_mbmmurad-gemma-2-9b-4-bit-qlora-lb-0-63/gemma-2-9b-4-bit-qlora-lb-0-63.ipynb)
- [votes_02_takaito-wsdm-cup-lb-0-684-only-gemma-2-9b-4-bit](notebooks/votes_02_takaito-wsdm-cup-lb-0-684-only-gemma-2-9b-4-bit/wsdm-cup-lb-0-684-only-gemma-2-9b-4-bit.ipynb)
- [votes_03_hengck23-sft-gemma-2-9b-it-bnb-4bit](notebooks/votes_03_hengck23-sft-gemma-2-9b-it-bnb-4bit/sft-gemma-2-9b-it-bnb-4bit.ipynb)
- [votes_04_takamichitoda-wsdm-apply-previous-lmsys-solution](notebooks/votes_04_takamichitoda-wsdm-apply-previous-lmsys-solution/wsdm-apply-previous-lmsys-solution.ipynb)
- [votes_05_rin2401-wsdm-cup-lmsys-0805](notebooks/votes_05_rin2401-wsdm-cup-lmsys-0805/wsdm-cup-lmsys-0805.ipynb)
- [votes_06_flashai-qwen2-7b-instruct-with-vllm-0-6-3-inference](notebooks/votes_06_flashai-qwen2-7b-instruct-with-vllm-0-6-3-inference/qwen2-7b-instruct-with-vllm-0-6-3-inference.ipynb)
- [votes_07_qianxinyu-wsdm-cup-lb-0-684-only-gemma-2-9b-4-bit](notebooks/votes_07_qianxinyu-wsdm-cup-lb-0-684-only-gemma-2-9b-4-bit/wsdm-cup-lb-0-684-only-gemma-2-9b-4-bit.ipynb)
- [votes_08_faykudbq-gemma-test01](notebooks/votes_08_faykudbq-gemma-test01/gemma-test01.ipynb)
- [votes_09_ravi20076-wsdm2024-baseline-v1](notebooks/votes_09_ravi20076-wsdm2024-baseline-v1/wsdm2024-baseline-v1.ipynb)
- [votes_10_taimour-wsdm-sentiment-analysis-eda](notebooks/votes_10_taimour-wsdm-sentiment-analysis-eda/wsdm-sentiment-analysis-eda.ipynb)

The community's top notebooks primarily focus on efficient inference pipelines for multilingual chatbot arena tasks, heavily leveraging 4-bit quantized LLMs (Gemma-2 9B, Qwen2-7B) with LoRA adapters, dynamic batching, and multi-GPU parallelization. A subset of notebooks establishes classical ML baselines using hand-crafted text statistics, TF-IDF embeddings, and gradient boosting models (CatBoost, LightGBM, XGBoost) augmented with response-swapping symmetry. Across both approaches, practitioners emphasize test-time augmentation via response swapping, prompt engineering, and straightforward statistical feature extraction to stabilize predictions and optimize GPU memory.
