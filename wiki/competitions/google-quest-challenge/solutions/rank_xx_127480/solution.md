# For You: External Stackexchange metadata and my approach

- **Author:** CoreyJamesLevinson
- **Date:** 2020-01-24T05:42:44.423Z
- **Topic ID:** 127480
- **URL:** https://www.kaggle.com/competitions/google-quest-challenge/discussion/127480
---

Hi all, I haven't been updating my models since basically the New Year and seeing the short amount of time left, I would like to give you access to some stuff that will probably help increase your score.

You can go ahead and use the stackexchange metadata that I acquired from Brian's post. This has the questioner's and answerer's number of upvotes, when they register, which is the accepted answer, etc. I found it improved the score a little bit. You can use it external dataset here: https://www.kaggle.com/returnofsputnik/get-stackexchange-archival-data I had to upload it as a kernel because I don't have enough GB left for my datasets.

Additionally, I will talk about some stuff I found. I found that:
- You can stride over the entire document and either pool the entire sequence in a minibatch, or what I was doing was have a weighted average of their predictions based on how many mask tokens you have
- RankGauss averaging models between folds is a lot better than just doing StandardScaling or voting
- I could not get `large` models to work better than `base` models. I did not see any improvements using `whole-word-masking`.
- There are improvements modeling title+question as one model and answer as a separate. I saw slight improvements using title+answer for answer predictions.
- I tried modeling as 90 binary outcomes instead of single regression, resulted in nearly the same score
- I tried modifying targets to weight the rankings more severely. For example, if majority of the class is `1` and the rest of the class is like `0.6, 0.7, 0.8`, then I would exponentiate by 10, effectively making those rare `0.6,0.7,0.8` like negative samples that have very different output far from `1` in the sigmoid. However this did not help at all, but it may help you..
- using [SPECIAL_TOKEN] between title and question helped instead of just using [SEP]
- normalizing the target didn't help
- quantiletransformer target didn't help
- minmaxtransformer target didn't help
- combing binary cross entropy loss with MSELoss didn't help
- using accumulation steps didn't help
- pooling the sequence output didn't improve just using the first token output for BERT

My current LB is just a single BERT that had 30 special tokens in front, one token to focus on each binary outcome, inspired by the 1st place in the previous NLP competition a few months ago. Maybe this can improve your score. The thing that I had spent weeks on was an ensemble between BERT and GPT2, which scored 0.381...

----------

Why am I posting this? Because I recognize I don't really have the energy to go balls to the wall with this competition. So I figure I will just release this metadata in an easy-to-use form which I _know_ will improve your score (you have to merge on the ids found in question_url, question_user_page, and answer_user_page).

I will probably train an XLNet and Roberta and then ensemble using that external data. But I just know that given how BERT+GPT2 ensemble cannot even beat my BERT single, I don't think ensemble will improve much, so I am fine giving this external data and information away.