# How to get to rank 39 with one line of code

- **Author:** btmd
- **Date:** 2015-11-10T18:31:31.287Z
- **Topic ID:** 17370
- **URL:** https://www.kaggle.com/competitions/the-winton-stock-market-challenge/discussion/17370
---

Provided, the train, test and submission file is already in the workspace, try the following:

sample_submission$Predicted<-as.numeric(replicate(60000,apply(train[,148:209],FUN=median,MARGIN=2)))

done.