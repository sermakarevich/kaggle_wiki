# 6th place solution

- **Author:** Azat Akhtyamov
- **Date:** 2018-01-24T11:05:14.703Z
- **Topic ID:** 48193
- **URL:** https://www.kaggle.com/competitions/statoil-iceberg-classifier-challenge/discussion/48193
---

Hello, dear Kaggle community! Here I will share my approach to this competition. Without further ado let's begin.

## Leak or feature?
![Image]( https://kaggle2.blob.core.windows.net/forum-message-attachments/273251/8367/1.png)
As it was stated during the discussions, some additional information was hidden in the angle value, which was the key in this competition. To understand this, plot the distribution of classes with respect to angles. Red color stands for the ships, while blue for the icebergs. On this plot, periodical blue lines are easy to distinguish, some ship's clusters are also noticeable. Based on that I generated 3 features. : amount of samples for this particular angle (including the test set), mean target value for this particular angle (excluding current observation to prevent leakage), mean target value for some small neighborhood of the particular angle (R = 0.025 was the best). Logistic regression trained on this three values alone was able to score nearly 0.2 on the public leaderboard :)

## NN architecture
During my experiments, I have found that the best way to utilize leaky features is the following: add 3 channels filled with leaky values accordingly (LOL). Models with two inputs were hard to train (you have to train them separately, then merge and train again) and worse on the leaderboard. 

My NN architecture: 

    inputs = Input((75,75,5))
    conv1 = Conv2D(64, (9, 9), padding='valid', activation='elu')(inputs)
    conv1 = BatchNormalization(momentum = 0.99)(conv1)
    pool1 = MaxPool2D(pool_size=(2, 2))(conv1)
    drop1 = Dropout(0.1)(pool1)

    conv2 = Conv2D(64, (5, 5), padding='valid', activation='elu')(drop1)
    conv2 = BatchNormalization(momentum = 0.95)(conv2)
    pool2 = AvgPool2D(pool_size=(2, 2))(conv2)
    drop2 = Dropout(0.1)(pool2)

    conv3 = Conv2D(64, (3, 3), padding='valid', activation='elu')(drop2)
    conv3 = BatchNormalization(momentum = 0.95)(conv3)
    pool3 = MaxPool2D(pool_size=(2, 2))(conv3)
    drop3 = Dropout(0.1)(pool3)

    conv4 = Conv2D(64, (3, 3), padding='valid', activation='elu')(drop3)
    pool4 = AvgPool2D(pool_size=(2, 2))(conv4)

    gp = GlobalMaxPooling2D()(pool4)

    out = Dense(1, activation = 'sigmoid')(gp)


Notice, that it has only 200K parameters. I have started the competition with this model. Finetuning had no results on the leaderboard so I decided to spend my submissions for checking the ideas. I trained 200 models with different seeds and take the median of top 100 models on validation. This blending scored 0.1065 on public leaderboard and 0.0946 on private.

## Augmentation and pseudo labeling
During the first model training, I couldn't improve the score using image augmentation. Also, some part of the data was excluded from the training set since the angle value was unknown for this observations. Since the first model was pretty confident for the most of the test data, there also was a place for pseudo labeling. Thus, I added all images from the test dataset (except generated) with predictions less than 0.01 or more than 0.99, updated my pipeline with rotations (±5, ±10, ±15, ±30, ±45, ±60). Amount of pseudo labeled images was nearly 3000. In my new model with augmented data I was not using any angle information, therefore, there was no need to neglect the data with missing angles. Again, I trained 200 models, used the median for top 100 models. Afterwards, I averaged the predictions for this two models, where the first model was not confident enough (from 0.1 to 0.9). This model scored 0.0940 on public and 0.0910 on private. After some analysis, I've found, that the first model tended to make mistakes on the validation set if the mean was equal to 0.5. Then I decided to average two models only if the mean is approximately 0.5. Sadly, but on public it scored only 0.0984, so I decided to submit the previous blending. However, on private it scored 0.0873. 

Interestingly, that all the models based on the leaky features achieved a better score on the private set. 

FYI: all the models were trained with 1080 Ti. However, any GPU with 4gb ram should be enough, which is rare in modern CV competitions. 

Thank you for your attention.
Also, thanks to Statoil and Kaggle for this competition :)