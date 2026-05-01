# 1st place solution before team disqualification

- **Author:** ln
- **Date:** 2024-01-11T10:00:12.750Z
- **Topic ID:** 467154
- **URL:** https://www.kaggle.com/competitions/linking-writing-processes-to-writing-quality/discussion/467154
---


# 1st Place Solution for the Linking Writing Processes to Writing Quality Competition

First of all, I would like to express my gratitude to Kaggle and The Learning Agency Lab for organizing this wonderful competition. Thanks to the Kaggle community for sharing beautiful code and great ideas.
I would like to thank my teammates @kurokurob, @ayaanjang, @takuji, @alansmithe for the great team work. Congrats @kurokurob with the GM title! He was our team leader and generated many valuable ideas.

## Summary

Our "Private LB 0.557, Public LB 0.575" submission used the following 8 models.
```python
MODELS = [  
    {'path': f'{my_data_path}silver-bullet.py','weight':0.116999},   
    {'path': f'{lwp_models}nn-silver-216-59084/','weight':0.211786},   
    {'path': f'{my_data_path}v3-base-inference.py','weight':0.100021},    
    {'path': 'ridge', 'ngram_range':[4], 'weight':[0.175801]},    
    {'path': f'{lwp_models}KAA_model2/KAA_model2_infer.py','weight':0.120928},    
    {'path': f'{lwp_models}v8_model_weights/ayaan-v8-LGBM.py','weight': 0.070233},  
    {'path': f'{lwp_models}v8_model_weights/ayaan-v8-MLP.py','weight': 0.089275},  
    {'path': f'{lwp_models}v9_model_weights/ayaan-v9-LGBM.py','weight': 0.169505},  
]  
INTERCEPT = -0.200474
```

## CV Strategy
All models' CVs have been created with the following split. 
This allows for proper weighting of the ensemble.

```python
skf = StratifiedKFold(n_splits=5,shuffle=True,random_state=42)
fold = np.zeros(len(train),dtype='int8')
for n, (_, val_idx) in enumerate(skf.split(train, (train['score'] * 2).astype(int))):
    fold[val_idx] = n
train['fold'] = fold
```


## Ayaan part
I created the following 3 models.

-  ayaan-v8-LGBM.py
    - LGBM model, CV 0.59759
- ayaan-v8-MLP.py
    - MLP model, CV 0.59716
- ayaan-v9-LGBM.py
    - LGBM model, CV 0.58993

### ayaan-v8-LGBM.py

- Model: LGBM (CV 0.59759)
- Total Feature number: 1,339
- Feature Engineering
    - Solution based on "https://www.kaggle.com/code/alexryzhkov/lgbm-and-nn-on-sentences"
    - get Essay() [Ref.](https://www.kaggle.com/code/kawaiicoderuwu/essay-contructor)
    - sentence aggregations features
    - paragraphs aggregations features
    - nonspace ngram features
    - CountVectorizer features
    - TFidfVectorizer features (「analyzer="char"」 is important.They boost CV by +0.005 and public by +0.003 depending on models. Thanks for finding, @alansmithe)
    - class Preprocessor features [Ref.](https://www.kaggle.com/code/abdullahmeda/enter-ing-the-timeseries-space-sec-3-new-aggs)
    - Lagged Features (up_time_lagged, down_time_lagged, down_time_minus1_lagged)
    - Time Differences and Aggregated Statistics

```python
logs['time_diff'] = abs(logs['down_time'] - logs['up_time_lagged']) / 1000
group = logs.groupby('id')['time_diff']
largest_lantency = group.max()
smallest_lantency = group.min()
...
logs['iki_dif'] = abs(logs['down_time'] - logs['down_time_lagged']) / 1000
group = logs.groupby('id')['iki_dif']
iki_max = group.max()
iki_min = group.min()
```

    - Pause Durations
```python
pauses_half_sec = group.apply(lambda x: ((x > 0.5) & (x < 1)).sum())
pauses_1_sec = group.apply(lambda x: ((x > 1) & (x < 1.5)).sum())
pauses_1_half_sec = group.apply(lambda x: ((x > 1.5) & (x < 2)).sum())
pauses_2_sec = group.apply(lambda x: ((x > 2) & (x < 3)).sum())
pauses_3_sec = group.apply(lambda x: (x > 3).sum())

iki_pauses_half_sec = group.apply(lambda x: ((x > 0.5) & (x < 1)).sum())
iki_pauses_1_sec = group.apply(lambda x: ((x > 1) & (x < 1.5)).sum())
iki_pauses_1_half_sec = group.apply(lambda x: ((x > 1.5) & (x < 2)).sum())
iki_pauses_2_sec = group.apply(lambda x: ((x > 2) & (x < 3)).sum())
iki_pauses_3_sec = group.apply(lambda x: (x > 3).sum())
```


### ayaan-v8-MLP.py
- Model: LightAutoML MLP (CV 0.59716)
- Total Feature number: 1,339
- Feature Engineering
    - Same feature as “ayaan-v8-LGBM.py”

### ayaan-v9-LGBM.py
- Model: LGBM (CV 0.58993)
- Total Feature number: 1,390
- Feature Engineering
    - Same feature as “ayaan-v8-LGBM.py”
    - Added @nazarov, @takuji’s feature (This is a very powerful feature. Boosted CV 0.007+. More on this in the @nazarov and @takuji parts.)


## kuro_B part
### KAA_model2/KAA_model2_infer.py
- Model: LightAutoML denselight(CV0.6135 / public0.59)
- Total Feature number: 865
- Feature Engineering
   - Based on this [notebook](https://www.kaggle.com/code/hiarsl/feature-engineering-sentence-paragraph-features). 
   - Add some features. 
        - a variant of split_essays_into_paragraphs /  compute_paragraph_aggregations(functions that splits essays by "\n\n" and make features for each segment.)
            - This improved both cv & public by + 0.001.
        - Other features slightly improved  cv & public.
- Important setting
    - nn_params={"cont_embedder": "plr"}
        - This setting improved cv by +0.01 and  public by +0.004.
        - It's plr embedder mentioned in this [paper](https://openreview.net/forum?id=pfI7u0eJAIr).




## esprit part
### NLP model
I created NLP models with reconstructed essays as input and scores as output.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3190389%2F09b93e128b1601a058ecfd3c969ec661%2Fimage_nlp_part.png?generation=1704962667288649&alt=media)

- Essay reconstructor
    - [[Updated - 75.35% acc] Revealing hidden words](https://www.kaggle.com/code/jasonheesanglee/updated-75-35-acc-revealing-hidden-words?scriptVersionId=148517101)
- Model
    - Backbone: deberta-v3-base
    - GPU I used: single RTX 3090
    - Train time: 27 minutes / epoch
- What didn't work
    - Using the constructor that does not output uppercase made the score slightly worse.
    - Adding tokens like ["q" * n for i in range(16)] made the score worse.
    - Adding pseudo-labeled Feedback 2 or Feedback 3 data to the training data did not improve scores.
    - Changing the base model to the large model did little to improve scores.
- Best CV: 0.61083

In the end, I created 8 models with 10 epochs training with all essays.


## ln part

### Ridge
I was lucky to find my key to this competition early. It was a Ridge model.
The ensemble, consisting of LGBM with 165 public and 51 of my features, a simple NN with two layers trained on the same features, and a Ridge model scored 0.561 on Private, which is strong gold. So I begin the description with Ridge. It was applied to Tfidf features with the following settings.

```python
def word_tokenize(text):
    return text.split()

all_essays = all_essays.str.replace('.',' .',regex=False)
vec = TfidfVectorizer(tokenizer=word_tokenize, lowercase=True, 
                      token_pattern=None,min_df=16,ngram_range=(1,upper))
X = vec.fit_transform(all_essays)
model = Ridge(alpha=.7)
model.fit(X[:len(target)],target)
```
For upper from 7 to 4 the models CVs are {7:0.62832, 6:0.62829, 5:0.62964, 4:0.63795:}. The scores are not impressive, but they significantly improve the ensemble in both CV and LB.

### Feature engineering
I will only describe the features that I created in the hope that they will differ from the publicly available ones.
#### GridFeatureMaker
While most of the public notebooks calculate statistics for gaps, this class makes the same for fixed 60 time intervals 30 seconds each. PCA factors are calculated for selected statistics. I used PCA in order to 
- Limit the number of features;
- Make features different from those calculated for gaps.

#### KNNFeatureMaker
Only 3 but rather strong features. KNN regressor predictions based on 
- statistics of the lengths of words;
- statistics of text_change;
- TfidfVectorizer features generated only by punctuation.

#### External data features
I fitted models to the following datasets with letters replaced by "q".
- [FB3](https://www.kaggle.com/competitions/feedback-prize-english-language-learning)
- [FB2](https://www.kaggle.com/competitions/commonlit-evaluate-student-summaries)
- [AES](https://www.kaggle.com/datasets/thevirusx3/automated-essay-scoring-dataset)
- [IELTS](https://www.kaggle.com/datasets/mazlumi/ielts-writing-scored-essays-dataset)
The models' predictions for the competition dataset are very strong features. When @kurokurob added them to his model, the boost was 0.008. There were 10 days left until the end and all the models were already quite strong by this time. I fitted Ridge, text-CNN model and Deberta-v3-xsmall. In the final version FB2 and FB3 are predicted by Deberta-v3-xsmall, AES and IELTS by Ridge.


### Nonlinear models
#### LGBM

I started with the brilliant notebook of @awqatak  [Silver-bullet](https://www.kaggle.com/code/awqatak/silver-bullet-single-model-165-features). Special thanks to him. After adding my features and additional tuning I got 10-fold CV 0.58880.

#### Simple NN with 2 FC layers and skip connection
It was trained on the same features as LGBM, 10-fold CV 0.59084

#### Deberta-v3-xsmall
After teaming up with @takuji, I modified his training code and achieved with deberta-v3-xsmall trained on lowercase reconstructed essays (the output of [fast essay constructor](https://www.kaggle.com/code/yuriao/fast-essay-constructor)) performance close to base and large models, 5-fold CV 0.611-0.613. This model was used for fitting to external datasets and obtaining external data features.

### What didn’t work
#### Training LM with small vocabulary from scratch
Deberta tokenizer vocabulary doesn't contain tokens 'qqq','qqqq',... Here is the example
```python
tokenizer.tokenize('q qq\n qqq.q qqqqq')
# ['▁q', '▁', 'qq', '▁q', 'qq', '.', 'q', '▁q', 'qq', 'qq']
```
That’s why tokenizing essays we get very long sequences. We used max_len 2048 in our models. I created vocabulary consisting from punctuation, tokens like ‘q’*n and special tokens (55 tokens total), made a custom tokenizer for it, and tried to train deberta-v3-xsmall (and its variants with reduced dimension) from scratch on a large corpus with letters replaced by ‘q’ as MLM. I spent a lot of time on this project but failed. I couldn’t push the score below 0.63.

#### Text CNN
Best 5-fold CV was about 0.63 and it didn’t improve ensemble

#### Other NN architectures
I tried RNN, different variants of Transformer including the one presented by @pdnartreb in his [winning solution](https://www.kaggle.com/competitions/predict-student-performance-from-game-play/discussion/420217) with no success.

PS. See [this post](https://www.kaggle.com/competitions/linking-writing-processes-to-writing-quality/discussion/469199) about the reason of the team disqualification.
