# 2nd place solution

- **Author:** Limerobot
- **Date:** 2019-07-20T00:34:30.893Z
- **Topic ID:** 100661
- **URL:** https://www.kaggle.com/competitions/jigsaw-unintended-bias-in-toxicity-classification/discussion/100661

**GitHub links found:**
- https://github.com/huggingface/pytorch-transformers

---

Thank you to Jigsaw and Kaggle for hosting an interesting and enjoyable competition.
And congratulations to the winners and everyone who reached the finish line!

## Summary of my approach
- No text preprocessing
- BERT language model finetuning
- Models
- Loss
- Predicting toxic score
- Blending strategy

## BERT language model finetuning
I tried BERT language model finetuning on data from this competition. 
https://github.com/huggingface/pytorch-transformers/tree/xlnet/examples/lm_finetuning

Then I changed the values of segment_ids from [0] to [1] in the BERT finetuning stage.
`segment_ids = [1]*len(tokens) + padding`

## Models
Here's the list of my models.
- BERT-base-uncased, BERT-base-cased, BERT-large-uncased, BERT-large-cased
- OpenGPT, OpenGPT2-small, OpenGPT2-medium
- XLNet-large-cased
- Max length: 256

## Loss
```
identity_columns = [
   'male', 'female', 'homosexual_gay_or_lesbian', 'christian', 'jewish',
   'muslim', 'black', 'white', 'psychiatric_or_mental_illness']

subgroup_bool = (train_df[subgroups].fillna(0) &gt;=0.5).sum(axis=1) &gt; 0
positive_bool = train_df['target'] &gt;= 0.5

# Overall
weights = np.ones(len(train_df)) * 0.25

# Backgroud Positive and Subgroup Negative
weights[((~subgroup_bool) &amp; (positive_bool)) | ((subgroup_bool) &amp; (~positive_bool))] += 0.25

# Subgroup
weights[(subgroup_bool)] += 0.25
```

```
# toxic_logits size: (batch_size x 11)
# idnet_logits size: (batch_size x 9)
toxic_logits, ident_logits = model(input_ids, segment_ids, input_mask)
toxic_loss = (F.cross_entropy(toxic_logits, toxic_target, reduction='none') * weight).mean()
ident_loss = F.binary_cross_entropy_with_logits(ident_logits, ident_target)
loss = 0.75*toxic_loss + 0.25*ident_loss
```

### Predicting toxic score
I split the toxic score into 11 classes as below.
```
cls_vals = [1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.0]
for cls, v in enumerate(cls_vals):
    if target &gt;= v:
        target = cls
```
So the shape of toxic_logits is (batch x 11). And the score was calculated as follows.
```
toxic_logits = toxic_logits[0] # the probability distribution of 11 classes
y_pred = sum([p*v for p, v in zip(toxic_logits, cls_vals)])
```


## Blending strategy

Power 3.5 weighted sum
```
p = 3.5
bert-base-cased**p * 0.25 +
bert-base-uncased**p * 0.25 +
bert-large-cased**p * 1.0 +
bert-large-uncased**p * 1.0 + 
opengpt2**p * 1.0 +
opengpt2-medium**p * 2.0 +
openai-gpt**p *0.5 + 
xlnet-large**p *1.0
```

I referenced to the link below.
https://medium.com/data-design/reaching-the-depths-of-power-geometric-ensembling-when-targeting-the-auc-metric-2f356ea3250e


## XLNet

`tokens = tokens + ['&lt;sep&gt;'] + ['&lt;cls&gt;'] `
And I take the last time step hidden_state.