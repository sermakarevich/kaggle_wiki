# 3rd place - rule based system

- **Author:** Pavel Pleskov
- **Date:** 2017-11-22T16:01:07.893Z
- **Topic ID:** 44034
- **URL:** https://www.kaggle.com/competitions/text-normalization-challenge-russian-language/discussion/44034

**GitHub links found:**
- https://github.com/ppleskov/Text-Normalization-Challenge-Russian-Language

---

I used statistical approach proposed by @ZFTurbo at the beginning of the competition with the following upgrades:

 1. Looking for **5 word sequences** from the test set - 2 words before and 2 after
 2. Skipping **punctuation**, **dashes** and some **short words** with almost disambiguous values (i.e. "по","англ","ее" )
 3. Parsing **dates** in form "11 января 2017 года" or "02.10.15 г."
 4. Parsing **URLs** for "easy" cases
 5. Parsing **numbers** like "978-5-104935-25-2" and using *num2words* package for all other cases
 6. Using custom dictionary for **endings** like "$" or "км/ч" 
 7. Custom **transliteration** was my biggest pain. First I tried to use phonetic transliteration from *nltk.corpus.cmudict* package and map it directly to Russian (rupabet). But due to limitations of CMU dictionary (only 134,000 words) it did not work out well. Then I tried *transliterate* package as a base and scored around 15% accuracy on the train set. After adding 40+ rules manually on top of that I achieved 50% accuracy. Had to use some language expertise here :)

Code is here: https://github.com/ppleskov/Text-Normalization-Challenge-Russian-Language/blob/master/rus_base.ipynb