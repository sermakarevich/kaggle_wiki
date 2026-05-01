# 5th place solution: A thousand Epochs and a Crazy Transformer

- **Author:** NikhilMishra
- **Date:** 2021-11-04T15:12:31.900Z
- **Topic ID:** 285402
- **URL:** https://www.kaggle.com/competitions/ventilator-pressure-prediction/discussion/285402

**GitHub links found:**
- https://github.com/tensorflow/addons

---



Firstly congratulations to everyone who did great in this competition. Now please don’t run away after reading this:
**There was no magic in our solution :joy:**

@sahil711 and I worked crazy hard in the last week for this, so hope you enjoy, and let us know if any questions.

Let's dive into the key features of our solution:
1. **Sequence length of 40 instead of 80**:
    We did not understand why people did not try this, (or maybe have tried and we missed out :) ). The maximum u_out==0  breath_id had sequence length 35, so we could easily half the sequence length. This helped us save a lot of time in the last week doing faster experiments and getting faster results. There was no difference in the cross validation score if you used a full sequence length or halvened it. In hindsight maybe models with full seq. length could have added some level of diversity to our final solution.
2. **Classification Instead of Regression** :
    @cdeotte public transformers on regression was so simple and amazing, but nevertheless regression transformers did not work for us.
    Infact we struggled with regression across various architectures. Classification was working way better in our experiments and we just stuck to it till the end.
3. **Loss Function** : We tried a lot of losses like:
    - Cross Entropy (CE)
    - Smoothened CE (https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/278362)
    - Ordinal CE (tried smoothing here too :p)
    - Focal Loss
    But CE worked best in the end. To be honest we could have experimented with the loss a bit more, but due to time constraints we just went in the direction where things seemed more promising.
4. **Learnable Frontend**:
    Our first inutuition was that similar to last few audio competitions, here too 1D CNNs will play an important role. Therefore we tried multiple 1D CNN based frontend, but we were unable to beat the performance by hand-crafted features.
    Hence, we combined the two i.e we used both the hand-crafted features and also concatenated output of the 1D CNN layers applied on top of the numerical features.
    The frontend arch. was simple:
     ![https://ibb.co/rcN21BR](https://ibb.co/rcN21BR)
5. **Highly parameterized Deep Transformers with Heavy Dropout**:
    Initially we had started with a simple transformer (2 layer deep) with low embedding size (32). But it was not matching the performance of LSTMS even in the training loss, so we started overparameterizing the model, intially by increasing the embedding size, and the number of heads. This helped a lot and brought the training and validation losses both down. Next step was to go deep by increasing the number of encoder layers, here the model started overfitting, so to tackle it we introduced slight dropout which helped improve the validation loss. Little did we know then, we would be tuning the number of encoder layers and dropout till the end of the competition. Our final model had 20 encoder layers with 128 heads and a dropout of 0.8 in the attention as well as the fully connected layers. I swear we would have made the dropout almost 1, had the competition gone for 2 more weeks :joy:
        This overparameterization (especailly with large number of heads) with heavy dropout we believe is the biggest key to our top high performing model.
    Another great idea which helped us train the transformers was from the paper [https://arxiv.org/abs/2003.04887](ReZero)
    Instead of directly adding the output of a previous layer to the current output , you can introduce an additional parameter alpha to weigh the output of the current layer. This helps the network to decide how much of the current information you want to retain, atleast that’s what we understood intuitively. This according to the paper and our results, improved the convergence as we went deeper.
    *PS: We are unable to get the same performance using PyTorch despite replicating the same architecture*
6. **Wannabe Conformers**: 
    We wanted to try something different with the transformers. Intially the idea was using conformers, but we couldn’t get the same level of performance as we were getting using a simple transformer encoder layer. So, we lazily applied some convolutions alongwith the transformer encoder layer, and it worked out just great. Normally we feed the output of the last encoder layer to the next which is:
    `Input_Encoder(N) = Output_Encoder(N-1)`
    Instead we did:
    *`Input_Encoder(N) = Concat([Output_Encoder(N-1), 1D_Conv(Ouputut_Encoder(N-1)]). `*
    This operation alone gave us a direct boost of 0.01 in the CV.
7. **Multihead Output**:
    This idea was inspired from @hengck23 (https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/278964) .
    We used two outputs one to predict the sequence where u_out == 0, the other to predict u_out == 1 and then merged them.
    This idea was one of the last things we did, but it did help us getting the 5th place, without it we would be 6th.
8. **Validation Strategy**:
    We used a simple KFold strategy. To begin with we were using K=5,but soon shifted to higher values of K like (10/15)
9. **Final Model and Scores**:
    Above described model gave ~0.107 CV on 15Fold CV and scored ~0.102 on LB.
    Next we decided to train the model on the entire data with different seed. This was driven by this dicussion here (https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/278964#1559594). Thanks @hengck23 !!
    *We trained our models for 1000 epochs (yes you read this right, this started out as a joke https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/274892 :p )*
    After training the model on the entire data on 15 different seeds, we are able to reach out current score of 0.0999 Public LB and 0.1022 on Private LB.
10. **Resources**:
    Finally we would like to thank google colab pro+ :p.
    We purchased 5 colab pro+ accounts (ouch...) to run our models. On one colab pro with low ram you can run 3 tpu sessions in parallel. And with 5 accounts we were able to run 15 models parallely. One colab pro+ account can run in background for 24 hours, and 1000 epochs took approximately 22 hrs. The models still did not converge though and I am sure if we ran the model for another 500 epochs we would get a boost of 0.005, but there was no time for that :), we were busy trying out other experiments.
11. **Feature Engineering**:
    Our feature engineering was nothing special, we had our own sets of features, but mostly very similar to public kernels. The big boost was the architecture.
12. **Lot of Things that Did Not Work :stuck_out_tongue:**:
    We tried lots of different things and most of them didn’t work. Some of them are listed below:
    - Augmentations:
        * Add some noise to the input signal
        * Shift Augmentation-> since we are using only 40 timesteps, so rather than using first 40, shift by n and use n:n+40
        * Flip augmentation
    - Mutli Task Training:
        * Instead of using R,C values in the input, we thought of using them as auxiliary targets.
        * Loss was weighted CE on (pressure class, R,C)
        * We missed out on using delta pressure (1 delta and 2 delta) as auxiliary targets.
    - Non-Transformer Architectures:
        We wouldn’t call them as failed experiments but we are not able to get a score anywhere close to the final transformer and hence these didn’t add any value to the final solution. Some of archs tried were:
        * Multi Layer LSTMs
        * Original Conformers :p
        * More complex 1DCNN frontends
        * LSTM+Transformers
**FINAL MODEL ARCHITECTURE:**
    ![https://ibb.co/pn1xc4x](https://ibb.co/pn1xc4x)