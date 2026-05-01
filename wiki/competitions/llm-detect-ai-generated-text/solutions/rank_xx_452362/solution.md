# [score 0.854] Simple baseline using Mistral-7B, LoRA, and 4-bit quantization

- **Author:** Yuichi Tateno
- **Date:** 2023-11-01T23:21:42.867Z
- **Topic ID:** 452362
- **URL:** https://www.kaggle.com/competitions/llm-detect-ai-generated-text/discussion/452362
---

I created a simple baseline using Mistral-7B, a derivative of llama2-7b, for a simple text classifier that can be trained on kerner using 4-bit quantization, LoRA, etc. This baseline has a LB score of `0.854`.


However, the train code trained on kaggle karnel had a lower score of `0.683` for some reason, and the LB score trained locally with almost the same code was `0.854`.

Since the competition has just started, I think it is more important to have an example implementation of classification with an LLM like Mistral-7B than perfect reproducibility of scores, so I am releasing the train (using local machine trained) / infer  notebook.

- train
  - https://www.kaggle.com/code/hotchpotch/train-llm-detect-ai-comp-mistral-7b
- infer
  - https://www.kaggle.com/code/hotchpotch/infer-llm-detect-ai-comp-mistral-7b

The training time on kaggle lernel is about 4 hours for one P100. Inference time is about 3 hours. Please note the execution time.

I used [MOTH](https://www.kaggle.com/alejopaullier)'s DAIGT | External Dataset for the additional dataset I used. Also, the code for creating this baseline is based on MOTH's trainer implementation. Thank you very much and please upvote MOTH's code and dataset!


- https://www.kaggle.com/datasets/alejopaullier/daigt-external-dataset/data
- https://www.kaggle.com/code/alejopaullier/daigt-deberta-text-classification-train