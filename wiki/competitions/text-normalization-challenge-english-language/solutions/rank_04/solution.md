# 4th place solution

- **Author:** alijs
- **Date:** 2017-11-21T20:52:02.137Z
- **Topic ID:** 43963
- **URL:** https://www.kaggle.com/competitions/text-normalization-challenge-english-language/discussion/43963
---

First, congratulations to the top 3 teams!

Finishing 4th probably is not the best thing what could happen. But... not the worst either. And competition itself was interesting, not a typical machine learning competition. Thanks to organizers!

I started to look at this competition only week before the end, so I didn't have much time to build something big and complicated. 

My solution is very simple and basically consists of 3 text processing layers - each with different approach and tasks.

**1. layer** - statistical approach. I collected statistics from training data about possible transformations for each word, taking into account also it's preceding and following words. And I calculated "confidence" level for each such transformation (depending on how much other alternatives were possible, what were counts of examples for each alternative, etc).
If statistical model was "confident enough" about needed transformation I used it. This layer mostly handled plain texts and common transformations like "dr" to "doctor" etc.

**2. layer** - pattern based approach. Or, simply speaking, regular expressions.
This layer handled data with known format - dates, times, numbers, phones, URLs.

**3. layer** - ML approach. I used several LightGBM models for deciding on ambiguous cases, where 1st layer was not confident enough about solution and also 2nd layer couldn't help.
This layer mostly made binary decisions between alternatives from 1.st layer, like whether "x" transforms to "x" or "by" and whether "-" is "-" or "to", etc.

Lack of time was the biggest problem for me - now I see that I've missed some trivial cases (which could be captured better if I had spent more time to analyze data). Like that 4 digits could actually be a number not a year and so on.

For time economy I also used too simple local validation and took some decisions based on public LB (which was only 1% of data!). But - real programmers test in production and real data scientists validate on test data ;)
