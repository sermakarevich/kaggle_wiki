# Predict Closed Questions on Stack Overflow (2012)

**Modality:** text · **Task:** classification · **Metric:** logloss · **Domain:** nlp_text_classification · **Prize:** $20,000 · **Teams:** 161

The competition required classifying Stack Overflow questions to predict their closure status using textual and metadata inputs. Winning approaches progressed from traditional machine learning to advanced transformer fine-tuning, emphasizing the fusion of concatenated features like titles, bodies, and tags. The most critical technical insight was the necessity of rigorous text preprocessing and implementing explicit strategies to mitigate the severe class imbalance.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [nlp_text_classification](../../by_domain/nlp_text_classification.md) · [2012](../../by_year/2012.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_10](solutions/rank_10/solution.md)

The provided writeups highlight a competition focused on benchmark optimization and bagging strategies, with approaches ranging from unranked exploratory submissions to a top-10 ranked solution. As the input lacks detailed technical specifications, the aggregated technical components remain empty, reflecting the minimal data provided for synthesis.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_aravindanr22052001-stackoverflowrun](notebooks/votes_01_aravindanr22052001-stackoverflowrun/stackoverflowrun.ipynb)
- [votes_02_imabhilash-stackoverflowproject](notebooks/votes_02_imabhilash-stackoverflowproject/stackoverflowproject.ipynb)
- [votes_03_priyamsaha17-predict-closed-questions-on-stackoverflow](notebooks/votes_03_priyamsaha17-predict-closed-questions-on-stackoverflow/predict-closed-questions-on-stackoverflow.ipynb)
- [votes_04_aneeshtickoo-stackoverflowrun](notebooks/votes_04_aneeshtickoo-stackoverflowrun/stackoverflowrun.ipynb)
- [votes_05_funytan-stackoverflowrun-simple-bert-classifier](notebooks/votes_05_funytan-stackoverflowrun-simple-bert-classifier/stackoverflowrun-simple-bert-classifier.ipynb)
- [votes_06_nermeensoliman-predict-stackoverflow](notebooks/votes_06_nermeensoliman-predict-stackoverflow/predict-stackoverflow.ipynb)
- [votes_07_gulshanmishra-eda-feature-engineering-dl-modelling](notebooks/votes_07_gulshanmishra-eda-feature-engineering-dl-modelling/eda-feature-engineering-dl-modelling.ipynb)
- [votes_08_themadprogramer-stack-overflow-run](notebooks/votes_08_themadprogramer-stack-overflow-run/stack-overflow-run.ipynb)
- [votes_09_atharvawerulkar-stackoverflowanalysis](notebooks/votes_09_atharvawerulkar-stackoverflowanalysis/stackoverflowanalysis.ipynb)
- [votes_10_hemanthhari-stack-hemanth](notebooks/votes_10_hemanthhari-stack-hemanth/stack-hemanth.ipynb)

The community's top-voted notebooks primarily focus on establishing reproducible baselines for predicting Stack Overflow question closure status, spanning traditional machine learning, custom deep learning architectures, and transformer fine-tuning. Authors consistently emphasize rigorous text preprocessing, strategic feature engineering (such as concatenating titles, bodies, and tags), and mitigating severe class imbalance through downsampling or target simplification. The collective work demonstrates a clear methodological progression from simple TF-IDF and scikit-learn classifiers to parameter-efficient BERT pipelines and multi-input neural networks that fuse textual and metadata signals.
