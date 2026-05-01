# Beat with RandomForest :) [0.73762]

- **Author:** Alessandro Mariani
- **Date:** 2015-08-16T13:24:28.413Z
- **Topic ID:** 15965
- **URL:** https://www.kaggle.com/competitions/springleaf-marketing-response/discussion/15965

**GitHub links found:**
- https://github.com/alzmcr/springleaf

---

Since it's always an evergreen topic, I've attached a **simple** script to 

 - process the data (only a part of it) for the train and test sets
 - perform a very simple 3-fold cross validation
 - score on the test set and save to submission file

It uses pandas, numpy and sklearn!

To save some replies, if you're wondering what the following part of the [scripts does at the following lines][1], it basically remove columns that are all **constants**. Which I guess it's a big relief when dealing with almost 2000 columns, even though we are only talking of 54 columns :)

Memory-wise unfortunately is not the best scripts, we could convert all the features in 32bits to save some memory, I'm pretty sure that is not going to lose any precision. Other tricks can be implemented, but as I said... this is **simple** script! :)

This should create a submission with **.73726** on the public LB which is really close to score you'll get from the cross validation - yey!!

One last thing: don't forget that **AUC is a sort base score**, so if you're using probabilities instead of 0/1 outcomes you'll see a big boots in you score!

Repository can be downloaded and browsed at https://github.com/alzmcr/springleaf


Feedback and improvements welcome as usual! xD




  [1]: https://github.com/alzmcr/springleaf/blob/master/beat_withrf.py#L11