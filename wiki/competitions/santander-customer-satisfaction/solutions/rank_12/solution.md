# My 12th place simple solution

- **Author:** Antonio Navarro
- **Date:** 2016-05-08T18:37:31.090Z
- **Topic ID:** 20811
- **URL:** https://www.kaggle.com/competitions/santander-customer-satisfaction/discussion/20811
---

Hello, I would like to share one of my models that gets Rank 12, but I selected 2 other different submissions... :(

As the majority of us, I have learned a hard lesson about overfitting.

The solution has two parts: the first involves making a noise prediction and the second part involves making an ensemble of 24 partitions of the dataset in order to make undersampling without losing information.

**1. Noise prediction**

This dataset has some repeated instances **but** with both class label, so that instances are noise. What I made was extract that noisy instances from the complete dataset. After that, I splitted the resulting complete dataset in 5 partitions and I ran xgboost on each one. Then, I made a majority vote of the five resulting predictions for each noisy instance that I extrated at the begining. Finally, I inserted that instances with the real class label.

**2. Undersampling**

This dataset is highly unbalanced, so using the new dataset without noise, I made an undersampling as follows: first, I splitted the dataset in the instances which have class label 0 and the instances which have class label 1. Later, I splitted the instances with 0 class into number_of_class0/number_of_class1 partitions (24 partitions) and I joined each partition with the partition of instances of 1 class label made before. Finally, I ran xgboost on each new balanced partition and I made an average with the predictions of the 24 models.

This simple model gets 0.840336 in the public leader-board and 0.828114 in the private leader-board. If you want, you can check the code on my GitHub account.

Regards,

Antonio.