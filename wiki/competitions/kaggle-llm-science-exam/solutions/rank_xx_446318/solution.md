# Top 100 Solution - Fast RAPIDS TF-IDF RAG - 2xT4 GPU Acceleration!

- **Author:** Chris Deotte
- **Date:** 2023-10-11T06:38:29.200Z
- **Topic ID:** 446318
- **URL:** https://www.kaggle.com/competitions/kaggle-llm-science-exam/discussion/446318

**GitHub links found:**
- https://github.com/huggingface/transformers

---

Awesome competition! Thanks everyone for sharing many wonderful discussions and notebooks. This competition was so much fun. I'm ready for another LLM QA comp already!

# RAG Ensemble
Early in the competition, I jumped into gold using a single DeBERTa-v3-large (trained on my 60k dataset [here][1]) and ensemble multiple RAG pipelines. Each RAG pipeline extracts context. Then we infer each `context + question + choices` with DeBERTa-v3-large. And finally ensemble the sets of logits and make predictions:

![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Sep-2023/rag-ensemble2.png)

# GPU Speed Up
I was surprised to discover that each new RAG pipeline I added above improved my CV and LB more than adding additional DeBERTa. Therefore I focused on accelerating the speed of RAG pipeline + DeBERTa inference (with the goal of ensemble in mind). I created lots of diverse RAG pipelines and I accelerated RAG with:

* Use **GPU** for Faiss
* Use **GPU** for TF-IDF with **RAPIDS**
* Use **GPU** (and fp16 on 2xT4) for Sentence Transformers

Regarding DeBERTa, with 2xT4 GPU I was able to infer DeBERTa **4x faster** than using 1xP100 GPU. This was accomplished using 

* `from torch.cuda.amp import autocast` (Note fp16 only speeds up T4 not P100 GPU) for 2x speed
* `import threading` where we infer half the test samples on each T4 GPU for 2x speed

# Example Notebook
Example notebook with GPU Speed Up is [here][2]. Submit notebook single model takes only **30 minutes** and achieves **LB 0.900**!
**UPDATE:** After competition ended, I learned about the TF-IDF parameter `sublinear_tf=True` ([here][6] and [here][7]). This boost CV and LB by an amazing `+0.010` WOW! I updated notebook version 2 with this parameter.

# Diverse RAGs
The goal of RAG is to search Wikipedia and find text context. My final ensemble used the following diverse RAGs:

* Find top 5 articles out of 6M Wikipedia using title, key words, first paragraph. Then extract top 20 sentences.
* Find top 5 sections out of 128k STEM Wikipedia. Then extract top 20 sentences
* Find top 5 chunks out of 12M Wikipedia 512 token chunks. Then extract 20 sentences
* Use Question plus Choices to search Wikipedia.
* Use Question without Choices to search Wikipedia
* Use Choices without Questions to search Wikipedia
* Find top 5 sections out of 271k Wikipedia STEM using **RAPIDs TF-IDF**. Then use paragraphs
* Find top 5 sections out of 271k Wikipedia STEM using Sentence Transformers. Then use paragraphs.

# Memory Error
Unfortunately I could only ensemble 7 of my dozens of RAG pipelines before receiving OOM errors. This ensemble submit took only 6 hours to infer 7x Wikipedia RAG and 7x three DeBERTa. If I could solve the OOM errors then I could infer more RAG + DeBERTa pipelines in the remaining 3 hours and boost CV and LB. (In retrospect, perhaps I should have focused on improved RAG quality over RAG quantity).

# Question Drop Out Augmentation
My best DeBERTa-v3-large was trained on my 60k dataset and used **Question Drop Out Augmentation**. During training, samples typically use `Question + 5 Choices` to locate `context`. Then the DeBERTa is trained with `context + question + 5 choices`. The idea of **Question Drop Out Augmentation** is that randomly 50%, we only use `5 Choices` to locate `context`. And the DeBERTa is trained with `context + 5 choices` without seeing the question.

Using **Question Drop Out Augmentation** achieved my best `MAP@3` loss for 200 train sample of `0.470`. This single model achieved `LB 0.904` in notebook [here][2].

# Choice Permute TTA
Another interesting technique that I observed was **Choice Permute TTA**. When extracting context we can concatenate `question + choice A, B, C, D, E`. Using sentence transformers, this gets context. If we use concatenate `question + choice E, B, A, C, D` where we randomly permute the choices, then sentence transformer extracts different context. If we infer both context with DeBERTa and ensemble the two sets of logits, we observe a boost in CV LB!

# Another 1.6x Speed Up Trick!
We can achieve another 1.6x Speed Up for a total of **7x speed up** when comparing 2xT4 vs. 1xP100 using **Drop 2 Wrong Choice**. After we infer a few DeBERTa, we can use the result to determine the 2 wrong choices for each test question. Then we can infer only the 3 best choices for a `5/3 = 1.6x` speed up. (i.e. we only generate and infer tokens for top 3 choices). We set the prediction for unused choice 4 and 5 as the same logit as choice 3. Then we have 5 logits and we can ensemble this with our previous inference.

# My 60k, 40k, and 99k Datasets!
Thank you Kagglers for sharing so many wonderful train datasets. To train OpenBook QA DeBERTa-v3-large, I added context to every public dataset and then published the resultant data with context column added in my three Kaggle datasets. Discussions [here][3], [here][4], and [here][5]. I trained many DeBERTa-v3-large models using all sorts of combinations of these three datasets in search for the best train procedure and data! However the success of my final solution was a result of having many diverse RAG pipelines and not because of having many (or a great) DeBERTa-v3-large.

[1]: https://www.kaggle.com/datasets/cdeotte/60k-data-with-context-v2
[2]: https://www.kaggle.com/code/cdeotte/rapids-tf-idf-lb-0-900
[3]: https://www.kaggle.com/competitions/kaggle-llm-science-exam/discussion/436383
[4]: https://www.kaggle.com/competitions/kaggle-llm-science-exam/discussion/440908
[5]: https://www.kaggle.com/competitions/kaggle-llm-science-exam/discussion/444202
[6]: https://www.kaggle.com/competitions/kaggle-llm-science-exam/discussion/446558
[7]: https://www.kaggle.com/competitions/kaggle-llm-science-exam/discussion/446693