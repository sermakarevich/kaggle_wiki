# Kaggle - LLM Science Exam (2023)

**Modality:** text · **Task:** classification · **Metric:** map · **Domain:** science_qa · **Prize:** $50,000 · **Teams:** 2,664

The competition required multiple-choice science QA using a text modality, necessitating robust Retrieval-Augmented Generation (RAG) pipelines. Winning solutions bypassed direct classification by prioritizing GPU-accelerated retrieval and fine-tuning large language models (7B–70B) with sophisticated ensembling. The most critical technical insight was optimizing context injection and inference efficiency, specifically through memory-optimized layer sharding and advanced vector search techniques like FAISS.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [science_qa](../../by_domain/science_qa.md) · [2023](../../by_year/2023.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_xx_446318](solutions/rank_xx_446318/solution.md)

This competition centered on Retrieval-Augmented Generation (RAG) pipelines for multiple-choice question answering, heavily relying on custom Wikipedia parsing and dense/sparse retrieval to inject context into language models. Winning approaches universally shifted away from direct classification toward GPU-accelerated retrieval, fine-tuned 7B–70B LLMs or transformer encoders, and sophisticated ensembling strategies that leveraged test-time augmentation and multi-context fusion to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_simjeg-platypus2-70b-with-wikipedia-rag](notebooks/votes_01_simjeg-platypus2-70b-with-wikipedia-rag/platypus2-70b-with-wikipedia-rag.ipynb)
- [votes_02_inversion-science-exam-simple-approach-w-model-hub](notebooks/votes_02_inversion-science-exam-simple-approach-w-model-hub/science-exam-simple-approach-w-model-hub.ipynb)
- [votes_03_wlifferth-starter-notebook-ranked-predictions-with-bert](notebooks/votes_03_wlifferth-starter-notebook-ranked-predictions-with-bert/starter-notebook-ranked-predictions-with-bert.ipynb)
- [votes_04_radek1-new-dataset-deberta-v3-large-training](notebooks/votes_04_radek1-new-dataset-deberta-v3-large-training/new-dataset-deberta-v3-large-training.ipynb)
- [votes_05_mbanaei-86-2-with-only-270k-articles](notebooks/votes_05_mbanaei-86-2-with-only-270k-articles/86-2-with-only-270k-articles.ipynb)
- [votes_06_cdeotte-how-to-train-open-book-model-part-1](notebooks/votes_06_cdeotte-how-to-train-open-book-model-part-1/how-to-train-open-book-model-part-1.ipynb)
- [votes_07_cdeotte-how-to-train-open-book-model-part-2](notebooks/votes_07_cdeotte-how-to-train-open-book-model-part-2/how-to-train-open-book-model-part-2.ipynb)
- [votes_08_jhoward-getting-started-with-llms](notebooks/votes_08_jhoward-getting-started-with-llms/getting-started-with-llms.ipynb)
- [votes_09_mgoksu-0-807-sharing-my-trained-with-context-model](notebooks/votes_09_mgoksu-0-807-sharing-my-trained-with-context-model/0-807-sharing-my-trained-with-context-model.ipynb)
- [votes_10_jasonzhang2022-llm-sciex-optimise-ensemble-weights-better-models](notebooks/votes_10_jasonzhang2022-llm-sciex-optimise-ensemble-weights-better-models/llm-sciex-optimise-ensemble-weights-better-models.ipynb)

The community's top-voted notebooks primarily focus on retrieval-augmented inference pipelines and fine-tuning smaller transformer models for multiple-choice science QA under strict hardware constraints. Contributors heavily leverage FAISS vector search, sentence embeddings, and synthetic data augmentation to overcome the competition's limited public training set. Key technical themes include memory-optimized layer sharding for 70B-parameter LLMs on T4 GPUs, custom multiple-choice data collation, and probability-based ensemble weight optimization.
