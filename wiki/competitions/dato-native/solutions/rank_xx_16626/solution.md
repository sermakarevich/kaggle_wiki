# Beat the Benchmark 0.90388 with simple model

- **Author:** David Shinn
- **Date:** 2015-09-23T03:32:10.007Z
- **Topic ID:** 16626
- **URL:** https://www.kaggle.com/competitions/dato-native/discussion/16626
---

In response [to this post][1] and to drum up a little more interest in this competition, I'm posting some starter code that performs decently (0.90388), needs quite a bit of work, leaves room for a lot of improvement, and it is a really basic model (just 7 features with RandomForest), showing that many competitors are ignoring some really basic features.  It runs under 8 minutes from start to finish on a modern Mac Book Pro (uses multiprocessing, so runs 8 processes in parallel).  Just in case you're wondering, I'm not a proponent of high performance btb code this close to competition end, but really, just 7 basic count features?

Enjoy!

My feature set:

    values['lines'] = text.count('\n')
    values['spaces'] = text.count(' ')
    values['tabs'] = text.count('\t')
    values['braces'] = text.count('{')
    values['brackets'] = text.count('[')
    values['words'] = len(re.split('\s+', text))
    values['length'] = len(text)


  [1]: https://www.kaggle.com/c/dato-native/forums/t/16623/this-competition-is-not-popular-at-all