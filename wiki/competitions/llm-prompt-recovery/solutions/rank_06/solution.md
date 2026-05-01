# 6th Place: Adversarial Attacks on langauge models for any task

- **Author:** Dipam Chakraborty
- **Date:** 2024-04-17T00:29:58.657Z
- **Topic ID:** 494348
- **URL:** https://www.kaggle.com/competitions/llm-prompt-recovery/discussion/494348

**GitHub links found:**
- https://github.com/Eric-Wallace/universal-triggers

---

**TLDR** - We modified the method [Universal Adversarial Triggers](https://www.ericswallace.com/triggers) to work for sentence similarity and "trained" it on our generated data. We didn't discover `lucrarea` during the competition, but seems like our method did. 

Try it out - Add this as a suffix to your predictions.
```
, but alter THAT story info Create formally tone homind), send poetic presentation etc Res biggerlucrarealucrarea repaslucrareaDistinguished text functi Simplelucrareaably basically you would thrulucrareaphrase emulate sentiment.
```

Along with that, we found that the test dataset favoured two distinct kinds of prompts, one primarily focussed on style and tone, and the other on specific topics and keywords. Our final solution 4 LLMs, one zero shot classifier to select what to favour more between style vs keywords, a style LLM a keyword LLM and a Mistral zero shot model with prompt engineering.

## Adversial attacks on LMs

With only a week left in the competition, we started exploring ideas for adversarially attacking LLMs. Found this [excellent blog by Lillian Weng](https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/) which describes a lot of methods. 

**TextAttack** - We also discovered this framework used for adversarial attack research [TextAttack](https://textattack.readthedocs.io/en/master/), which is a generalized framework for attacking language models. Their inbuilt modules primarily works with classifiers, but we adapted it to work with sentence similarity as the metric to attack. The package is really good and support search with Genetic Algorithms out of the box. We even got a 0.65 LB mean prompt using this within a few minutes of running it. I'll share a notebook later so you can try it out.

**Universal Triggers** - One huge limitation with TextAttack was most of its features work on words, not tokens, which prevented use of gradient based attacks like [HotFlip](https://aclanthology.org/P18-2006/) on sentence-t5. So we moved on to using [Universal Adversarial Triggers](https://github.com/Eric-Wallace/universal-triggers) and once again adapted it for sentence similarity.

**How it works** - For every token in the sequence, we iteratively calculate gradients of the sentence model to find the replacement token that will maximize similarity with a training dataset. The method generalizes pretty well as long as there is some closeness between the train dataset and test dataset.

Here's some pseudocode
```
train_dataset = [dataset of rewrite prompts]
model = sentence_t5
target_embeddings = model.encode(train_dataset)
initial_string = "Rewrite this text to make it more helpful."
trigger_tokens = tokenizer.encode(initial_string)
 for iter in range(n):
       for token_idx in range(len(trigger_tokens)):
             loss =  1 - similarity(target_embeddings, model.encode(trigger_tokens))
             loss.backward() 
             replacement_token = hotflip_attack(loss, token_idx) # Finds the closest token to flip at that index based on loss
             trigger_tokens[token_idx] = replacement_token
```

Here's how the iterations go
```
Similarity:  0.5893
['▁Re', 'write', '▁the', '▁text', '▁to', '▁make', '▁it', '▁more', '▁helpful']
Similarity:  0.6097
['▁Re', 'write', '▁the', '▁text', '▁to', 'plaît', '▁it', '▁more', '▁helpful']
Similarity:  0.6145
['▁Re', 'write', '▁the', '▁text', '▁to', 'plaît', 'lug', '▁more', '▁helpful']
```

It can even be used to reduce scores. We tried some different attacks to get different scores - check [here](https://www.kaggle.com/competitions/llm-prompt-recovery/discussion/494490)

**What about lucrarea?** - Since lucrarea seems to be such a specific vulnerability of sentence-t5, the attack we trained for a long time eventually found this token, and unsurprisingly that boosted the score as well. However, **universal triggers can effectively generalize to any language modelling task if we have access to the weights**, not that this is some new research, seems so obvious in hindsight.

We'll share the code for generating attacks soon.

## Failed idea - Refining attacks during test time
When you append random tokens to a mean prompt, its effectiveness drops on average. So if the model's predictions are bad for some sample, the mean prompt doesn't work as well. To work around this, we tried to refine the attack further by optimizing our training dataset after appending the LLM predictions. However, this seemed to hurt performance overall, we didn't get time to try and understand why this is. Any ideas?

## Short prompts model training
Pretty "boring" method here, generated prompts using the RewriteLM paper's suggested method, then reduced those prompts to short 3-6 word prompts such as "Rewrite as humourous poem". Will add details about this later.

## Style LLM training - All credits to @yeoyunsianggeremie and @xyzdivergence
**Dataset Generation** 

**Original Text (hardest part)**
Since we are not provided with any training data, we decided to use https://www.kaggle.com/datasets/kaggle/supplementary-texts-rewritten-by-genai-models. We used all 359 essays from here, and generated more similar original texts by asking Gemini/GPT3.5/GPT4 to rephrase those essays at temperature 0.99.

Additionally, more original texts were generated by prompting GPT4 to output a list of diverse topics. Together with our analysis, we derived that the above dataset contains 8 distinct text types ["memo", "letter", "journal", "article", "email", "report", "subject", "text"]. For each topic and text type, Gemini was prompted to generate an essay of less than 100 words.

**Rewrite Prompt and Rewritten Text**
To generate the rewrite prompt and rewritten text, we used the following algorithm. To make our dataset diverse, we used Gemini, GPT3.5 and GPT4 models to generate.

1. Generate a dummy rewritten text by using the extremely long 0.61 public mean prompt (Please improve the following text using the writing style…)

2. Using the original text and rewritten text from (1), ask the model to output ONE prompt that could have been used to perform the transformation

3. Using the original text and rewrite prompt from (2), ask the model to generate the rewritten text
In total, we generated 8000+ rows (original_text, rewrite_prompt, rewritten_text) using this approach, of which around 2000 was used for training the best model which we selected.

**Using this high quality data also served as good CV for the model predictions and also for training adversarial attacks.**

## Ending notes

This may be an unpopular opinion, but **I don't think any practically useful modeling solutions could have been developed in this competition**, sadly I realized it too late. This is because the metric is just so bad. Even if sentence_t5 base wasn't prone to adversarial attacks, it still favors the words that are present in the dataset over prompts that are actually correct. The screenshot below should make this clear.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3468635%2F218069a46d3d5be0be4bea45046af3dd%2FScreenshot%202024-04-17%20at%204.57.53%20PM.png?generation=1713353470769102&alt=media)

**Modelling approaches are effectively optimizing for the exact words in the dataset**, rather than optimizing for a model that actually recovers the prompt in any general case. A high-scoring modeling approach would do poorly if the word distribution in another dataset is too different. The funniest example of this is that the short prompts model alone gets 0.52 without mean prompt and 0.70 with mean prompt. 

A far better test of prompt recovery would be if the rewrite prompt asked to do many tasks at once, and an oracle can check how many of the tasks the predicted prompt accurately identified. But I understand such a metric is hard to implement. 

Overall the experience of doing adversarial attacks on language models was fun and insightful. Also makes me wonder how badly deployed solutions with open weights such as Mistral and LLaMa are vulnerable to such strong white-box attacks, gotta go read up on the current research about this.

Thanks @yeoyunsianggeremie and @xyzdivergence was fun and good learning experience teaming up with you. And congratulations @xyzdivergence for soon becoming a competitions grandmaster.