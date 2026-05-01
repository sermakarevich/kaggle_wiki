# [3rd Place] Single model scored 0.0975 w/o PID controller

- **Author:** Wonho Song
- **Date:** 2021-11-04T08:32:58.983Z
- **Topic ID:** 285330
- **URL:** https://www.kaggle.com/competitions/ventilator-pressure-prediction/discussion/285330
---

# Head

Before writing our solution, we really thank to Google Brain and Kaggle for hosting this competition and congrats to all.
Also, I really enjoyed doing this competition with my UPSTAGE team (limerobot and dlrgy22). And thanks to many kaggler who shared the notebook and left discussion, we were able to get a good score. Before explaining what we do, I will write a summary first. If something is not clear, please refer the main text or leave any comments.

Let`s start our story.

# Summary

* Validation strategy
> * Stratified k-fold using type_rc as y

* Model: We used combination of Conv1d and LSTM
> * Architecture: Conv1d + Stacked LSTM
* Optimizer: AdamW
* Scheduler: Cosine

* Features: We used 8 features
> * Original: u_in, u_out, R(one-hot), C(one-hot)
* Engineered: u_in_min, u_in_diff, inhaled_air, time_diff

* Data augmentation: We used three type of augmentations
> 1. Masking: Randomly mask the R or C
2. Shuffling: Randomly shuffle our sequences
3. Mixup: Select two sequences and mix up them

* Loss: We used multi-task MAE loss
> 1. MAE of pressure
2. Difference of pressure

* Ensemble: We used iterative pseudo labeling and seed ensemble
> 1. Seed ensemble using median
2. 1st Pseudo labeling
3. 2nd Pseudo labeling

# Main
 I will describe our solution in the following six structures: Validation strategy, Model, Features, Data augmentation, Loss, and Ensemble.

### Validation strategy
What is the most important thing in a competition? IMHO, It`s to avoid shake-up when the competition is finalized and thus a well-designed validation set is needed to avoid shake-up. Although the validation set was not important to this competition, this is why I first focus on validation strategy when competitions start.

We knew that the types of R and C were very important in this competition through [this discussion](https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/276599) (thanks to @cdeotte), and we made a validation set with the same ratio of R and C for every fold.

Detailed pseudo-code is below.
``` python
cols = ['breath_id', 'R', 'C']

meta_df = train_df.groupby('breath_id')[cols].head(1)
meta_df['RC'] = meta_df['R'] + '_' + meta_df['C']
meta_df['fold'] = -1

kf = StratifiedKFold(12, random_state=seed, shuffle=True)

for fold, (_, val_idx) in enumerate(kf.split(meta_df, meta_df['RC'])):
    meta_df.loc[val_idx, 'fold'] = int(fold)  
```
In this way, we were able to create a validation set that was highly correlated with test data, but I thought that it would be possible to create a good validation set even if we just used normal KFold.

### Model
After setting the validation set, we focused on boosting the performance of the model using only the original features.

Since Limerobot, the magician of transformers, was on our team, some kagglers expected that our team would use transformers, but we just used simple LSTM models (thanks to @tenffe from [this notebook](https://www.kaggle.com/tenffe/finetune-of-tensorflow-bidirectional-lstm)). 

Detailed model architecture is below.
![model architecture](https://raw.githubusercontent.com/SONG-WONHO/figure/master/model_arch2.png)

Our trial-and-error with models related to the pytorch and tensorflow libraries. Initially, most high-score public notebooks were implemented in tensorflow, and we tried to port it to pytorch version. However, there was a low pyotrch score because of a difference between tensorflow and pytorch in the model initialization method (thanks to @junkoda for sharing [this notebook](https://www.kaggle.com/junkoda/pytorch-lstm-with-tensorflow-like-initialization)). Model initialization methods like tensorflow allowed us to develop models in pytorch. 

Detailed code is below (from JUN KODA`s notebook).
```
for name, p in self.named_parameters():
    if 'lstm' in name:
        if 'weight_ih' in name:
            nn.init.xavier_normal_(p.data)
        elif 'weight_hh' in name:
            nn.init.orthogonal_(p.data)
        elif 'bias_ih' in name:
            p.data.fill_(0)
            # Set forget-gate bias to 1
            n = p.size(0)
            p.data[(n // 4):(n // 2)].fill_(1)
        elif 'bias_hh' in name:
            p.data.fill_(0)

    if 'conv' in name:
        if 'weight' in name:
            nn.init.xavier_normal_(p.data)
        elif 'bias' in name:
            p.data.fill_(0)

    elif 'reg' in name:
        if 'weight' in name:
            nn.init.xavier_normal_(p.data)
        elif 'bias' in name:
            p.data.fill_(0)
```

### Features
After designing the model, we focused on feature engineering. Features can be divided into original features and engineered features. For the original features, all features except R and C were used as they are, and one-hot encoded R and C were used to show the type information of R and C to the model.

For engineered features, we did a lot of EDA and tried to put features the model could not see. In this context, we have created the following features: u_in_min, u_in_diff, inhaled_air, and time_diff.

Details are below.
```python
df['step'] = list(range(80))*df['breath_id'].nunique()

df['u_in_min'] = df['breath_id'].map(df.groupby('breath_id')['u_in'].min())

df['u_in_diff'] = df['u_in'].diff()
df.loc[df['step']<1, 'u_in_diff'] = 0

df['time_diff'] = df['time_step'].diff()
df.loc[df['step']<1, 'time_diff'] = 0

df['inhaled_air'] = df['time_diff']*df['u_in']
```

### Data augmentation
After feature engineering, we focused on data augmentation. As a result, data augmentation led us to score high. We used three type of data augmentation as following: Masking, Shuffling, and Mixup.

#### Masking augmentation
In the case of masking, it is a little bit similar to Cutout, but masking is randomly performed on the R and C only. In other words, numeric information such as u_in is left as it is, and only information about the type R and C is intentionally masked. In the case of u_in, it was seen that the correlation with pressure was directly high from EDA, and by intentionally erasing the type information, the model was trained to understand the general semantic of u_in.

![Masking](https://raw.githubusercontent.com/SONG-WONHO/figure/master/masking.png)

Pseudo code is below.
```python
one_sample = get_sample(idx)

# Type masking
if random.random() < .2:
    if random.random() < .5:
        # maskring R
        one_sample['R'][:] = 0
    else:
        # masking C
        one_sample['R'][:] = 0
```

#### Shuffling augmentation
Shuffling randomly shuffles units within a specific window in a sequence. For example, suppose we have a sequence like `[0,1,2,3,4,5,6,7]` and window size is 3. First randomly shuffle between `[0,1,2]`; next shuffle `[3,4,5]` and so on.

![Shuffling](https://raw.githubusercontent.com/SONG-WONHO/figure/master/shuffling.png)

Details are below.
```python
one_sample = get_sample(idx)

# Shuffling sequence
if random.random() < .2:
    ws = np.random.choice([2, 4, 5])
    num = max_seq_len // ws

    idx = np.arange(0, max_seq_len)
    for i in range(num):
        np.random.shuffle(idx[i * ws:(i + 1) * ws])
        one_sample = one_sample[idx]
```

#### Mixup augmentation
Finally, let\`s talk about the Mixup method, which gave us a huge boost in cv and lb scores. Mixup is similar to the process of creating of synthesis sequence, in which two sequences are randomly selected and mixed. For example, given two sequences like `[1,2,3,4,5]` and `[5,4,3,2,1]`, mix them in half to produce the sequence `[3,3,3,3,3]`. 

At this time, the point we were discussed about was how to mix-up R and C type information because of the importance of type information. In fact, before this augmentation, we were treating R and C as categorical features and embedding them via nn.Embedding. But we were able to mix these R and C features by changing the embeddings as one-hot. If there is a sequence with C 20 and the other sequence C 50, one-hot C would look like this: `[0, 1, 0]` and `[0, 0, 1]`. Then mix these two embeddings like this: `[0, 1, 0]` * 0.5 + `[0, 0, 1]` * 0.5. Then we can finally get an embedding like this: `[0, 0.5, 0.5]`.

This augmentation improved the single model score on the public leaderboard from 0.117 to 0.1004.

![Mixup](https://raw.githubusercontent.com/SONG-WONHO/figure/master/mixup.png)

The code is below.
```python
one_sample = get_sample(idx)

# Mixup two sequences
if random.random() < 0.4:
    # Get new index
    idx = np.random.randint(len(indices_by_breath_id))
    sampled_sample = get_sample(idx)
    mix_cols = ['R', 'C', 'numeric_features', 'target']
    k = 0.5
    for col in mix_cols:
        one_sample[col] = (one_sample[col]*k + (1-k)*sampled_sample[col])
```

### Loss
In fact, loss design and augmentation were done at the same time, but for convenience, the augmentation was explained first.

When we analyzed the relationship between u_in and pressure, it was confirmed that the value of u_in of a specific step affects the pressure of a next step. In other words, the flow of air when step is 0 affects pressure of step 1 or pressure of step 2. Therefore, when air enters at a certain point in time, it is delayed and reflected in the later pressure. Thus, we let our model predict the difference of pressure as well.

Using this loss, we were able to improve the cv score from 0.14x to 0.127x, and as a result of median ensemble, we were able to rise to 0.11x in the public leaderboard. IMHO, the huge gap in public leaderboard may be due to this loss.

![Loss](https://raw.githubusercontent.com/SONG-WONHO/figure/master/loss.png)

Code.
```python
df['step'] = list(range(80))*df['breath_id'].nunique()

df['pressure_diff1'] = df['pressure'].diff(periods=1)
df['pressure_diff2'] = df['pressure'].diff(periods=2)
df['pressure_diff3'] = df['pressure'].diff(periods=3)
df['pressure_diff4'] = df['pressure'].diff(periods=4)
df.loc[df['step']<1, 'pressure_diff1'] = 0
df.loc[df['step']<2, 'pressure_diff2'] = 0
df.loc[df['step']<3, 'pressure_diff3'] = 0
df.loc[df['step']<4, 'pressure_diff4'] = 0    
```

### Ensemble
Through the above processes, we were able to record 0.1004 as a single model on the public leaderboard, and achieved a score of 0.0975 when applying median ensemble and round post-processing (thanks to @cdeotte). After that, we scored 0.963 by doing seed ensemble (seed42 and seed7).

Then we created another two model with different seeds using pseudo labels generated from 0.963 submission, and we could get to 0.948 to public leaderboard.

Finally, when we pseudo-labeled the submission with 0.948 files one more and training our model, then we were able to finally achieve 0.0942 for the public leaderboard and 0.0970 for the private leaderboard.

# Tail
; We made a mistake of missing the paper the hosting team wrote. So, our team missing the point of being able to match predicted pressure to real pressure through PID controllers, and even if we knew, We might not be able to find the pressure perfectly.

; I put all my time into this competition over the last few days to find the secret magic (although I haven`t found it).  During this, the words that i shouted countless times were "Why not?", and I changed my nickname to ynot from sogna with the determination of finding 😂.

; Our UPSTAGE team had a lot of discussion in this competition, and a lot of ideas were born in the process. A big thanks again to our teams @jungikhyo and @limerobot who led us to top scores. And also thanks for reading long solution.