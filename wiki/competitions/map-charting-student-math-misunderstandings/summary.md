# MAP - Charting Student Math Misunderstandings (2025)

**Modality:** text · **Task:** metric_learning · **Metric:** map · **Domain:** education_nlp · **Prize:** $55,000 · **Teams:** 1,857

This competition required multi-class classification of student math misconceptions using question text, answers, and explanations. Winning solutions leveraged parameter-efficient fine-tuning of large language models (e.g., Qwen, DeepSeek) combined with rigorous data hygiene and weighted ensembling. The most critical technical insight is the effective use of memory-efficient inference techniques and strategic feature injection to stabilize model outputs across noisy, long-tail class distributions.

---

**Tags:** [text](../../by_modality/text.md) · [metric_learning](../../by_task/metric_learning.md) · [map](../../by_metric/map.md) · [education_nlp](../../by_domain/education_nlp.md) · [2025](../../by_year/2025.md)
**Models:** [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_22](solutions/rank_22/solution.md)

This competition focused on predicting student math misconceptions from question text, answer choices, and student explanations, ultimately framing the task as a multi-class classification or constrained generation problem. Winning approaches consistently leveraged large language models (primarily Qwen and DeepSeek families) fine-tuned via parameter-efficient methods like LoRA/QLoRA, combined with rigorous data hygiene, targeted synthetic augmentation, and multi-stage or weighted ensembling to navigate severe label noise and long-tail class distributions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kishanvavdara-ensemble-gemma-qwen-deepseek](notebooks/votes_01_kishanvavdara-ensemble-gemma-qwen-deepseek/ensemble-gemma-qwen-deepseek.ipynb)
- [votes_02_cdeotte-gemma2-9b-it-cv-0-945](notebooks/votes_02_cdeotte-gemma2-9b-it-cv-0-945/gemma2-9b-it-cv-0-945.ipynb)
- [votes_03_cdeotte-ettin-encoder-1b-cv-0-943](notebooks/votes_03_cdeotte-ettin-encoder-1b-cv-0-943/ettin-encoder-1b-cv-0-943.ipynb)
- [votes_04_cdeotte-modernbert-large-cv-0-938](notebooks/votes_04_cdeotte-modernbert-large-cv-0-938/modernbert-large-cv-0-938.ipynb)
- [votes_05_cdeotte-deberta-starter-cv-0-930](notebooks/votes_05_cdeotte-deberta-starter-cv-0-930/deberta-starter-cv-0-930.ipynb)
- [votes_06_bibanh-lb-0-947-the-art-of-ensemble-v2](notebooks/votes_06_bibanh-lb-0-947-the-art-of-ensemble-v2/lb-0-947-the-art-of-ensemble-v2.ipynb)
- [votes_07_aleaiest-lb-0-945-qwen2-5-32b-gptq](notebooks/votes_07_aleaiest-lb-0-945-qwen2-5-32b-gptq/lb-0-945-qwen2-5-32b-gptq.ipynb)
- [votes_08_maverickss26-map-charting-student-math-misunderstanding-v1](notebooks/votes_08_maverickss26-map-charting-student-math-misunderstanding-v1/map-charting-student-math-misunderstanding-v1.ipynb)
- [votes_09_codingloading-experiment-no-1](notebooks/votes_09_codingloading-experiment-no-1/experiment-no-1.ipynb)
- [votes_10_bibanh-lb-0-944-the-art-of-ensemble](notebooks/votes_10_bibanh-lb-0-944-the-art-of-ensemble/lb-0-944-the-art-of-ensemble.ipynb)

The community's top-voted notebooks primarily focus on adapting large language models and traditional classifiers for a multi-class math misconception ranking task, emphasizing prompt engineering and custom MAP@3 evaluation metrics over complex training pipelines. Contributors consistently highlight memory-efficient inference techniques like LoRA, quantization, and fp16 precision to run 1B–32B parameter models on constrained Kaggle GPUs. The highest-performing approaches rely on strategic feature injection (e.g., majority-vote correctness flags) and weighted rank-based ensembling to aggregate diverse model outputs without extensive fine-tuning.
