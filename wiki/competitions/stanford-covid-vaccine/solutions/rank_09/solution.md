# 9th solution

- **Author:** Youhan Lee
- **Date:** 2020-10-09T02:18:30.220Z
- **Topic ID:** 189845
- **URL:** https://www.kaggle.com/competitions/stanford-covid-vaccine/discussion/189845
---

#	1. Introduction
The COVID-19 RNA vaccine related competition was held in Kaggle from 9/11 to 10/8 for a month.
This competition was led by Rhijus Das, one of Stanford University's professors in biochemistry, https://profiles.stanford.edu/rhiju-das.

There is a global effort to create a COVID-19 vaccine.
However, there are several vaccine candidates, but it is said that there has been a problem of degradation of activity.

In this competition, given each RNA vaccine sequence, the goal was to predict the reactivity of each part of the sequence under various environmental conditions (pH, temperature).

#	2. Data
The data is given a sequence consisting of A, G, U, C, structural information, and predicted loop type as shown below.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1155353%2Fe4301e4b373db920f23f2de72acae141%2Ffig1.png?generation=1602209693538402&alt=media)

#	3. Methodology

A brief of the solving process is shown in the figure below.
We need to optimizer inputs, encoders, and heads for a month 😊

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1155353%2F3d0008a25b8d4ad33d29fd23a6510cbf%2Ffig2.png?generation=1602209716128348&alt=media)

#	4. Solutions

First I needed to convert the sequences given as inputs to numbers before embedding them in the encoder. Since it is a different way of expressing the same RNA, there can be two ways.

a.	Convert them together
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1155353%2F8ba7489d06ba62c6ea4d17d97c4b589d%2Ffig3.png?generation=1602209732298186&alt=media)

b.	Convert them individually
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1155353%2F8e97cd0c828c25b56a961cf640b5a246%2Ffig4.png?generation=1602209750766042&alt=media)

At first, I used a, but it's a different way of expressing, so I tested b. \
Actually, b was good on the cv score, so I chose method b. 

These encoded sequences have a (batch size, length of sequence, 3) matrix, and become a matrix (batch size, length of sequence, dimension of embedding) after the embedding layer.

### my solution
Besides the sequence, I added other features. RNA sequence can have a probability of being linked. The organizer gave a (N, N) adjacency matrix called bpps. Since tokens in each sequence are probability values reaching different tokens and structures, it could be a very important feature, and many Kagglers put this information in the input.
https://www.kaggle.com/xhlulu/openvaccine-simple-gru-model
https://www.kaggle.com/its7171/gru-lstm-with-feature-engineering-and-augmentation
https://www.kaggle.com/hidehisaarai1213/openvaccine-checkout-bpps

In addition, the statistical features that the sequence has are also included.
As a result, it becomes:

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1155353%2F965e6b6aab8450cfbcb6696d4dcc892b%2Ffig5.png?generation=1602209787702488&alt=media)

The possibility of GNN began to be discussed from the beginning of the competition, and people started to use GNN. At first, I didn’t use GNN. I also used GNN In the middle of the competition.

In my GNN, node and edge features were created, and additional statistical features were also used. 
All this baseline are from other kagglers. Thanks 😊 
You can put it as a multi input.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1155353%2Fb66c0f42373ebe726f06380d82cb9786%2Ffig6.png?generation=1602209813885439&alt=media)



Now I needed to use encoders that can manipulate these embedded features well.
Almost all architectures were proposed in this competition. RNN (gru, lstm), transformer, GNN, wavenet, etc. were used.

In particular, GNN based on self-supervised learning was shared, and this approach gave a very strong score. I think Most of the gold zones used it.

https://www.kaggle.com/mrkmakr/covid-ae-pretrain-gnn-attn-cnn

I used all of architectures above. I opened, studied and customized all of the baselines shared by many Kagglers. These are the model structures I did.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1155353%2Fce2b04e3497574d9db6a65d17514b0f3%2Ffig7.png?generation=1602209839803512&alt=media)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1155353%2F1fd00b23b4e4bbc89b027ce6325661fc%2Ffig8.png?generation=1602209854399900&alt=media)

(1), is an approach made to learn sequence data.
(2), (3), (4) are the approaches created to learn graph data.

#	5. Discussion
My major was Computational Chemistry. And I had 3rd place in the molecular property prediction competition last year, and my previous roommate was doing RNA experiments, so I started the competition with a lot of background knowledge.

The big issue of this contest is that the train and test RNA sequence lengths are different, and the data contains noise. The RNA sequence length used for training was 107, and the final ranking was obtained for 130 sequences.


I came up with the following strategy to be robust against these noise and other sequences.
a.	Make models as many as possible and do ensemble
b.	Feature engineering
c.	Using GNN Much more
d.	Diversifying the training data
A.	Dataset(all data), Dataset(SN_filter == 1), Dataset(signaltonoise > 1)


I created the (N, N) matrix for fixed attention in various ways. Bpps was created using several packages, and the distance matrix was further expanded using gaussian.

for gamma in np.arange(10):
        Dss.append(np.exp(-np.power(Ds, 2) * gamma))
    Ds = np.stack(Dss, axis = 3)

As a result, the above strategy seems to work well.
It was 10th in public, 2nd in non-filtered data (1st private), and 9th in filtered data (2nd private), so My solution achieved an generalization which is very important issue in machine learning.

The ensemble is shown below.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1155353%2F0650b58e841d94c50bf10e7b19ecada2%2Ffig9.png?generation=1602209880738874&alt=media)

#	6. Acknowledgement
First of all, I dedicate my solution to those who suffer from Corona and to many who struggle to overcome Corona. 

I think it is a solution that many Kaglers have made together. Thanks to all Kaggler

Also, I sincerely thank my beloved wife who provided food, eye medicine to me. (I worked for this competition in the room on a weekday, weekend after honeymoon. bad husband..)

#	7. Final words.
I became the 195th grandmaster in the world by winning a solo gold medal in this competition. (nakama became a grandmaster on the same day as me. Congratulations.)
Yesterday, after the competition, I watched a movie(Thor Ragnarok) with Wife and, and there was a Grandmaster too.
I felt very good. I first knew Kaggle and have been kaggling for three years, shouting keep going.  Finally GM!!!!!!
I
