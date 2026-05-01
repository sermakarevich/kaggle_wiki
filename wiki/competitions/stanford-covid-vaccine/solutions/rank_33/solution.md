# 33rd Place - RNA Folding Analysis

- **Author:** Chris Deotte
- **Date:** 2020-10-07T03:31:02.067Z
- **Topic ID:** 189236
- **URL:** https://www.kaggle.com/competitions/stanford-covid-vaccine/discussion/189236
---

# OpenVaccine: COVID-19
I'm excited to win solo silver. Thank you Eterna and Kaggle for hosting this fun and important competition. Five days ago, I knew nothing about RNA. Now I know the basics and I'm curious to learn more about this mysterious molecule.

# Unique Competition
This is unique competition. When we call `model.fit(X, y)`, we use features `X` to predict targets `y`. Many Kaggle competitions have noisy targets `y` due to human labeling. This competition had noisy targets **and** noisy features! The provided features `X` were only estimates and not truth and the targets `y` were estimates too!

# Private Test `id_01cd826d9`
Here's private test RNA `id_01cd826d9`. The provided structure is display below. (Plots use @its7171 [notebook][2])
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2F0f4190923b04ac5103045f5e9bf30d85%2Fimg0.jpg?generation=1602037311050479&alt=media)

# RNA Folding `id_01cd826d9` Uncertainty
The above provided structure is only a **guess**. We see in the picture that there are attractions `(1)` and `(2)`. The bases `A` and `U` each have a probability of 14% to bond as indicated by the `bpps` matrix. Therefore private test `id_01cd826d9` may actually have the following structure. Note, I have changed the color scheme below. Blue indicates high probability of bonding while yellow indicates low probability.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2Fa293c37ca79657fa55bcb2a22152b297%2Fimg2.jpg?generation=1602037322557672&alt=media)

# RNA Folding `id_01cd826d9` Uncertainty
We still don't know if the structure is the above. We notice that there are attractions `(3)`, `(4)`, `(5)`. Therefore the RNA may fold into the following
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2F135cdd09c9f07df86b39f69197a8163c%2Fm3.png?generation=1602037807933315&alt=media)

# Dealing With Uncertainty
Since the structure is uncertain, I did 2 things. 
* Convert the `bpps` matrices into color images and convolute them into embeddings for my models
* Predict targets for the top 3 folding of each test RNA and average according to probability
  
If I had more time, I would train with all the different folding of train images and set train sample weight according to their probability.

# BPPS Matrix
Below is an example BPPS matrix. To input these into a CNN, first skew the matrix. Then each number in the matrix represents one of three types of bond (1) C-G (2) A-U (3) G-U. Change that cell to red, green, blue respectively. Set the intensity of the color equal to the value in the matrix. Next convolute maintaining the `seq_length` but using `strides` to reduce the other dimension

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2Ff4371b3166cf5ffa5ac6cea423814dde%2Fimg3.jpg?generation=1602040512839574&alt=media)

        inp2 = L.Input(shape=(seq_len, WIDTH, DIM))
    
        x2 = L.Conv2D(24,3,padding='same',activation='relu')(inp2)
        x2 = L.Conv2D(24,3,strides=(1,2),padding='same',activation='relu')(x2)
    
        x2 = L.Conv2D(24,3,padding='same',activation='relu')(x2)
        x2 = L.Conv2D(24,3,strides=(1,2),padding='same',activation='relu')(x2)
    
        x2 = L.Conv2D(24,3,padding='same',activation='relu')(x2)
        x2 = L.Conv2D(24,3,strides=(1,2),padding='same',activation='relu')(x2)
    
        x2 = tf.reshape(x2,shape=(-1, x2.shape[1], x2.shape[2]*x2.shape[3] ))

# Example Foldings
For the `BPPS` matrix above, below are some sample foldings
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2F17f5e7e66a48ee6c202639376136dbea%2Fimg4.jpg?generation=1602039065083154&alt=media)

# Starter Notebooks
I studied the following 4 starter notebooks. Thanks, these notebooks are great! 
### GRU/LSTM @xhlulu
https://www.kaggle.com/xhlulu/openvaccine-simple-gru-model
### Deep GCN @symyksr
https://www.kaggle.com/symyksr/openvaccine-deepergcn
### AE Pretrain, GNN Attn CNN - TensorFlow @mrkmakr
https://www.kaggle.com/mrkmakr/covid-ae-pretrain-gnn-attn-cnn
### AE Pretrain, GNN Attn CNN - PyTorch @takadaat
https://www.kaggle.com/takadaat/openvaccine-pytorch-ae-pretrain

# Build 109 Models!
I built 109 different models by modifying the above starter notebooks and then predicted the top 3 foldings for each test RNA (reported by `ViennaRNA` and `ViennARNIE`).  Next I plotted the correlations of their predictions. I removed models whose predictions looked strange and ensembled the rest with models of similar type. Then I ensembled the ensembles into a final model with `(GRU + GCN + 2 * TF + 2 * PY)/6`

With LB probing, I discovered that multiplying the public LB predictions by `1.04` improved LB score. So, for my final private submission, I also multiplied predictions by `1.04`. This proved to be helpful.
  
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2F4adadba9f7f2f71edd8dea41cc738eea%2Fcorr_mat.png?generation=1602039482879603&alt=media)

# Thank You
Thank you everyone for your sharing your discussions and notebooks. I could not have made my models without your help.

[1]: https://www.kaggle.com/c/stanford-covid-vaccine/discussion/189182
[2]: https://www.kaggle.com/its7171/how-to-use-arnie-on-kaggle-notebook