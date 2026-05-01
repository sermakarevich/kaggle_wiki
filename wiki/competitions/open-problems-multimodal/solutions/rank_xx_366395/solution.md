# Private 0.773 lessons learned

- **Author:** AmbrosM
- **Date:** 2022-11-16T02:42:27.960Z
- **Topic ID:** 366395
- **URL:** https://www.kaggle.com/competitions/open-problems-multimodal/discussion/366395
---

*The most important result of every endeavor is what we learn from it...*

# Time series and extrapolation

The competition's data is a time series and the private test data is an extrapolation problem (because the unseen day is in the future): Most people know that decision trees can't extrapolate, but k-nearest-neighbors can't extrapolate either, and rbf kernel ridge regression is even worse (it predicts 0 if you extrapolate far enough).

Having a good cross-validation strategy is crucial: Use a GroupKFold on days for validation (with particular emphasis on the last day) but train the submission models with a ShuffleSplit.

Because the model changes every day from day 2 to day 10, a good strategy for the Multiome public leaderboard consists of training on only the data of the day we want to predict.
 
Unfortunately we looked too much at the public lb when selecting our final two submissions and got shaken down:

![0.773](https://i.imgur.com/f8WqyO3.png)

# The log1p transformation for gene expressions is wrong

The gene expressions in this competition were presented library-size normalized and log1p-transformed. The log1p-transformation is bad: If the raw counts are 0, 1, 2, 3, 4, 5, 6, 7, normalization transforms them into 0, 100, 200, 300, 400, 500, 600, 700, and log1p transforms them into 0, 4.6, 5.3, 5.7, 6.0, 6.2, 6.4, 6.6. The transformed 0 and 1 are far away from each other although a difference of 1 in the raw counts is pure randomness. Clipping the CITEseq inputs with `clip(3, None)` before the SVD improves the predictions.

![log1p diagram](https://i.imgur.com/iOpVRmj.png)

# The metric

Understanding the metric is important in every competition, but this competition had the peculiarity that the correlation metric can be optimized directly only by neural networks. For all other machine learning methods, the best we can do is optimizing for mean squared error. The points to know here are:
1. If we optimize MSE as a surrogate for the correlation metric, we need to standardize the targets: `Y = Y / Y.std(axis=1).reshape(-1, 1)` Neglecting this standardization corresponds to optimizing for random sample weights. The same standardization is necessary before ensembling.
2. It can be shown that if we apply this standardization correctly, the optimum model for mse loss is equivalent to the optimum model for correlation loss.
3. MSE loss is invariant under PCA and SVD transformations, which multiply all vectors with an orthogonal matrix (so that the distances are conserved). Only this invariance legitimates the transformation and dimensionality reduction of the targets.

# Noise and dimensionality reduction

Understanding the signal-to-noise ratio of the data and its dimensionality is important. More than 90 % of the ATACseq variance and more than 80 % of the gene expression variance seem to be noise (i.e. useless as model input and unpredictable as model output).

As all three datasets live in almost linear subspaces, the dimensionality of the data can be reduced with a PCA or SVD. As a side effect, the dimensionality reduction improves the signal-to-noise ratio by concentrating the signal in the first few components (and moving the noise to the other components).

The data seems to live in manifolds of the following dimensions:
- ATACseq: between 100 and 140 of 200000
- Gene expressions: between 70 and 130 of 20000
- Proteins: about 90 of 140

The dimensionality of the input for both problems (CITEseq and Multiome) has to be reduced for all models - models with 20000 or even 200000 features are not feasible. For the prediction targets, the situation is different:
- The CITEseq proteins were best predicted when the 140 dimensions were reduced to 90, but predicting all 140 proteins directly is possible and adds diversity to the ensemble.
- Because of space and time constraints, most machine learning algorithms cannot predict the 20000 gene expressions in Multiome at once and need a dimensionality reduction for the output. The notable exception here is the k-nearest-neighbors algorithm which predicts 20000 targets in reasonable time. The knn predictions are somewhat noisy and profit from a postprocessing which constrains them into a 75-dimensional manifold.

# Feature selection

In CITEseq, many of the 20000 features are pure noise. If we select a few hundred important features and give them to a machine learning algorithm, the result is better than if we only use an SVD of all 20000 features.

For Multiome, I had no success in determining the most important features, but if you drop the whole Y chromosome, the model's score remains the same. This suggests that the Y chromosome has no important function in blood cells.

# Using RAM efficiently

With 100 GBytes of data, probably every participant has learnt how to use the RAM efficiently:
- It is good to understand when numpy copies arrays and when it returns views.
- It is good to understand the memory complexity of algorithms. ExtraTrees consumes memory proportional to n_estimators and to the number of leaves per tree, kernel ridge regression with the rbf kernel computes a distance matrix which is quadratic in n_samples, etc.
- In the end I even coded a ridge regression for the Multiome ensemble which works without loading all the data into memory at the same time.
  
# Teamwork

I'm happy that I could be part of a good team with @mtinti, @callmeb and @khahuras: We had a fruitful exchange of ideas (communicating through Slack), all team members contributed their best models to a very diverse final ensemble, and the virtual presence of teammembers motivates everybody during phases of stagnating scores.