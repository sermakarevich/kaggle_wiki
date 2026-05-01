# Better optimisation of F2 threshold (+0.01 LB)

- **Author:** anokas
- **Date:** 2017-05-03T20:05:13.203Z
- **Topic ID:** 32475
- **URL:** https://www.kaggle.com/competitions/planet-understanding-the-amazon-from-space/discussion/32475
---

Hi guys,

I see that lots of kernels are trying to find the optimal threshold for F2 score using trial and error. I found that getting the best threshold using a brute-force search on a local validation set can actually net really good results on the LB, without much overfitting in local score. Basically, you can try every possible threshold on a local validation set, and take the best performing threshold, applying it to the test set.

I also found that the best threshold is vastly different for each class. This means we can also get a big improvement by setting a different threshold for each class. Usually, a brute force approach on finding the best set of 17 weights would be time-prohibitive, as it would take N^17 function calls to search the entire space (where N is the resolution of the search, I usually use 100). However, with F2 score, we are actually able to optimise each class independently of each other and the solution will be the same as trying every combination, reducing the search space to just N*17.

Here is some quick python code to do what I'm talking about:

    import numpy as np
    from sklearn.metrics import fbeta_score

    def optimise_f2_thresholds(y, p, verbose=True, resolution=100):
      def mf(x):
        p2 = np.zeros_like(p)
        for i in range(17):
          p2[:, i] = (p[:, i] > x[i]).astype(np.int)
        score = fbeta_score(y, p2, beta=2, average='samples')
        return score
    
      x = [0.2]*17
      for i in range(17):
        best_i2 = 0
        best_score = 0
        for i2 in range(resolution):
          i2 /= resolution
          x[i] = i2
          score = mf(x)
          if score > best_score:
            best_i2 = i2
            best_score = score
        x[i] = best_i2
        if verbose:
          print(i, best_i2, best_score)
          
      return x

The arguments `y` and `p` are both Nx17 numpy array arrays, where N is the number of rows in the validation set. I wouldn't recommend using this if you're not doing validation, as the threshold on the training set could be vastly different. It returns a list of size 17 `x`, which contains the best thresholds for each class.

On my Keras models this gave me anywhere from a 0.01-0.03 improvement. Enjoy!