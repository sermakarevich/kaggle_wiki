# 25th place solution

- **Author:** Dieter
- **Date:** 2018-06-28T07:12:54.113Z
- **Topic ID:** 59902
- **URL:** https://www.kaggle.com/competitions/avito-demand-prediction/discussion/59902

**GitHub links found:**
- https://github.com/khumbuai/kaggle_avito_demand

---

First of all, thanks to kaggle as well as avito for this challenging competition. 

Let me quickly give an overview of my part of our solution.

**Summary**

Until last day we used a single layer stacking of different NN and LGB models. For the final submission we also trained our stack with xgb and blended the results with our LGB stacker 1:1.
The best NN scored 0.2194 the best LGB 0.2196. Some notes on what helped and did not help.

 - I spent a lot of time trying different factorization methods like LDA, libfm etc. but none improved my score
 - What helped a lot where features derived in public kernels like city population from wikipedia etc. 
 - I made a test on pseudo-labelling and found out it helped, but we had no submission and time left to incorporate
 - Features from pretrained image models (DenseNet, ILGNet, Ava) 
 - w2v embeddings trained from train active as described in one of my kernels
 - a higher k-folder significantly improved the score, even more when bagging same models with different seeds
 
**Feature engineering**

We tried/ used most of the features from public kernels, however two interesting features we found were:

 - number of duplicates per user. While Benjamin drops duplicates in his kernel we considered the number of duplicates important and this helped
 - my teammate had a great idea seeing item_seq_number as a sequence. (sometimes the obvious is hard to see) and came up with the idea to use the price difference of consecutive items as feature, which improved LB a lot 



**NN structcture**

I used the following NN structure, where I did TFIDF on character level on param_3  and w2v embeddings on text. I fed all numerical features we had (including a ridge model trained with price as target)


    def build_model():
    sparse_params = Input(shape=[X_train['sparse_params'].shape[1]], dtype='float32', sparse=True, name='sparse_params')

    categorical_inputs = []
    for cat in cat_cols:
        categorical_inputs.append(Input(shape=[1], name=cat))

    categorical_embeddings = []
    for i, cat in enumerate(cat_cols):
        categorical_embeddings.append(
            Embedding(embed_sizes[i], 10, embeddings_regularizer=l2(0.00001))(categorical_inputs[i]))

    categorical_logits = Concatenate()([Flatten()(cat_emb) for cat_emb in categorical_embeddings])
    categorical_logits = prense(categorical_logits, 256)
    categorical_logits = prense(categorical_logits, 128)

    numerical_inputs = Input(shape=[len(num_cols)], name='numerical')

    numerical_logits = numerical_inputs
    numerical_logits = BatchNormalization()(numerical_logits)
    numerical_logits = prense(numerical_logits, 256)
    numerical_logits = prense(numerical_logits, 128)

    params_logits = prense(sparse_params, 64)
    params_logits = prense(params_logits, 32)

    desc_inp = Input(shape=[max_len_desc], name='desc')
    title_inp = Input(shape=[max_len_title], name='title')
    embedding = Embedding(nb_words, embed_size, weights=[embedding_matrix], trainable=False)  # nb_words
    emb_desc = embedding(desc_inp)
    emb_title = embedding(title_inp)
    emb_text = Concatenate(axis=1)([emb_desc,emb_title])

    text_logits = SpatialDropout1D(0.2)(emb_text)
    text_logits = Bidirectional(CuDNNLSTM(128, return_sequences=True))(text_logits)
    text_logits = Conv1D(64, kernel_size=3, padding="valid", kernel_initializer="glorot_uniform")(text_logits)
    avg_pool = GlobalAveragePooling1D()(text_logits)
    max_pool = GlobalMaxPool1D()(text_logits)
    text_logits = Concatenate()([avg_pool, max_pool])
    x = Dropout(0.2)(text_logits)
    x = Concatenate()([categorical_logits, text_logits])
    x = BatchNormalization()(x)
    x = Concatenate()([x, params_logits, numerical_logits])
    x = Dense(512, kernel_initializer=he_uniform(seed=0))(x)
    x = PReLU()(x)
    x = Dense(256, kernel_initializer=he_uniform(seed=0))(x)
    x = PReLU()(x)
    x = Dense(128, kernel_initializer=he_uniform(seed=0))(x)
    x = PReLU()(x)
    x = LayerNorm1D()(x)
    out = Dense(1, activation='sigmoid')(x)

    model = Model(inputs=[desc_inp] + [title_inp] + [sparse_params] + categorical_inputs + [numerical_inputs],
                  outputs=out)

    model.compile(optimizer=Adam(lr=0.0005, clipnorm=0.5), loss='mean_squared_error',
                  metrics=[root_mean_squared_error])
    return model