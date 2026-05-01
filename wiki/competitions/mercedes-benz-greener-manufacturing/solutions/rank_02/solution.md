# 2nd Place Solution (And How to Score .55571 on Private LB)

- **Author:** David Bobillot
- **Date:** 2017-07-14T21:35:27.767Z
- **Topic ID:** 36390
- **URL:** https://www.kaggle.com/competitions/mercedes-benz-greener-manufacturing/discussion/36390
---

At this point I'm not sure if I'm allowed to share the actual solution. However, I would like to offer some insight into how I was able score .55498 on the private LB (and as high as .55571 with one minor tweak.)  I will note that these two score were fairly consistent with their respective public LB scores of .55796 and .55819.    

Given the size and noise of the data, I decided early on that I wanted to focus the majority of my efforts on feature reduction.  I found that the features I trained on had a greater effect on my CV than traditional parameter tuning.  With this much noise, I somewhat disagree with the idea that you can "regularize out" bad features.  Generally speaking, Models will use the features you feed into it if the training error is reduced and your complexity restraints are maintained (i.e. "garbage in garbage out").  So, feature selection / reduction needs to occur through cross validation.  
With that said, one thing I've learned from previous competitions is you cannot ignore the highest-scoring public kernels.  So, I made sure that one of my two selections incorporated Hakeem's Kernel: https://www.kaggle.com/hakeem/stacked-then-averaged-models-0-5697?scriptVersionId=1236940  

I worked in two parallel tracks with the goal of selecting one submission from each.  One track was a stacked ensemble including GradientBoostingRegressor, RandomForestRegressor, and SVR with a reduced set of features customized for each model. The other track was modifying Hakeem's kernel to maximize my CV.  In the end, my 2nd place solution was a hybrid of these two.  I was able to maximize my CV in Hakeem's kernel by replacing all of the features with the union of the features used in my stacked ensemble.  

The features I used in my 2nd place solution were selected after experimenting with a learning process I created, which I coined "feature learner," which I will describe at the end.  

With respect to cross validation, I used a simple 5-fold KFold with shuffle set to true and the same random seed.  I tried increasing the number of folds to 10 on multiple occasions and the results were always consistent - so I generally stuck with 5 folds.  I should note that in lieu of the noise, I relied on my CV but I tried to focus more on changes that brought material changes to my CV.  For example, I assumed CV scores within .001 of each other to be effectively equal.   

It's also important to note that instead of throwing out outliers, I clipped all y's at 155.  155 was selected from a visual inspection of y's distribution.  

Below is a sample code of my Feature Learner Process.  The idea is to randomly bag features and increase / decrease the likelihood that features are bagged ('weights') on the CV score for the models tested with those features. When the weight exceeds a threshold, the feature is added to the list 'top_feats.'  The top_feats are appended to each feature bag ('sample_feats').  The final list of features ('best_feats') is simply the iteration ('epoch') which produced the highest CV score ('best_score').   Another layer to this problem was selecting the features that go into this process.  I found that including principle components or other dimension reducing features did not improve the best_score.  I also found that categorical features were better represented with dummy matrices as oppossed to a since array of factors.  My solution included the following features: 

 - 'ID', and 'X0' as a single factorized array 
 - X0: 15 of the 47 unique categories 
 - X1: 6 of the 27 unique categories
 - X2: 13 of the  44 unique categories
 - X3: 2 of the 7 unique categories
 - X4: no categories
 - X5: 9 of the 29 unique categories
 - X6: 4 of the 12 unique categories
 - X8: 5 of the 25 unique categories
X10 - X385: 78 of the 357 binary features

Although I acknowledge it creates a risk of overfitting to a reduced set of features, I do believe it has potential given further exploration.  The best_feats will depend on the n_features and the model trained, including the modelling parameters selected.  I recommend running the process multiple times, with multiple models / parameters, and using the union of all of the best_feats.  This approach should reduce your risk of overfitting and eliminate counterproductive features.  In order for this process to be computationally feasible with larger data sets, one would likely need to use a combination of linear models and low-complexity tree ensembles. 

With respect to the small tweak for a 1st place score, I noticed that I would have scored .55571 (private LB) if I had not included 'XO' as a single factorized array.  Unfortunately I made the mistake of including this even though it was not one of the best_feats!  


from numpy.random import choice
n_elements = train.shape[0]
feats = train.columns.values[9:]
n_feats = len(feats)
weights = np.array(np.zeros(n_feats))
weights += 1/n_feats

best_feats = []
best_score = 0
epochs = 3000    # number of rounds / feature bags
n_features = 10 # try out different values 
wt_g = .2  #weight growth rate
w_threshold = .2  #weight to add feature
kf = KFold(n_elements, n_folds=3, shuffle=True)
y = train['y'].values
scores = []
top_feats = np.array([])

for i, ind in enumerate(list(range(epochs))):

    sample_feat_ids = choice(a=n_feats, size=n_features, 
                             replace=False, p=weights)
    sample_feats = np.append(top_feats, feats[sample_feat_ids])
    tst_P = np.array(np.zeros(n_elements))

    for trn, tst in kf: 
        X = train.loc[:,sample_feats]
        trn_X, tst_X = X.iloc[trn,:], X.iloc[tst,:]
        trn_Y, tst_Y = clipped_y[trn], clipped_y[tst]
        #mod = SVR(C=50, epsilon=3, gamma=.2)
        #mod = GBR(alpha=.01, n_estimators=50, max_depth=5, min_samples_leaf=15, subsample=.5, random_state=1776)
        mod = RFR(n_estimators=100, max_depth=12, max_features=20, min_samples_leaf=4, n_jobs=2, random_state=1776)
        mod.fit(trn_X, trn_Y)
        tst_P[tst] = mod.predict(tst_X)

    # I don't want to overfit to outliers so I am clipping all y's at 155
    tst_rsq = r2(y_pred=tst_P, y_true=clipped_y)

    if ind &gt; 29:
        scores.append(tst_rsq)
        ma_rsq = np.mean(scores[-30:])
        if ind % 25 == 0:
            print(ind, ma_rsq, tst_rsq)
        if tst_rsq &gt; ma_rsq:
            weights[sample_feat_ids] *= (1+wt_g)
            sum_w = np.sum(weights)
            weights /= sum_w
            if tst_rsq &gt; best_score:
                best_score = tst_rsq
                best_feats = sample_feats
        else:
            weights[sample_feat_ids] *= (1-wt_g)
            sum_w = np.sum(weights)
            weights /= sum_w
        mx_w = np.max(weights)

        # add feature to the top feats if weight is &gt; threshold
        if mx_w &gt; w_threshold:
            feat_imps = pd.Series(index = feats, data = weights)
            new_feats = feat_imps[feat_imps &gt; w_threshold].index.values
            top_weights = feat_imps[feat_imps &gt; w_threshold].values
            top_feats = np.append(top_feats, new_feats)
            feats = list(feats)
            weights = list(weights)
            for f,w in zip(new_feats,top_weights):
                print(f, w)
                feats.remove(f)
                weights.remove(w)
            n_feats = len(weights)
            feats = np.array(feats)
            weights = np.array(weights)
            sum_w = np.sum(weights)
            weights /= sum_w

        if ind % 25 == 0: 
            print(mx_w)
    else:
        scores.append(tst_rsq)
        print(ind, tst_rsq)