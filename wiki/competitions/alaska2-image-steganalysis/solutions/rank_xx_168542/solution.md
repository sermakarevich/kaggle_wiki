# Single Effnet-B0 Private LB 0.921: How to Modify Effnet Architecture

- **Author:** Qishen Ha
- **Date:** 2020-07-21T03:40:41.597Z
- **Topic ID:** 168542
- **URL:** https://www.kaggle.com/competitions/alaska2-image-steganalysis/discussion/168542
---

Hi everyone. Congrats to all winners and thanks to the organizers for this interesting (and harsh) competition!

Here I want to show you how we modified the EfficientNet-B0 architecture to get Private LB 0.921 (Public LB 0.930~)

Firstly, add 3 Conv2d Layers before EfficientNet like this:

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F448347%2Fd81542263f329ce3547f7206279f088f%2Fp1.png?generation=1595302919316310&amp;alt=media)


Secondly, remove block #5 and #6 in the original  EfficientNet architecture like this:

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F448347%2Fd75494dcecbe1e77b30bf41e93916f66%2F2.png?generation=1595302943135345&amp;alt=media)


Simply doing this 2 tricks we were able to boost our local AUC of 30epo experiment from 0.916 -&gt; 0.921
Then further train for another 30epo (60epo in total), we reach local AUC 0.926. With TTA around 0.930

## Code

```
import timm

class enetv2(nn.Module):
    def __init__(self, backbone, out_dim):
        super(enetv2, self).__init__()
        self.conv1 = nn.Conv2d(3, 6, 3, stride=1, padding=1, bias=False)
        self.conv2 = nn.Conv2d(6, 12, 3, stride=1, padding=1, bias=False)
        self.conv3 = nn.Conv2d(12, 36, 3, stride=1, padding=1, bias=False)
        self.mybn1 = nn.BatchNorm2d(6)
        self.mybn2 = nn.BatchNorm2d(12)
        self.mybn3 = nn.BatchNorm2d(36)

        self.enet = timm.create_model('efficientnet_b0', pretrained=True)
        self.enet.conv_stem.weight = nn.Parameter(self.enet.conv_stem.weight.repeat(1, 12, 1, 1))

        self.dropout = nn.Dropout(0.5)
        self.enet.blocks[5] = nn.Identity()
        self.enet.blocks[6] = nn.Sequential(
            nn.Conv2d(self.enet.blocks[4][2].conv_pwl.out_channels, self.enet.conv_head.in_channels, 1),
            nn.BatchNorm2d(self.enet.conv_head.in_channels),
            nn.ReLU6(),
        )
        self.myfc = nn.Linear(self.enet.classifier.in_features, out_dim)
        self.enet.classifier = nn.Identity()

    def extract(self, x):
        x = F.relu6(self.mybn1(self.conv1(x)))
        x = F.relu6(self.mybn2(self.conv2(x)))
        x = F.relu6(self.mybn3(self.conv3(x)))
        x = self.enet(x)
        return x

    def forward(self, x):
        x = self.extract(x)
        x = self.myfc(self.dropout(x))
        return x
```