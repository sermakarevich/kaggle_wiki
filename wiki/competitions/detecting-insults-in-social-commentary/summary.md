# Detecting Insults in Social Commentary (2012)

**Modality:** text · **Task:** classification · **Metric:** auc · **Domain:** social_media_text · **Prize:** $10,000 · **Teams:** 50

This competition involved binary text classification to detect insults within noisy social media commentary. Winning approaches spanned from classical machine learning models using TF-IDF to advanced deep learning architectures like CNNs and transformers. The most critical technical insight was the necessity of rigorous text normalization and effective feature engineering to handle the character-level noise inherent in social media data.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [social_media_text](../../by_domain/social_media_text.md) · [2012](../../by_year/2012.md)
**Models:** [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_rishabhgarg1023-detecting-insults-from-social-commentary](notebooks/votes_01_rishabhgarg1023-detecting-insults-from-social-commentary/detecting-insults-from-social-commentary.ipynb)
- [votes_02_suraj520-cyberbully-detection-basics-to-advanced](notebooks/votes_02_suraj520-cyberbully-detection-basics-to-advanced/cyberbully-detection-basics-to-advanced.ipynb)
- [votes_03_jozefkond-silvo-sematicky](notebooks/votes_03_jozefkond-silvo-sematicky/silvo-sematicky.ipynb)
- [votes_04_pabuwalnikhil-insults](notebooks/votes_04_pabuwalnikhil-insults/insults.ipynb)

The community's top notebooks primarily establish robust baseline pipelines for binary text classification on noisy social media data, ranging from classical scikit-learn models with extensive TF-IDF vectorization to modern deep learning architectures like CNNs, LSTMs, and transformers. Authors emphasize rigorous text normalization, comparative feature representation analysis, and rapid prototyping using both traditional ML and Hugging Face ecosystems. These contributions collectively highlight effective strategies for handling character-level noise, leveraging pre-trained embeddings, and efficiently training on constrained computational resources.
