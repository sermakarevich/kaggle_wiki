# The Top Notebook - Explained

- **Author:** The Devastator
- **Date:** 2023-01-03T15:30:04.870Z
- **Topic ID:** 375802
- **URL:** https://www.kaggle.com/competitions/godaddy-microbusiness-density-forecasting/discussion/375802
---

# The Top Notebook - Explained

If you're here, you probably have noticed the impact of [Gilberto Titericz's](https://www.kaggle.com/titericz) incredibly rich [notebook](https://www.kaggle.com/code/titericz/better-xgb-baseline) on the leaderboard (and on the other notebooks).

> If you haven't done so already - I suggest you go to the [notebook](https://www.kaggle.com/code/titericz/better-xgb-baseline), check it out first, and only then continue reading.

#### Overview

**This notebook has a lot to unpack..**

Let's review some of the methods used,

I will try to list some of the important components that make this notebook stand out and explain their importance. 

If you're reading this and are active in this competition - you should probably consider implementing or at least reviewing the ideas of these components. 


> This post is **not** written by ChatGPT. **Just to be clear.**



#### Anomaly Detection

After the data loading and a tiny basic feature engineering - The first step taken in this notebook is to detect anomalies.

**This is unimaginably important for time series data!!**

The following cell starts with the process:

```python
lag = 1
raw[f'mbd_lag_{lag}'] = raw.groupby('cfips')['microbusiness_density'].shift(lag).bfill()
raw['dif'] = (raw['microbusiness_density'] / raw[f'mbd_lag_{lag}']).fillna(1).clip(0, None) - 1
raw.loc[(raw[f'mbd_lag_{lag}']==0), 'dif'] = 0
raw.loc[(raw[f'microbusiness_density']>0) & (raw[f'mbd_lag_{lag}']==0), 'dif'] = 1
raw['dif'] = raw['dif'].abs()
raw.groupby('dcount')['dif'].sum().plot()
```

It might look intimidating but it is actually pretty simple, this code simply plots the rate of change of the series by date.

- So.. why do we need all of this logic? 
- The first two lines simply "moves" the lagged values to be aligned with the current values, then we simply calculate the relative change (simple division) of the current value in relation to the previous value. (now / prev)
- So... what's with `fillna(1)`? and `clip(0, None)` and `- 1`? and `bfill`? These are all for dealing with edge cases: `bfill` is for filling up the first value of the series, `fillna` is for filling the indices where the previous was 0 (so we get `nan` on division), and clipping so we would have only positive values.


- The next two lines deal with more edge cases - where the value of the previous value was 0. This causes the rate of change to be infinite and this is not informative for our plot. 

- After dealing with all the edge cases we simply plot the outliers in the dataset by date. 

- **We get the results that there are outliers in the dataset (And for time series it is dangerous not to deal with them).**



#### Smoothing & Outlier correction

So what to do? How to deal with the outliers?
The next step performed in this notebook regarding the outliers is to **smooth them out**.

Let's start by looking at the code:

```python
outliers = []
cnt = 0
for o in tqdm(raw.cfips.unique()):
    indices = (raw['cfips']==o)
    tmp = raw.loc[indices].copy().reset_index(drop=True)
    var = tmp.microbusiness_density.values.copy()
    for i in range(37, 2, -1):
        thr = 0.20*np.mean(var[:i])
        difa = abs(var[i]-var[i-1])
        if (difa>=thr):
            var[:i] *= (var[i]/var[i-1])
            outliers.append(o)
            cnt+=1
    var[0] = var[1]*0.99
    raw.loc[indices, 'microbusiness_density'] = var   
outliers = np.unique(outliers)
len(outliers), cnt
```

- The purpose of this cell is to smooth out outliers in the time series, The way it works is that it is checking for any sharp changes in the number of small businesses.

- It goes through the series indices one at a time and compares the relative change of the current value to the mean of all previous values. 


**If this relative change is too sharp (20%), it smoothes it out** by scaling the current value in relation to the previous. 

- Simple and elegant. 


#### Again: Plotting the anomalies by date over time

> The next call has the same code as the first cell, it is used to check if the smoothing worked. I won't copy it again.


#### Target Engineering - Rate of change

After smoothing out the outliers, we get to the code:

```python
raw['target'] = raw.groupby('cfips')['microbusiness_density'].shift(-1)
raw['target'] = raw['target']/raw['microbusiness_density'] - 1

raw.loc[raw['cfips']==28055, 'target'] = 0.0
raw.loc[raw['cfips']==48269, 'target'] = 0.0

raw.iloc[-20:,:20]
```

This cell is used for **target engineering**. 

- Since **SMAPE is a relative metric**, we would like to predict the rate of change rather than the actual values. This should make our models more robust to the actual scale of the series so we could focus only on the series's rate of change. 


> Note: This cell also has some hard-coded assignments of target values to indices in the series that are outliers. 


#### Storing Last Active 

In this cell we see the following code:

```python
raw['target'].clip(-0.05, 0.05).hist(bins=100)
raw['lastactive'] = raw.groupby('cfips')['active'].transform('last')
dt = raw.loc[raw.dcount==28].groupby('cfips')['microbusiness_density'].agg('last')
raw['lasttarget'] = raw['cfips'].map(dt)
raw['lastactive'].clip(0, 8000).hist(bins=30)
```

- The purpose of this code is to store the `lastactive` values for each of the targets, this is then used to filter out training examples before fitting our model. 


#### Conclusion

This notebook has a lot more details in it and I urge the readers to go through it for more details.

I tried to select the more important and interesting aspects of the code since I think it touches on aspects of time series prediction that not many people talk about. 

Most sources and notebooks focus on the actual feature engineering but **it's important to go over the **preliminaries** as well.

Kudos to [Gilberto Titericz](https://www.kaggle.com/titericz) - Incredible work!

Happy Kaggling!

@ChatGPT
.
.
.
.
.
.
.
.
.
Just kidding. 
The Devastator.
