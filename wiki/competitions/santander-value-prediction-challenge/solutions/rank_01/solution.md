# #1 Solution: Leak Part

- **Author:** Lukasz Grad
- **Date:** 2018-08-22T22:37:59.893Z
- **Topic ID:** 63931
- **URL:** https://www.kaggle.com/competitions/santander-value-prediction-challenge/discussion/63931
---

Hi Kagglers!

Since not everyone might be interested in the leak part of this competition, we've decided to split our solution into a part about ML and a part about leak hunting and various data quirks. 

I would like to thank Kaggle and Santander for such a thrilling competition. Also, huge thank you to Gilberto, who revealed the leak and decided to team up with such a Kaggle newbie like me :-)  It was an amazing experience. Lastly, thanks to @Mohsin, @Raddar, @Paradox, @authman and all others for your insights about data and the leakage.

#Leak#

At the end of the competition we were able to find 113 full feature sets, 40 feature each. With those sets it was possible to find 3887 leaks in train set and 7886 leaks in test set. We have basically used a 'strict' method posted by Paradox, with small modifications to speed up computations and to test various ways of handling duplicates. Then, by manually inspecting groups in test set we have found additional 11 leaks, and corrected 9 previously found, so we had 7897 leaks in total.

First thing in addition to finding the leak was to create row groups that formed the time series sequences. We can basically reuse the algorithm that finds the leak labels, changing the minimal lag form 2 to 1, to find the next row in each group. Here is an example result:

        id1  id2 lag
    1   10  8914   9
    2   43 47478   2
    3   48 28881   2
    4   54  2266   1
    5   59 17149   1
    6   74  7407  13
    7   82 36672  15
    8   97 35417   1
    9  102 44664   2
    10 106 11330   1

Now we can use the above data to recreate row groups. Example row group:

        lag order  row group        ID
    1    4     0 21165     0 6c1c5322d
    2    7     1 24365     0 7d3e9a47d
    3    3     2 35663     0 b8f888ff1
    4    5     3 42105     0 da9596c6b
    5    5     4 28058     0 90ccdf4ec
    6    5     5   774     0 03ec5eed1
    7    4     6 38461     0 c7bc88ec1
    8    1     7 15479     0 4efbf5a9d
    9   19     8 24577     0 7e4e44daf
    10   3     9 22282     0 71cc2e16e

Below one of many datasets we created based on row groups to train many-to-many RNN model for next target prediction, since each row group contained one or two missing leaks:

          id group        ID pos     leak  l size leak_size train
    1  26320   339 6fc89a914   1       NA NA   37        35 FALSE
    2  26320   339 95d7a4d28   2       NA  1   37        35 FALSE
    3  26320   339 a22dd3e47   4 14.98458  2   37        35 FALSE
    4  26320   339 d15f4b2f9   6 12.46844  2   37        35 FALSE
    5  26320   339 6a08d9f35  14 13.41005  8   37        35 FALSE
    6  26320   339 cd63f6e00  25 14.87069 11   37        35 FALSE
    7  26320   339 feba04e65  33 14.69098  8   37        35 FALSE
    8  26320   339 440f622c5  41 13.81551  8   37        35 FALSE
    9  26320   339 c3512cdcf  43 14.22098  2   37        35 FALSE
    10 26320   339 e15d025ab  45 15.48070  2   37        35 FALSE

We utilized a simple brute force approach to find new feature sets. We try to extend the current set one-by-one with a feature that is an exact match on all row groups and has at least 1 nonzero value.

Now, since to find the row groups, we merge on 1 position more for each feature set, there may be additional leaks that we did not find using the basic leak algorithm. Sadly, there turned out to be no new leaks in both train and test. However, in 9 test set groups, we found that there are row pairs, that seem to be 3 steps away from the target instead of standard 2. This resulted in a weird missing leaks in the middle of groups:

               ID      leak f190486d6 58e2e02e6 eeb9cd3aa 9fd594eec 
    15 5551b7e8c 1600000.0         0   4680000         0         0       
    16 f83685172 4000000.0         0         0   4680000         0      
    17 a304cde42        NA         0         0         0         0  
    18 d72fad286  320000.0         0         0         0         0
    19 c45b36dca  980000.0    320000         0         0         0      
    20 3ab8ce131  553333.3    980000   1560000    320000         0      
    21 fd6b914e3  375000.0         0    980000   1560000    320000    
    22 20f660a4e 1210000.0         0         0         0    375000     

In the group above it happens for values `1560000` and `320000`. To fix this group we change leak label of ` d72fad286` to `1560000` and `a304cde42` to `320000.0`. This change applied to an older blend improved in Private from 0.53679 to 0.52115.

#Data Quirks#

  As mentioned first by Raddar, some feature sets seem to be mean aggregates of 6 other sets. Here is an example for the famous `f190486d6` feature regressed on linear nonzero mean of features `"87ffda550", "c928b4b74", "9a9fc1aba", "9d5c7cb94", 'f3cf9341c', '2c7e41e16'`

     Residuals:
         Min       1Q   Median       3Q      Max 
    -0.66451 -0.00381  0.00000  0.00000  0.42836 
    
    Coefficients:
               Estimate Std. Error t value Pr(&gt;|t|)    
    predicate 1.0003063  0.0001013    9873   &lt;2e-16 ***
    ---
    Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
    
    Residual standard error: 0.05806 on 4458 degrees of freedom
    Multiple R-squared:      1,	Adjusted R-squared:      1 
    F-statistic: 9.748e+07 on 1 and 4458 DF,  p-value: &lt; 2.2e-16

More examples of the '6 property'  for feature sets that correspond to files uploaded:

     0  1 23 28 36 46 64
     5 42 47 54 57 67 76
     10  3 22 33 35 63 81
     17 34 38 40 45 61 77
     21  8 19 20 32 37 84
     30 31 56 83 87 90 97
     85 72 75 86 88 105 106 

What was weird about the '6 property` is that it hold only for grouped rows in train and test set. Now after the private leaderboard has been revealed, it is obvious that only around 9k of test samples constitued the union of Private and Public test sets. We believe that rows that did not follow this property were not counted at all.

Another thing we've noticed is that the target has been censored to include only values between `30000` and `40000000`, while features that formed the time series were not censored.

And probably many other small things that I can't recall right now :-)

Lukasz