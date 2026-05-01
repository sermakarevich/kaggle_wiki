# Even quicker btb

- **Author:** Konrad Banachewicz
- **Date:** 2015-08-17T14:59:55.593Z
- **Topic ID:** 15973
- **URL:** https://www.kaggle.com/competitions/springleaf-marketing-response/discussion/15973
---

    require(readr)   
     xtest <- read_csv(file = "./data/test.csv")
     pred <- read_csv(file = "./submissions/sample_submission.csv")
     pred$target <- rank(xtest$VAR0089)/nrow(xtest)
     write_csv(pred, file = "./submissions/single_column_btb.csv")

enjoy LB of 0.64542 :-)