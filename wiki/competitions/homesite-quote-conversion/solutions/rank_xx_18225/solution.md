# Two Insights for 0.96852

- **Author:** yilisg
- **Date:** 2016-01-03T10:16:12.320Z
- **Topic ID:** 18225
- **URL:** https://www.kaggle.com/competitions/homesite-quote-conversion/discussion/18225
---

Spent hours exploring the dataset and engineering the features. Two insights that gave me the biggest jump in score (almost +100 places on the LB):

1. Simply changing all NAs to 0s turns out to be a bad strategy. The only two columns with NAs / blanks are PersonalField84 and PropertyField29. Specifically, PropertyField29 is mostly 0s (which means something and converting NAs to 0 will negate that information). Hence, it was much better to change all the NAs to -1 (consistent with the coding of missing data in other columns).
    
2. Counting and summing the number of NAs (-1) and 0s across each quote seem to help. This makes intuitive sense since if an applicant has left many fields blank (or uncodable), then he or she is probably less serious about taking / accepting the quote. There are other quote-level features through binning but those helps only marginally.

Of course there are many other things you can do with the features but these two made 80% of the difference for me and helped to push my best single xgboost model to 0.96852 on the LB.

Upvote if you find this helpful. Have fun :)