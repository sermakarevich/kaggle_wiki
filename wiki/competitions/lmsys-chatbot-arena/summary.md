# LMSYS - Chatbot Arena Human Preference Predictions (2024)

**Modality:** text · **Task:** classification · **Metric:** logloss · **Domain:** nlp_chatbots · **Prize:** $100,000 · **Teams:** 1,849

The LMSYS Chatbot Arena competition requires predicting human pairwise preferences for large language models under strict inference constraints. Winning strategies involved parameter-efficient fine-tuning (LoRA/QLoRA) on modern architectures like Gemma-2 and Llama, combined with extensive data augmentation and knowledge distillation. The critical technical insight is the necessity of combining advanced model adaptation with aggressive inference optimization, such as 4-bit quantization and high-throughput serving frameworks like vLLM, to maximize performance within resource limits.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [nlp_chatbots](../../by_domain/nlp_chatbots.md) · [2024](../../by_year/2024.md)
**Models:** [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_16](solutions/rank_16/solution.md)

The LMSYS Chatbot Arena competition focuses on optimizing large language models for pairwise preference ranking under strict inference constraints. Winning approaches predominantly leveraged parameter-efficient fine-tuning (LoRA/QLoRA) on Gemma-2 and Llama architectures, combined with extensive data augmentation, pseudo-labeling, and knowledge distillation from larger foundation models. Successful strategies consistently emphasized inference optimization (quantization, dynamic batching, TTA) and strategic model ensembling to bridge the gap between training capabilities and competition scoring.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_emiz6413-inference-gemma-2-9b-4-bit-qlora](notebooks/votes_01_emiz6413-inference-gemma-2-9b-4-bit-qlora/inference-gemma-2-9b-4-bit-qlora.ipynb)
- [votes_02_emiz6413-training-gemma-2-9b-4-bit-qlora-fine-tuning](notebooks/votes_02_emiz6413-training-gemma-2-9b-4-bit-qlora-fine-tuning/training-gemma-2-9b-4-bit-qlora-fine-tuning.ipynb)
- [votes_03_kishanvavdara-inference-llama-3-8b](notebooks/votes_03_kishanvavdara-inference-llama-3-8b/inference-llama-3-8b.ipynb)
- [votes_04_awsaf49-lmsys-kerasnlp-starter](notebooks/votes_04_awsaf49-lmsys-kerasnlp-starter/lmsys-kerasnlp-starter.ipynb)
- [votes_05_cdeotte-infer-34b-with-vllm](notebooks/votes_05_cdeotte-infer-34b-with-vllm/infer-34b-with-vllm.ipynb)
- [votes_06_shelterw-sft-llama-3-1-8b-instruct-inference](notebooks/votes_06_shelterw-sft-llama-3-1-8b-instruct-inference/sft-llama-3-1-8b-instruct-inference.ipynb)
- [votes_07_siddhvr-lmsys-cahpp-llama3-8b-inference-baseline](notebooks/votes_07_siddhvr-lmsys-cahpp-llama3-8b-inference-baseline/lmsys-cahpp-llama3-8b-inference-baseline.ipynb)
- [votes_08_kishanvavdara-lmsys-llama-3-tpu-train](notebooks/votes_08_kishanvavdara-lmsys-llama-3-tpu-train/lmsys-llama-3-tpu-train.ipynb)
- [votes_09_emiz6413-llama-3-8b-38-faster-inference](notebooks/votes_09_emiz6413-llama-3-8b-38-faster-inference/llama-3-8b-38-faster-inference.ipynb)
- [votes_10_stochoshi-lmsys-baseline](notebooks/votes_10_stochoshi-lmsys-baseline/lmsys-baseline.ipynb)

The community's top-voted notebooks primarily focus on memory-efficient fine-tuning and high-throughput inference of large language models (Gemma-2, Llama-3, Llama-3.1, Bagel-34B) using 4-bit/8-bit quantization and LoRA adapters. They also cover traditional ML baselines (LightGBM, DeBERTa-v3) with custom text features, alongside advanced optimization techniques like dynamic padding, multi-GPU parallelization, vLLM/AWQ acceleration, and TPU training. The collective work emphasizes careful tokenization strategies, hybrid ensembling, and hardware-constrained deployment to handle long-context chatbot arena data effectively.
