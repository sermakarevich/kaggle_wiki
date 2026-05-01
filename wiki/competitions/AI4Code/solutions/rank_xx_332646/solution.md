# Open Sourcing Lightning Fast 0.8137 Model: Train Your CodeBert in 4 Hours

- **Author:** Nikita Kuzmenkov
- **Date:** 2022-06-22T17:44:34.470Z
- **Topic ID:** 332646
- **URL:** https://www.kaggle.com/competitions/AI4Code/discussion/332646

**GitHub links found:**
- https://github.com/suicao/ai4code-baseline

---

# TL;DR

I've published a complete, end-to-end pipeline for this competition including 3 notebooks and 2 datasets. The final model gets **public score of 0.8137**. The whole **training part takes only 4 hours** on Kaggle TPU.

### Notebooks

1. **[AI4Code TF TPU CodeBert - Data Preparation][1]** (~5 hours)
2. **[AI4Code TF TPU CodeBert - Training][2]** (~4 hours)
3. **[AI4Code TF TPU CodeBert - Inference][3]** (~2 hours)

### Datasets

1. **[AI4Code CodeBert Tokens][4]** (pre-tokenised inputs and tfrecords)
2. **[AI4Code CodeBert Weights][5]** (weights of pre-trained CodeBert Base model scoring 0.8137)

This is basically a translation of **[Khoi Nguyen's][6]** works [[1][7], [2][8]] from PyTorch to TensorFlow with a handful of changes and updates for TPU support. Huge thanks to @suicaokhoailang for his original work!

# About Solution

- Input data: markdown + code context (512 tokens) + features
    - Markdown (up to 64 tokens)
    - Code context (all code cells or up to 20 code cells each up to 23 tokens)
    - Features: markdown cells to total cells ratio (appended to backbone outputs)
- Model and hyperparameters
    - CodeBert Base model
    - L1 loss (MAE)
    - AdamW optimizer
    - Learning rate schedule with warmup and linear decay
    - Total 5 epochs

# Motivation

There's a lot of great public notebooks here already, and yet it seems that none of those really make it possible to enrol the competition using only resources provided by Kaggle. There's even a **[discussion][9]** on whether it's possible to take part without your own GPU.

I tried to speed up some of PyTorch public notebooks using PyTorch XLA. It seems I'm not so good at it, so 9 hours per epoch was the best I could get from it. Instead, I decided to take @suicaokhoailang's work and translated PyTorch to TensorFlow instead leaving preprocessing part unchanged. At the end of the day I got a slightly worse score and enormous performance boost: only 4 hours for the entire training process.

[1]: https://www.kaggle.com/nickuzmenkov/ai4code-tf-tpu-codebert-data-preparation
[2]: https://www.kaggle.com/code/nickuzmenkov/ai4code-tf-tpu-codebert-training
[3]: https://www.kaggle.com/nickuzmenkov/ai4code-tf-tpu-codebert-inference
[4]: https://www.kaggle.com/datasets/nickuzmenkov/ai4code-codebert-tokens
[5]: https://www.kaggle.com/datasets/nickuzmenkov/ai4code-codebert-weights
[6]: https://www.kaggle.com/suicaokhoailang
[7]: https://github.com/suicao/ai4code-baseline/tree/main/code
[8]: https://www.kaggle.com/code/suicaokhoailang/stronger-baseline-with-code-cells
[9]: https://www.kaggle.com/competitions/AI4Code/discussion/329848