# 15th Place Solution

- **Author:** rskmoi
- **Date:** 2019-06-05T11:10:02.370Z
- **Topic ID:** 94581
- **URL:** https://www.kaggle.com/competitions/landmark-retrieval-2019/discussion/94581

**GitHub links found:**
- https://github.com/ducha-aiki/manifold-diffusion
- https://github.com/chmod644/diffusion-landmark2019
- https://github.com/filipradenovic/cnnimageretrieval-pytorch
- https://github.com/SeuTao/Humpback-Whale-Identification-Challenge-2019_2nd_palce_solution
- https://github.com/facebookresearch/faiss

---

# 15th Place Solution
Congratulations to the winners! And I would like to express my gratitude to all the people involved in this competition.

This is our 15th place solution.
 I am busy working on the iMaterialist Competition, so I'll explain our solution only with a brief diagram.
"Reference" is a collection of links that we referred to when implementing.

# Training
We trained models using 1st stage train dataset.

Reference:
- https://github.com/filipradenovic/cnnimageretrieval-pytorch
- https://github.com/SeuTao/Humpback-Whale-Identification-Challenge-2019_2nd_palce_solution

![network_and_loss](https://gist.githubusercontent.com/chmod644/20feec5b9cc5bcc66491c698fec5e860/raw/891ad2e9c48daebe61a41d142b71082cf9269ff6/ffecd280-8798-11e9-9520-d94c7c62797d.png)

# Submit
Reference:
- https://www.kaggle.com/c/landmark-retrieval-challenge/discussion/57855
- https://pdfs.semanticscholar.org/79bf/2aedcd89c116225f8e4b72fa66f7df1f7d97.pdf
- https://github.com/facebookresearch/faiss
- https://github.com/ducha-aiki/manifold-diffusion

![inference](https://gist.githubusercontent.com/chmod644/20feec5b9cc5bcc66491c698fec5e860/raw/e05e65c53f6506f236253d59c1bba7d97c743cac/1f2f3400-8788-11e9-96d7-337836617bd9.png)