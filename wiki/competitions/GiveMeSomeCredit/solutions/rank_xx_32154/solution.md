# QDA Ensemble Model with .78 score - Code

- **Author:** Venkat
- **Date:** 2017-04-27T00:43:57.440Z
- **Topic ID:** 32154
- **URL:** https://www.kaggle.com/competitions/GiveMeSomeCredit/discussion/32154
---

# loading data
train <- read.csv("cs-training.csv")
View(train)
test <- read.csv("cs-test.csv", header = TRUE)
View(train)
View(test)

# understanding or checking data at high level
table(train$SeriousDlqin2yrs)
summary(is.na(train))
summary(is.na(test))
# income is empty in 29,731 rows in train data. 120,269 rows only got income
# income is empty in 20,103 rows in test data. 81,000 rows only got income.

# Logistic regression model building with income
glm.out <- glm(SeriousDlqin2yrs ~., family = binomial, data = train)
glm.probs <- predict(glm.out, test,type = "response")

summary(glm.out)
glm.pred <- rep(0,101503)
glm.pred[glm.probs>.5] = 1
table(glm.pred)

# decreasing threshold to see the pattern
glm.pred[glm.probs>=.5] = 1
table(glm.pred)
glm.pred[glm.probs>=.45] = 1
table(glm.pred)


# refining model based on summary. Building model without income.
glm.out.1 <- glm(SeriousDlqin2yrs ~ NumberOfTime30.59DaysPastDueNotWorse +DebtRatio 
               + NumberOfOpenCreditLinesAndLoans +NumberOfTimes90DaysLate 
               + NumberRealEstateLoansOrLines + NumberOfTime60.89DaysPastDueNotWorse
               , family = binomial, data = train)
glm.probs.1 <- predict(glm.out.1, test, type = "response")
glm.pred.1 <- rep(0,101503)
glm.pred.1[glm.probs.1 >.5] = 1
table(glm.pred.1)
# there is not much difference between above 2 models.

## checking the model on train data it self, 
glm.probs.train <- predict(glm.out, type = "response")
plm.pred.train <- rep(0,150000)
glm.pred.train[glm.probs.train > 0.5] = 1
glm.pred.train <- rep(0,150000)
rm(plm.pred.train)
glm.pred.train[glm.probs.train > 0.5] = 1
table(glm.pred.train)

# on the highleve, it looks like this model is not that stable...

## apply other models like lda, qda.
require(MASS)
lda.out  <- lda(SeriousDlqin2yrs ~ .-age, data = train)
lda.pred <- predict(lda.out, test)
table(lda.pred$class)

# this model is not predicting where income is null.

qda.out <- qda(SeriousDlqin2yrs ~ .-age, data=train)
qda.pred <- predict(qda.out, test)
names(qda.pred)
table(qda.pred$class)
# this model is not predicting where income is null.

## refined lda and qda. Building modesl with out monthly income 

lda.out.n <- lda(SeriousDlqin2yrs ~ NumberOfTime30.59DaysPastDueNotWorse +DebtRatio 
               + NumberOfOpenCreditLinesAndLoans +NumberOfTimes90DaysLate 
               + NumberRealEstateLoansOrLines + NumberOfTime60.89DaysPastDueNotWorse, 
               data = train)
lda.pred.n <- predict(lda.out.n, test)
table(lda.pred.n$class)

qda.out.n <- qda(SeriousDlqin2yrs ~ NumberOfTime30.59DaysPastDueNotWorse +DebtRatio 
                 + NumberOfOpenCreditLinesAndLoans +NumberOfTimes90DaysLate 
                 + NumberRealEstateLoansOrLines + NumberOfTime60.89DaysPastDueNotWorse, 
                 data = train)
qda.pred.n <- predict(qda.out.1, test)
table(qda.pred.n$class)

# checking the model on whole train data to measure performance
qda.pred.train.n <- predict(qda.out.n)
table(qda.pred.train.n$class)
table(train$SeriousDlqin2yrs)
table(train$SeriousDlqin2yrs, qda.pred.train.n$class)

## creating 2 parts of the data(with & without income)
train.sub.y <- subset(train, train$MonthlyIncome >= 0)
train.sub.n <- subset(train,is.na(train$MonthlyIncome))
test.sub.y <- subset(test, test$MonthlyIncome >=0)
test.sub.n <- subset(test, is.na(test$MonthlyIncome))

##applying 2 different methods on different parts of the training data.. 
qda.pred.train.sub.n <- predict(qda.out.n, train.sub.n)
qda.pred.train.sub.y <- predict(qda.out, train.sub.y)
table(qda.pred.train.sub.n$class)
table(train.sub.n$SeriousDlqin2yrs, qda.pred.train.sub.n$class)
table(train.sub.y$SeriousDlqin2yrs, qda.pred.train.sub.y$class)

##applying 2 different methods on different parts of the test data.. 
qda.pred.test.sub.n <- predict(qda.out.n, test.sub.n)
qda.pred.test.sub.y <- predict(qda.out, test.sub.y)
table(qda.pred.test.sub.y$class)
table(qda.pred.test.sub.n$class)

# compare these results with results from without income model on whole testdata
table(qda.pred.n$class)

## if we keep the train data delinquency ratio in mind, it looks like 
#    2 models on 2 parts looks better

submission.y <- data.frame(Id = test.sub.y$X, 
                           Probability =qda.pred.test.sub.y$posterior)
submission.n <- data.frame(Id = test.sub.n$X, 
                           Probability =qda.pred.test.sub.n$posterior)
submission <- as.data.frame(rbind(submission.y, submission.n))

write.csv(file = "submission.csv", submission)
