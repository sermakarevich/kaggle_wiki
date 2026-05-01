# Matching tricks from the winners of Shopee Competition

- **Author:** The Devastator
- **Date:** 2022-06-06T21:18:38.273Z
- **Topic ID:** 329472
- **URL:** https://www.kaggle.com/competitions/foursquare-location-matching/discussion/329472

**GitHub links found:**
- https://github.com/facebookresearch/faiss

---

# Matching tricks from the winners of [Shopee Competition](https://www.kaggle.com/competitions/shopee-product-matching)


Last year there had been a competition where the participants needed to match up images/text of the same product. 
On that competition, there were many ensemble / matching tricks deplyed by the winners, mostly done on embeddings extracted either from the images or from the text description.

This topic summarize all the matching tricks from the solution writeups.


#### [Shopee's 1st Place Solution](https://www.kaggle.com/competitions/shopee-product-matching/discussion/238136)


**Iterative Neighborhood Blending (INB)**

Apart from combining image and text matches, it was also crucial to properly utilize embeddings to produce matches. The author made a nontrivial pipeline for searching matches from embeddings.
Based on QE(Query Expansion) and DBA(DataBase-side feature Augmentation), they created a pipeline called INB(Iterative Neighborhood Blending). 
Most of the ideas are shared with QE and DBA, but some details are different. INB pipeline consists of these components.

**K Nearest Neighbor Search**
They use [faissed](https://github.com/facebookresearch/faiss) for knn search, and set k=51 (maximum 50 non-self matches + 1 self). They used inner product as similarity metric (the embedding is normalized so it is equivalent to cosine similarity)


**To decide about the threshold**

They converted cosine similarity to cosine distance (= 1-cosine similarity) for some convenience in implementation, and obtained (matches, distances) pair that satisfies distance < threshold. For each item x, we call this (matches, distances) pair as "neighborhood of x".


**Neighborhood Blending**

The intuition for neighborhood blending is straightforward. After knn and thresholding, they obtain the (matches, similarities) pair for each item, we have a graph, where each node is an item, and the edge weight is the similarity between two nodes. Only the neighborhoods are connected. That is, nodes that didn't pass the threshold condition and min2 condition from the query node, are disconnected.

We want to use the neighborhood items' information to refine the query item's embedding and make the cluster clearer. In order to do that, they simply weighted-sum the neighborhood embeddings with similarity as weights and add it to the query embedding. So they blend neighborhood embeddings. They call it NB(Neighborhood Blending).

![](https://i.ibb.co/F4BCKjX/3.jpg)


The image illustrates how one step of neighborhood blending is performed on a toy example. Let's look at node A. Its embedding is [-0.588, 0.784, 0.196] and its similarity to node B, C, D is 0.94, 0.93, 0.52 respectively. Red line means two nodes are neighbors, so they are connected. Dashed line means two nodes didn't pass the threshold, so are disconnected. 

They can apply NB iteratively. After blending neighborhood for stage1 embeddings, we do knn search & 'thresholding with min2' to get stage2 (matches, similarities). 
They apply NB again, to further refine the embeddings. We can iterate until the evaluation metric stops improving. This is where Iterative comes from.


Code:


```

def blend_neighborhood(emb, match_index_lst, similarities_lst):
    new_emb = emb.copy()
    for i in range(emb.shape[0]):
        cur_emb = emb[match_index_lst[i]]
        weights = np.expand_dims(similarities_lst[i], 1)
        new_emb[i] = (cur_emb * weights).sum(axis=0)
    new_emb = normalize(new_emb, axis=1)
    return new_emb

def iterative_neighborhood_blending(emb, threshes):
    for thresh in threshes:
        match_index_lst, similarities_lst = neighborhood_search(emb, thresh)
        emb = blend_neighborhood(emb, match_index_lst, similarities_lst)
    return match_index_lst
```
    
    
    
#### [2nd place solution (matching prediction by GAT & LGB)](https://www.kaggle.com/competitions/shopee-product-matching/discussion/238022)


The second place of this competition used some extra features for their 2nd level models such as:

- Image similarity
- Cosine similarities of NFNet-F0, ViT embeddings
- Loss: CurricularFace (better than ArcFace and others)
- Optimizer: SAM (better than Adam, SGD, and others)
- Concatenate the similarities like F.normalize(torch.cat([F.normalize(emb1), F.normalize(emb2)], axis=1))
- Text similarity
- Cosine similarities of Indonesian-BERT, Multilingual-BERT, and Paraphrase-XLM embeddings
- TF-IDF as in many public kernels
- Multimodal (image + text) similarity
- Trained model with NFNet-F0 and Indonesian BERT (concatenated at final feature layers)
- Graph features
- Avg and std of top-K cosine similarities of each item
- K=5, 10, 15, 30, etc
- Pagerank
- Text length
- # of word
- Levenshtein distance
- Image file size
- Width and height of image
- Query Expansion
- Obtain an augmented embedding which weighted average neighbors.
- Concatenate the original and augmented embeddings like F.normalize(torch.cat([F.normalize(orig_emb), F.normalize(qe_emb)], axis=1))


**Graph Attention Networks**

They then constructed a model that based on Graph Attention Networks (GAT)

They chose GAT due to it's simplicity and customizability

At the end, they used only 4 features: image/bert/multi-modal/tf-idf similarities
Apply graph attention to "other edges connected to the node connected to the target edge" as a neighborhood

![](https://user-images.githubusercontent.com/27487010/123567967-47ba7880-d7fe-11eb-9624-19fd8fd5d037.png)


**Graph-Based Post-processing**

They went further on and recursively removed edges that had the highest betweenness centrality

- The Intuition behind this is that Label groups should form a clique If there is an abundant edge, it should bridge two clique such an edge should have a higher betweenness centrality.
- Recursively removing such an edge until there is no such an edge or connected components become smaller than some threshold pushed their score by a large margin.


#### [18th place solution](https://www.kaggle.com/competitions/shopee-product-matching/discussion/237972)

**Combining model outputs**

They predicted with all their 1st stage models and then they replaced the predictions of each row with an average of predictions of its nearest neighbors. 
They set threshold for “nearest” so that 4 neighbors are used on average (this was found experimentally).

**Forcing groups into the desired distribution**

This was the largest single trick that greatly improved their score. 
They first make an educated guess that the distribution of group targets in the test data is similar to the one in train. Then they try to make their predictions have the same shape.
They first decide that groups with 2 elements are going to be those where the third largest element is the lowest. They follow the same logic for all sizes up to 50 and submit the best.


**Cross-mean embedding**

They then applied some simple huristics to boost the score a bit further: 
- If there are products(e.g. A,B and C) which have identical image, they are same product. (precision > 99.9%)
- They replace each *title* embedding to mean of title embedding: (A+B+C)/3
- Same procedure for image embedding, mean by same title. [the competition was about images and texts matching of the same product. 

**DBA/QE**
For image X, I got 3 nearest neighbor(e.g. X,Y,Z) by image embedding, then replace X's image embedding with weighted(logspace) sum of (X,Y,Z). same goes for title.

**Graph merge**
Now we have two embeddings: image and title. They Merge them as graph.

For each image or title embedding, they got 50 nearest neighbors and euclidean distance.
One node represents one embedding. Edge weight is their euclidean distance.
Then We can merge image and title graph. If there is duplicated edge, pick small(near) one.

They then employed some kind of [Dijkstra's algorithm](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm) to form clusters.
And chose final threshold from LB score.


![](https://i.imgur.com/4OLmNIc.png)

![](https://i.imgur.com/Fp2gsrD.png)



#### [5th Place Solution](https://www.kaggle.com/competitions/shopee-product-matching/discussion/238078)


**Matching**


**2nd Stage Model**
They have extracted some features for matched unique pairs and then fed them to XGB 2nd stage model which runs on GPU. The features where "img_dist", "text_dist", "dist", "dist_rank", "cos_sim", "cos_sim2". Basically, vector distances, their ranking within each posting id, 2 different tfidf cosine similarity with different parameters.
Since test set size was larger than their one fold size, some features were going to have different distribution on the test set due to higher possibility of False Positive matches. 
Therefore they used another XGB model that was trained on percentage rank features and ensembled with the previous.

**FP Features**
Since test set and train set have no maching between them, one can use training set for determining how easy it is for a posting to have FPs. They used closest match distances from training set as features. This method improved our CV score significantly but improved LB relatively less for them. They claim this is again due to the size difference between the train and test.

**Agglomerative Clustering**

Once they have match probability predictions from XGB models, they could then use a threshold and match the postings. But they did something a bit more complex. They sorted all pairs by their match probabilities and started matching from the most likely match. Each match above 0.8 probability, merges their clusters. Each posting with no cluster can be matched to a cluster if the probability is above 0.7. Each posting with no cluster can be matched with each other if the probability is above 0.3. This method allows to have confident clusters and not-so-confident many pairs.



#### [26th Place Solution - Effective Cluster Separation and Neighbour Search](https://www.kaggle.com/competitions/shopee-product-matching/discussion/238126)


**Balancing recall by the neighbours**


They realized that we they not doing good on lb because simple concatenation of text and image predictions increases the number of predicted values and hence decreased the recall. Thus they came up with this idea to balance the prediction and recall.

They take the embeddings from each image model and pass it through the pre-processing layer, in the pre-processing layer they take out top 3 neighbours for each row using knns and multiply it with decreasing weights on log space so as to shift these top 3 embeddings into another cluster on the embedding space, while the other embeddings remain the same, (they tried many numbers instead of 3 but taking 3 best neighbours seem to work the best).

They do the same with text embeddings and at the end they have 4 modified embeddings from four models.


**Neighbourhood Search**

They had five different models and five different embeddings, they tried a lot of different ensemble strategies that didn't help, they came up with this idea:

They take each model and find 100 neighbours for each posting id and for each model, they make separate dataframes for each. For eg:- they take the nfnet model get 100 neighbours for each posting_id and form a dataframe, so now their dataframe has posting_id , indexes of neighbours and their distances.

Now they take all the 5 dataframes, they are not the same as different models have different neigbours for different posting_ids, thus they do outer join, so instead of concatenating the embeddings we concat the distances. Now they have our final dataframe, in this they search for the final predictions using some threshold.


#### [62th Place Solution (Stacking Logistic Regression)](https://www.kaggle.com/competitions/shopee-product-matching/discussion/238149)


**Ensembling**

Concat all image models' outputs to get final image embedding and calculate cosine similarity (X) of all pairs (total N x N pairs). And do the same thing to get text cosine similarity (Y).
X:  image cosine similarity
Y:  text cosine similarity

**Downsampling**

For each product, they used all products with the same label_group and sampled an equal amount of negative data from top products sorted by X+Y.
They they use polynomial transformation (1,X,X^2,Y,Y^2,XY)
And then use Logistic regression to get final decision boundary.



#### [4th Place Solution](https://www.kaggle.com/competitions/shopee-product-matching/discussion/238295)

**Ensemble**
On their ensemble, they concatenated and normalized image embeddings, text embeddings (bert based) and tfdif embeddings. On each of those vectors, they calculated pair wise cosine similarity and received three matrices (cossim image, cossim bert, cossim tfidf). They combined those three matrices by first squareing them and then taking a weighted average.

**Post Processing**
While the averaged cossin matrix already gave them a very competitive score when using a proper threshold, they still applied several post processing steps to squeeze out a few more points. 

The biggest contributors were:

- Thresholding
- Rank2 matching (if A has B on rank2 and B has A on rank2, add them to each other)
- Rank2 and rank3 difference is large -> add rank2 id
- If there is a group of X members, and we have another row with the X preds on rank 1-X, make one large group.
- At least one other match (except the cosine similarity of rank2 is extremly low)
- Query Expansion
- Rematching unmatched rows


#### [3rd Place Solution (Triplet loss, Boosting, Clustering)](https://www.kaggle.com/competitions/shopee-product-matching/discussion/238515)

**Postprocessing (clustering)**

They perform clustering, not over embeddings but over pairwise distances. Distance (better say - similarity) for them was GBM probability of duplicate estimation. If there was no forecast for product pair, assume probability of duplicate eq 0. They took the idea of agglomerative clustering and slightly modify it for current task. They start from each single point as a cluster and merge them until average cluster size become equal threshold. If after clustering point stay single - merge it to nearest cluster. This algorithm boost them up the leaderboard after a lot of parameter search


