# Naive Bayes + Genetic Algorithms-> LB 0.0272 (Cleaned and reduced dataset included)

- **Author:** Guillermo Barbadillo
- **Date:** 2016-11-28T07:11:22.593Z
- **Topic ID:** 25871
- **URL:** https://www.kaggle.com/competitions/santander-product-recommendation/discussion/25871
---

Hi,  
I would like to share this reduced and cleaned version of the dataset for those who don't have a computer with much RAM memory.    
When loaded it only requires 500MB of RAM.  
I have leave only those users who bought something and the previous month for that user.    
I have also included the test set for making the submission process easier.

There is also a class for interfacing with the dataset that will make easier switching to other models more complex than Naive Bayes.

In the notebook I explore the use of Naive Bayes and I optimize the parameters for getting a score of 0.0272 in the LB (position 87 at that moment) ,which is quite good for such a simple method.  
The optimization has been done using genetic algorithms, and I took about 6 hours.

Thanks    
ironbar