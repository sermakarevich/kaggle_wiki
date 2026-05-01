# 2nd place solution (matching prediction by GAT & LGB)

- **Author:** lyakaap
- **Date:** 2021-05-11T01:45:22.597Z
- **Topic ID:** 238022
- **URL:** https://www.kaggle.com/competitions/shopee-product-matching/discussion/238022
---

Congrats to all winners and thank the host for such a nice competition!
And I thank my teammate @tkm2261 for his great contribution!

Our submission code is available at https://www.kaggle.com/lyakaap/2nd-place-solution

![pipeline](https://user-images.githubusercontent.com/27487010/118588589-a3461f00-b7d9-11eb-8373-edd0134441a5.png)

# Summary
This competition is an interesting competition with multi-modal data.
Overview of our pipeline is 
- 1st stage: Train metric learning models to obtain cosine similarities of image, text, and image+text data
- 2nd stage: Train “meta” models to classify whether a pair of items belong to the same label group or not.
  - Used LightGBM and GAT (Graph Attention Networks)

We found ensembling lyakaap and tkm models brings huge improvement. When we team-merged, our scores were 0.767 and 0.765 respectively. Surprisingly, the score after merged was 0.777. Actually, we are not sure why the score is so much improved.

We will write our solution details below. Please let us know if you find some possibilities :-).

# Features 

### Image similarity
- Cosine similarities of NFNet-F0, ViT embeddings
- Loss: CurricularFace (better than ArcFace and others)
- Optimizer: SAM (better than Adam, SGD, and others)
- Concatenate the similarities like `F.normalize(torch.cat([F.normalize(emb1), F.normalize(emb2)], axis=1))`

### Text similarity
- Cosine similarities of Indonesian-BERT, Multilingual-BERT, and Paraphrase-XLM embeddings
- TF-IDF as in many public kernels

### Multimodal (image + text) similarity
- Trained model with NFNet-F0 and Indonesian BERT (concatenated at final feature layers)

### Graph features
- Avg and std of top-K cosine similarities of each item
  - K=5, 10, 15, 30, etc
- Normalized avg  to be mean=0 and std=1
  - To handle the distribution difference between train and test
- Pagerank

### Misc.
- Text length
- # of word
- Levenshtein distance
- Image file size
- Width and height of image
- Query Expansion
  - Obtain an augmented embedding which weighted average neighbors.
  - Concatenate the original and augmented embeddings like `F.normalize(torch.cat([F.normalize(orig_emb), F.normalize(qe_emb)], axis=1))`
  - It pushed our score by 0.001

# Graph Attention Networks
- Construct a model that based on Graph Attention Networks (GAT)
  - Why we choose GAT is its simplicity and customizability
- Use only 4 features: image/bert/multi-modal/tf-idf similarities
- Apply graph attention to "other edges connected to the node connected to the target edge" as a neighborhood

![GAT](https://user-images.githubusercontent.com/27487010/123567967-47ba7880-d7fe-11eb-9624-19fd8fd5d037.png)

# Graph-Based Post-processing
- Recursively remove a edge (item match) with the highest betweenness centrality
- Intuition behind is
  - Label groups should form a clique
  - If there is an abundant edge, it should bridge two cliques
  - Such an edge should have a higher betweenness centrality
  - Recursively remove such an edge until there is no such an edge or connected components become smaller than some threshold
- It pushed our score by about 0.001

# Performance and Memory Tunings
- Isolated all cells with  “%%python” IPython magic.
  - Communicate each cell by files
  - Very helpful not to be irritated with memory matters, e.g., pytorch does not lease memory.
  - It enabled block-base debugging if we cache the files
- CuDF, cupy, cugraph, and ForestInference
  - CuDF and cupy are very efficient and we can utilize GPU memory, which is larger than main memory!
  - ForestInference is awesome. 40 min inference on CPU became 2 min!

# Model Training Tips
- Sample weighting based on label group size
  - It is important to predict smaller label groups for micro-F1 score.
  - Weighted sample with 1 / (label group size) ** 0.4

# Ensembling Methodology
- Calculate the best threshold for each model on local data
- Subtract each model’s prediction by its threshold
- Sum up the subtracted prediction overall model predictions
- If the summed-up score is >0, we regard that an item pair belongs to the same group
- Filter out pairs which do not have a mutual edge
  - If A-B remains but B-A not, we drop both

# Not Worked
- Many Graph-based futures
- Eigenvector centrality and jaccard
- End-to-end model (extract embeddings and predict match or non-match at the same time)
- Local feature matching
- https://www.kaggle.com/c/instacart-market-basket-analysis/discussion/37221 

# Score Timeline
- After team-merge: 0.777
  - TF-IDF and image embeddings
  - Simple LightGBM model on 2nd stage
- + Indonesian-BERT similarities: 0.780
- + multi-modal similarities: 0.783
- + multilingual-BERT and Paraphrase-XLM and misc: 0.788
- + pagerank feature: 0.789
- + Query Expansion: 0.790
- + GAT model for ensembling: 0.792
