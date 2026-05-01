# [Public: 0.15881, Private:0.15864] GNN Solution

- **Author:** Tawara
- **Date:** 2020-06-30T08:29:04.207Z
- **Topic ID:** 162851
- **URL:** https://www.kaggle.com/competitions/trends-assessment-prediction/discussion/162851

**GitHub links found:**
- https://github.com/Tencent/MedicalNet

---

Congrats winners and the all participants got the medals ! and thanks to the host and Kaggle Team for holding this tough but interesting competition.

Maybe, as stated in [this post](https://www.kaggle.com/c/trends-assessment-prediction/discussion/162739), my final submission was not in time then I missed silver medal😅 

But I think my solution may be useful for someone and would like to share summary here.

## Overview
* Graph Neural Network approach (single model, 5-fold averaging)
* develop a model for each target (`age`, `domain1_var1`, `domain1_var2`, `domain2_var1`, `domain2_var2`)
* [convert fnc data into symmetric matrices](https://www.kaggle.com/c/trends-assessment-prediction/discussion/147128)(code is [here](https://www.kaggle.com/ttahara/technique-for-converting-fnc-to-matrix)) and use them as adjacency matrices' weights
* extract (53,512)-dim feature by pretrained resnet10-3D from [MedicalNet](https://github.com/Tencent/MedicalNet) (just using feature extractor, **not training on competition data**)

This approach works well for `age` but not for others, I show you the architecture especially for `age`.

## Model Architecture (for age)
![architecture](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F473234%2Ff34744551fb5dcc574d3e14f037120d3%2Fsolution_pipline.png?generation=1593505309611553&amp;alt=media)

## Important things (I think)
### **Independent** edge parameters
 
In general GNNs, edge parameters are shared in each layer. But I think relations between components can not be represented by shared parameters.

For reducing the number of parameters, I implemented this by a node-wise manner in accordance with the following paper:

[Dressing as a Whole: Outfit Compatibility Learning Based on Node-wise Graph Neural Networks](https://dl.acm.org/doi/10.1145/3308558.3313444)

### Regulariazation by dropping **edge**

This is a simple but powerful method for regularizing GNNs. I think my model couldn't have achieved this score without DropEdge.

If you want to know details, see this:

[DropEdge: Towards Deep Graph Convolutional Networks on Node Classification](https://iclr.cc/virtual_2020/poster_Hkx1qkrKPr.html)

<br>
I learned many things about GNNs through this competition.

Thank you the host and Kaggle team again for giving me the opportunity😃 