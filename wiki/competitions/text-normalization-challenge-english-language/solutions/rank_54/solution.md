# Seq2Seq Solution (54th Place)

- **Author:** SVJ24
- **Date:** 2017-11-22T11:02:47.997Z
- **Topic ID:** 44019
- **URL:** https://www.kaggle.com/competitions/text-normalization-challenge-english-language/discussion/44019
---

Our approach is as follows:

Rather than using the provided class variable we created our own regex based categorization. The idea being several classes are quite similar to each other and same ses2seq model can learn the patters available in them, for example ordinal and cardinal are not very different and the underlying patterns can be easily learnt by a single model. Here the the categories and the corresponding normalization strategies and accuracy scores:

Numerical: we captured all the tokens which either matched the following regex "[A-Za-z0-9]\.[a-z]" or contained digits in them. So we had most of the dates, ordinal, cardinal, money, time, digit, telephone and fraction in this category. We trained a character level 3 layer BLSTM encode decoder model to map all the before tokens to after tokens in this category. Our local CV accuracy for this category was 99.2%

Letters: All tokens not in numeric, all caps, not containing "AEIOUY" but containing only alphabets or "." or space belong to this category. We trained a character level 3 layer BLSTM encode decoder model to map all the before tokens to after tokens in this category. Our local CV accuracy for this category was 98.42%

Punctuation: All the token with class as "PUNCT" were put in this category except "-" and ":". The normalization strategy was to make after same as before token. The accuracy for this category was 100%

Clean words: I used two text corpus in nltk library, brown corpus and stanford treebank to get a set of 50K clean words. We removed ("i", "-", ":" and no) from this corpus because these tokens have multiple meaning so we wanted to handle those tokens with a model. All tokens which were part of this set were put in the clean category. The normalization strategy was to simply use the before token itself as after. The local CV accuracy was 99.94%

Electronic: to make electronic category we used the following regex: "[A-Za-z]\.[a-z]+"
we didn't use a model to normalize this category, rather just used a rule based method. The accuracy was 79.23%

Proper nouns:  we used the following regex to categorize proper nouns: "[A-Z][a-z]+"
The idea is to let model decide how to interpret a token like "Abc" as "Abc" or "a b c" or "Abcdef"
Our seq2seq model gave 99.41 % accuracy in this category

Rest: All tokens which do not fall in any other categories falls under this category. We trained another seq2seq model for this category and got 99.21% accuracy.

All tokens were appended with previous two tokens and the next to tokens for the seq2seq models. To keep size manageable I restricted the final character sequence size to 10 + len(before token) + 10. 

We started the competition late and basically devoted 5-6 days only to develop the approach and train the models but saw that with more epochs the accuracy continued to increase, so probably we should have spend more time on this one.

 Our key learning here were training on similar tokens speeds up the training compared to handling all tokens at one go. 

This was my first competition were I used the seq2seq model and thoroughly enjoyed creating the entire pipeline and the models. Hope this approach will help others get started with this type of challenge.

Regards