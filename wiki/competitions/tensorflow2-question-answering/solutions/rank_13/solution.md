# Brief summary of 13th place solution (hide the pain Harold)

- **Author:** Dmytro Danevskyi
- **Date:** 2020-01-23T12:57:12.773Z
- **Topic ID:** 127350
- **URL:** https://www.kaggle.com/competitions/tensorflow2-question-answering/discussion/127350
---

At first, congrats to every team that scored higher than we did - since we finished on 13th place, that means all of you finished in the gold zone.

Our best solution consists of 4 bert-based models: 1 distilbert, 2 albert-large, and 1 bert-large WWM. 

@kashnitsky has trained our best single model that scored around 0.64 on the local dev set (we used official NQ dev set for validation). He used original bert-joint repo and added hacks described in the [paper](https://arxiv.org/abs/1909.05286). He also spent a lot of time trying to make ALBERT models work, but none of them (even xxlarge version) wasn't better than bert-large. 

@yaroshevskiy implemented his own version of bert-joint in pytorch, including all the pre and post processing stuff. His best model is based on ALBERT large pretrained on squad 2.0. Oleg also came up with a trick that one might call "window smoothing". The trick addressed bad predictions of start/end probabilities on the window edges. The idea is that for those start/end logits that are close to the edge of the window we use a linear combination of the current window logits and logits from the neighboring window. This improved the score by around 0.01-0.02.

I implemented my own pytorch model that is different from bert-joint in two aspects:
- Instead of working on arbitrary chunked texts, I work on top of long answer candidates
- start/end logits are predicted jointly by an attention-like layer, and the unrealistic start/end positions (like padding or question tokens) are filled with -inf

Implementation for the start/end module is the following:

```
class StartEndModule(nn.Module):

    def __init__(self, input_dim, hidden_dim):
        super().__init__()

        self.start = nn.Conv1d(input_dim, hidden_dim, kernel_size=1)
        self.end = nn.Conv1d(input_dim, hidden_dim, kernel_size=1)

    def forward(self, hidden, text_mask):

        start = self.start(hidden).unsqueeze(3)
        end = self.end(hidden).unsqueeze(2)

        logits = (start * end).sum(dim=1)
        triu_mask = torch.triu(logits, diagonal=1) == 0
        text_mask = ((text_mask.unsqueeze(2) * text_mask.unsqueeze(1)) &lt; 0.5)
        mask = text_mask | triu_mask
        mask[:, 0, 0] = False
        logits.masked_fill_(mask, float("-inf"))

        return logits, mask.float()
```

Thus, logits is a square matrix where each entry is a score for a particular start/end pair. In order to find the best-scoring span, one just needs to compute an argmax over those scores.

I also applied [SWA](https://arxiv.org/abs/1803.05407) to both of my models and got a nice boost in score (around 0.015), while Oleg and Yury reported none to minor improvements from SWA).

In order to speedup inference, we used distilbert model for candidate prescoring. The idea is for all other models except for distilbert we ignore those windows/candidates that received low scores from the distilbert model.

In order to blend our models together, we used a lightgbm boosting tree. For each candidate, we collect the corresponding scores from all the models as well as some meta-features (such as answer length or relative position of this candidate in the document) and the target is to predict if this candidate contains an answer. 

Our best blend achieved around 0.67 on the local dev set and 0.68 on the LB.