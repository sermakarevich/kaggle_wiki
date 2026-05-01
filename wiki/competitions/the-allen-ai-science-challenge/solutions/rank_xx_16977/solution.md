# A Information Retrieval based method to get a score of 0.36

- **Author:** Junwei Pan
- **Date:** 2015-10-13T05:46:59.680Z
- **Topic ID:** 16977
- **URL:** https://www.kaggle.com/competitions/the-allen-ai-science-challenge/discussion/16977

**GitHub links found:**
- https://github.com/kemaswill/Allen_AI_Science_Challenge_JunweiPan

---

Inspired by the Lucene Wikipedia baseline, I have also build a local search engine based on Lucene using the wikipedia data, and get the score **0.36** on validation dataset. Here are the details, please feel free to comment.


  1. Get the wikipedia page data. Besides the training data provided by the ADMIN, we need some external dataset to build our model. For me, I get some wikipedia page text using the keywords listed in the ck12.org website. The keywords can be generated using [this script][1]. After I get the keywords, I get the wikipedia page text using [this script][2].

  2. Build a local Lucene search engine which indexes the wikipedia page data. The index is built using [IndexFiles.java][3].For each question, I search it using Lucene, and get the top N most relevant document. Then I calculate the word count for each choice(each choice is split to a list of words, and the word count for the choice is the sum of word count over all words in this choice). The choice that get the highest word count is the predicted answer.


  [1]: https://github.com/kemaswill/Allen_AI_Science_Challenge_JunweiPan/blob/master/scrape.py
  [2]: https://github.com/kemaswill/Allen_AI_Science_Challenge_JunweiPan/blob/master/get_wikipedia_data.py
  [3]: https://github.com/kemaswill/Allen_AI_Science_Challenge_JunweiPan/blob/master/IndexFiles.java