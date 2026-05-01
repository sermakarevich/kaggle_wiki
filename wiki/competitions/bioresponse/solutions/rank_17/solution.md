# 4 years later: lightGBM private LB 0.37759 (rank 17)

- **Author:** DDgg
- **Date:** 2016-12-16T07:34:34.347Z
- **Topic ID:** 26567
- **URL:** https://www.kaggle.com/competitions/bioresponse/discussion/26567

**GitHub links found:**
- https://github.com/Microsoft/LightGBM

---

Wow,  
so much has changed in four years, a single lightGBM run (**38 seconds**) on an old PC, no data pre-processing, no log transform, no normalization, no cross-validation with a single random 80/20 split, will transfer anybody to the top. 

The topic itself maybe important for general future use cases in the same domain,  
so here are the **lightGBM** settings, just a random training data 80/20 split and no parameter optimizations or grid runs to find optimal parameters. 

Problem: binary classification  
Data size: 1776 x 3751  
Algorithm: https://github.com/Microsoft/LightGBM    
Public LB: 0.44856 (rank 236)	
Private LB: 0.37759 (rank 17)  

Example output:  
[LightGBM] [Info] Iteration:2087, training logloss : 0.122767  
[LightGBM] [Info] Iteration:2087, training auc : 0.999540  
[LightGBM] [Info] Iteration:2087, valid_1 logloss : 0.432491  
[LightGBM] [Info] Iteration:2087, valid_1 auc : 0.886705  
[LightGBM] [Info] Early stopping at iteration 2087, the best iteration round is 1787  
[LightGBM] [Info]  37.803589 seconds elapsed, finished iteration 2087  
[LightGBM] [Info] Finished training  
  
  
----------

train.conf (configuration file for training) 

----------

    # task type, support train and predict
    task = train
    
    # boosting type, support gbdt for now, alias: boosting, boost
    # dart
    boosting_type = gbdt
    
    # application type, support following application
    # regression , regression task
    # binary , binary classification task
    # lambdarank , lambdarank task
    # alias: application, app
    objective = binary
    
    # eval metrics, support multi metric, delimite by ',' , support following metrics
    # l1 
    # l2 , default metric for regression
    # ndcg , default metric for lambdarank
    # auc 
    # binary_logloss , default metric for binary
    # binary_error
    metric = binary_logloss,auc
    
    # frequence for metric output
    metric_freq = 1
    
    # true if need output metric for training data, alias: tranining_metric, train_metric
    is_training_metric = true
    
    # number of bins for feature bucket, 255 is a recommend setting, it can save memories, and also has good accuracy. 
    max_bin = 10
    
    # training data
    # if exsting weight file, should name to "binary.train.weight"
    # alias: train_data, train
    data = train-80.csv
    
    # validation data, support multi validation data, separated by ','
    # if exsting weight file, should name to "binary.test.weight"
    # alias: valid, test, test_data, 
    valid_data = train-20.csv
    
    # number of trees(iterations), alias: num_tree, num_iteration, num_iterations, num_round, num_rounds
    num_trees = 5000
    
    # early_stopping_round
    early_stopping_round = 300
    
    # shrinkage rate , alias: shrinkage_rate
    learning_rate = 0.005
    
    # number of leaves for one tree, alias: num_leaf
    num_leaves = 100
    
    # type of tree learner, support following types:
    # serial , single machine version
    # feature , use feature parallel to train
    # data , use data parallel to train
    # voting , use voting based parallel to train
    # alias: tree
    tree_learner = serial
    
    # number of threads for multi-threading. One thread will use one CPU, defalut is setted to #cpu. 
    # num_threads = 8
    
    # feature sub-sample, will random select 80% feature to train on each iteration 
    # alias: sub_feature
    feature_fraction = 0.9
    
    # Support bagging (data sub-sample), will perform bagging every 5 iterations
    bagging_freq = 10
    
    # Bagging farction, will random select 80% data on bagging
    # alias: sub_row
    bagging_fraction = 0.9
    
    # minimal number data for one leaf, use this to deal with over-fit
    # alias : min_data_per_leaf, min_data
    min_data_in_leaf = 3
    
    # minimal sum hessians for one leaf, use this to deal with over-fit
    min_sum_hessian_in_leaf = 30.0
    
    # save memory and faster speed for sparse feature, alias: is_sparse
    is_enable_sparse = true
    
    # when data is bigger than memory size, set this to true. otherwise set false will have faster speed
    # alias: two_round_loading, two_round
    use_two_round_loading = false
    
    # true if need to save data to binary file and application will auto load data from binary file next time
    # alias: is_save_binary, save_binary
    is_save_binary_file = false
    
    # output model file
    output_model = LightGBM_model.txt
    
    # support continuous train from trained gbdt model
    # input_model= trained_model.txt
    
    # output prediction file for predict task
    # output_result= prediction.txt
    
    # support continuous train from initial score file
    # input_init_score= init_score.txt
    
    # number of machines in parallel training, alias: num_machine
    num_machines = 1
    
    # local listening port in parallel training, alias: local_port
    local_listen_port = 12400
    
    # machines list file for parallel training, alias: mlist
    machine_list_file = mlist.txt
    
----------
    
    
    
