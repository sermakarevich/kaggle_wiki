# 6th place solution (UPDATED)

- **Author:** nyanp
- **Date:** 2020-10-07T03:50:01.220Z
- **Topic ID:** 189241
- **URL:** https://www.kaggle.com/competitions/stanford-covid-vaccine/discussion/189241
---

*2020-10-08 14:22 UTC: The first write-up was written in a hurry, so I've updated the details a bit. I'm really glad I got the gold medal at the end!*

#### Model
I trained various versions of the model with different loss and data based on the following ~~three ~~four different architectures.

- Model 1-a: CNN+GNN (private 0.35045, public 0.24371)
- Model 1-b: CNN+GNN+GRU (private 0.35192, public 0.24085)
- Model 2: Modified Version of @mrkmakr 's great [kernel](https://www.kaggle.com/mrkmakr/covid-ae-pretrain-gnn-attn-cnn)
- Model 3: Modified Version of @takadaat 's great [kernel](https://www.kaggle.com/takadaat/openvaccine-pytorch-ae-pretrain)

My "Model 1-a" is a bit similar to the solution of @kingychiu, after thinking about how to propagate the long-term interaction via pairing. Here is the architecture of my model:

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1532198%2Fb1daa7f96e24d96f932f802cc57d324c%2FCNN-GCN.png?generation=1602165368336895&alt=media)

`Residual Graph Attention` is a simple combination of `torch.bmm` and conv1d. The SE-Residual block is the same as the block of SE-Resnet, only the convolution has been changed from 2d to 1d. Kernel size of 1d convolution is small (3 to 7) to prevent overfitting.

```python
class ResidualGraphAttention(nn.Module):
    def __init__(self, ch, dropout):
        super().__init__()

        self.conv = nn.Sequential(
            nn.Conv1d(ch, ch, kernel_size=7, padding=3),
            nn.BatchNorm1d(ch),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Conv1d(ch, ch, kernel_size=7, padding=3),
            nn.BatchNorm1d(ch),
            nn.ReLU(),
            nn.Dropout(dropout)
        )
        self.relu = nn.ReLU()

    def forward(self, src, attn):
        """
        :param src: feature vector. [batch, features, seq]
        :param attn: attention matrix. [batch, seq, seq]
        :return:
        """
        h = self.conv(torch.bmm(src, attn))
        return self.relu(src + h)
```

The last relu layer corresponds to what is described in the postprocessing part. The primary and secondary bpps varies among models (contrafold, rnasoft...) to make diversity. Pre-training like @mrkmakr 's kernel was applied to all of my models, but I'm not sure how it affected the private score (public score was not improved at all by pre-training).

I was initially unsure of how robust GRU and Transformer were to changes in sequence length, so I focused on modeling CNN-GNN. Later on, I noticed that adding GRU layer improve a bit on public LB (Model 1-b) so I started to focus on the GRU model, but the first model was better after all.

#### Data
- Replace original structure, predicted_loop_type and bpps files with eternafold & its mfe structure
    - this gave me big boost (~0.005 in both public and private, see my comment below)
    - mea-based structure didn't help
- Add bpps from vienna(T=20, 50, 70), contrafold, rnafold as additional channels of attention layer

#### Feature
- max, sum, nb_count, 2ndmax, 3rdmax of bpps
- not using distance matrix

#### Validation
- 7-fold StratifiedGroupKFold
- Grouped by sequence similarity (use agglomerative clustering with hamming distance)

#### Loss
- training with all data
- use various sampling weight like log(snr + 1.1)/2, log(snr + 0.5)/2, ...

#### Training
- Adam with default parameters
- The first 30 epochs are trained using 5 columns, and then the weight of the 2 columns not used for scoring is reduced to 0.01

#### Ensemble
- Ridge stacking
- Use all five columns as features for each column's prediction

#### Postprocessing
- Clip all prediction with [-0.5, 100] (according to the data description, all ground truths should be greater than -0.5)

#### Others
- I tried to use eternabench to look at the effect of sequence length and to predict the effect of scaling, but I did not apply scaling based on these experiments because it didn't seem to be clear result for me. I should have looked more carefully.

#### Resut
 ~~I really wanted to get solo gold... 😥~~

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1532198%2F53ce2be1a5172288889ba72360a41330%2F22b3ff0b8f92a0f6d126e2ebed329864.png?generation=1602042636806898&alt=media)

I finally did it! 

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1532198%2Fe6909d4e5628e74654bda2bf6f9a8fdf%2Fcdb350b981b5515cbd56c48614920847.png?generation=1602167470518665&alt=media)