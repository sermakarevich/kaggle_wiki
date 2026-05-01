# How I improved my transformer from 0.53 to 0.48 with couple of lines of code

- **Author:** Vignesh Baskaran
- **Date:** 2021-06-17T05:28:07.370Z
- **Topic ID:** 246817
- **URL:** https://www.kaggle.com/competitions/commonlitreadabilityprize/discussion/246817
---

A week ago, I built my first ROBERTA finetuner and got a public LB of ~0.53. Later on I came across Maunish's notebook where he does almost the same things but he gets a public of ~0.47 which is a very significant difference. The notebooks are here:  
Maunish's finetuner notebook : https://www.kaggle.com/maunish/clrp-pytorch-roberta-finetune
Maunish's inference notebook: https://www.kaggle.com/maunish/clrp-pytorch-roberta-inference
My finetuner notebook: https://www.kaggle.com/vigneshbaskaran/commonlit-easy-transformer-finetuner
My inference notebook: https://www.kaggle.com/vigneshbaskaran/commonlit-easy-finetuner-inference

There were some minor changes that he does with his algorithm and I couldn't figure out which  components contributed to his improved performance. Therefore I designed a number of experiments in which I try to figure out the reason. To summarize our models:  
|      Component     |                      Maunish                      |            Vignesh            |   |
|:------------------:|:-------------------------------------------------:|:-----------------------------:|:-:|
|  Pretrained model  | Pretrained with additional data on top of ROBERTA |  Simple ROBERTA base from HF  |   |
|      Optimizer     |              AdamW with weight decay              |   AdamW with no weight decay  |   |
|      Scheduler     |                  Cosine Annealing                 |          No scheduler         |   |
| Model architecutre |       Last hidden state with attention head       | Pooler with no attention head |   |
|        Loss        |                      SQRT MSE                     |              MSE              |   |
|      Tokenizer     |                    max_len: 256                   |        max_len: default       |   |
|  train_valid_split |              Stratified KFold on bins             |          Simple KFold         |   |
|                    |                                                   |                               |   |

My major guesses  which could have contributed to his improved performance are:
1. Having a better pretrained model
2. Regressor on top of last hidden states instead of pooler output
3. Finally the scheduler

I decided to start by recreating Maunish's model and progressively replace each of his components with that of mine. I designed seven experiments which are described as follows:

![Experiment design](https://i.ibb.co/19N8K3q/Capture.png)

## Inference
With smaller set of training data, pretraining and regressor on top of last hidden states makes a lot of difference. But while training on the whole data it makes almost no difference. Then why couldn't I achieve the same performance as his model earlier but I could now? The only difference initially I was evaluating after every epoch and storing the best model, now I evaluate after every 10 iterations and store the best model. This made all the difference. Still I am not able to achieve his score of ~0.469 and I achieve only ~0.482 but its way better than my earlier score of 0.53. Anyways thanks to Maunish for making his code public. Unless he had made it public I wouldn't have learnt this.  

Here is a link to the notebook where I designed all the experiments: https://www.kaggle.com/vigneshbaskaran/commonlit-making-my-transformer-good-enough?scriptVersionId=65799039

Here is a link to the notebook where I describe in detail my entire journey of training transformers. This could be helpful to people getting started with transformers.: https://www.kaggle.com/vigneshbaskaran/commonlit-halftime-recap-of-my-transformer-journey?scriptVersionId=65930859

