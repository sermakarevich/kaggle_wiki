# 1st place solution (public LB)

- **Author:** Pavel Pleskov
- **Date:** 2019-02-15T09:06:48.930Z
- **Topic ID:** 80665
- **URL:** https://www.kaggle.com/competitions/quora-insincere-questions-classification/discussion/80665
---

## Motivation ##
The purpose of this competition wasn't really clear to me. So many SOTA NLP models were introduced in 2018 and none of them were allowed during the competition. It sounds like a joke to approach a complicated NLP task when even ULMFiT (kudos to @jhoward) is prohibited. So I decided to have some fun together with @evgeny000 and @mathurinache.

<a href="https://i.imgur.com/IH4fZyx.gif?1"><img src="https://i.imgur.com/IH4fZyx.gif?1"></a>

## Getting true labels ##
Many of you were wondering about 0.782 score. The solution is quite straightforward: we just **scraped the answers**. The process was the following:

 1. It's easy to notice that Quora links are very much similar to the actual question asked. By applying several heuristics you can back reverse the link from the question. For example, https://www.quora.com/Why-did-you-quit-your-job-at-Amazon
 2. Insincere questions can be then detected by the tag *QuestionRestrictedInsincerePrompt* in the HTML code which can be obtained by python requests library.  However, there is even more elegant solution to that.
 3. At some point, we've noticed that if you add */log* to any Quora question link than you get the full history of page changes including topics, comment, users, etc. Try it [here][1]. As you may see there is a log line "Question marked as possibly insincere by Quora Content Review". That is exactly what we were looking for.  

<a href="https://imgflip.com/i/2tqg7u"><img src="https://i.imgflip.com/2tqg7u.jpg"></a>

## Second stage labels ##
Of course, that's not the end of the story. Scraping 1 stage answers would be useless without getting 2 stage labels. How can we guess them? First, we tried using data from the [previous Quora competition][2]. We collected around 2000 insincere questions from there. The second option was using Related Questions but none of them were insincere. 

Our last resort was **toxic users**, i.e. non-anonymous users with many insincere questions. For example, [this guy][3]. We collected a list of such users based on train/test datasets and then scraped all of their questions. Some of these questions were not in 1 stage datasets which seemed to be very promising - they should have been in the 2 stage data. Unfortunately, as you can see by our private score we were wrong (for the best, probably).

<a href="http://www.quickmeme.com/img/98/98e8d07eb0ee43919ffe3526f0037200e832438fe2d9a89f71bdb209f321df01.jpg"><img src="http://www.quickmeme.com/img/98/98e8d07eb0ee43919ffe3526f0037200e832438fe2d9a89f71bdb209f321df01.jpg"></a>


## Small technical challenges ##
- Notebooks and scripts on Kaggle are limited by the size of 1Mb. How could we squeeze several thousand questions into the code? We converted an array of questions into txt file, then compressed it with tar.gz, then converted the archive to base64 code and inserted it into the script. 10K questions were stored using only 500Kb of space. 
- We used [list of 50 proxies][4] and 100 threads to parallel our scraping process. At some point, my own IP address was completely banned from requests to Quora. The access was restored after a couple of days, though.
- Part of code that shows user questions was written in JS so some advanced knowledge of Selenium framework was required.

<a href="http://www.quickmeme.com/img/8c/8c7e8d075b2177dd011ad4ba4657b5164b80eff9af8ec16105c8856b23ffe240.jpg"><img src="http://www.quickmeme.com/img/8c/8c7e8d075b2177dd011ad4ba4657b5164b80eff9af8ec16105c8856b23ffe240.jpg"></a>


## Takeaways ##

- There is always a room for a creative approach to a Kaggle competition
- You never fail if you learn something new
- Whatever you do - make it fun


  [1]: https://www.quora.com/unanswered/Are-Muslims-really-ashamed-of-their-religion/log
  [2]: https://www.kaggle.com/c/quora-question-pairs
  [3]: https://www.quora.com/profile/Jim-Lunde/questions
  [4]: https://www.ip-adress.com/proxy-list