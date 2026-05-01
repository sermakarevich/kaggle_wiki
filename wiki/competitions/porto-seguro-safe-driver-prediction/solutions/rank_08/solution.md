# Taylor-made NN for 0.285 PLB (part of solution of 8º)

- **Author:** Guillermo Barbadillo
- **Date:** 2017-11-30T07:56:00.147Z
- **Topic ID:** 44601
- **URL:** https://www.kaggle.com/competitions/porto-seguro-safe-driver-prediction/discussion/44601
---

Once that the competition has ended I wanted to share with you one of the parts of our ensemble. In fact it was the model with higher score of the ensemble, so it was funny to read in the forum that neural networks did not worked well in this competition ;)

## Neural Network model
I use the library Keras for building and training the NN. The architecture is the following.

![ ](https://i.imgur.com/T3SsyPD.png  "NN architecture")

The input is divided in 3 parts: reg, car and ind. Moreover each part is divided between categorical and numerical input. For each different input the network learns an encoding, and those encodings are combined later to produce the prediction. 

**The idea is that instead of working on feature engineering (which I'm not good at it) leave the network learn the best encoding for the input features.**

The dataset was small so I could run careful optimization of the parameters of the network:  

* Number of units on each layer/embedding
* dropout
* regularization
* lr
* ....

### Training strategy
I used simple KFold for cross-validation with 5 folds. For making the submission I trained with up to 20 different seeds, and averaged the predictions on the test set. That makes a total of 100 averaged models.

Also I observed that the model was very prone to overfitting, in fact it usually reached the best score on epoch 0 or 1. So instead of using the whole dataset on each epoch I trained with smaller portions and that allowed to find a better stop point of the training. 

I used oversampling of positive samples with a ratio of 25.


### More details about the architecture
* Tanh activation was used on the embedding, relu on the classifier and sigmoid on the output
* Dropout was applied only to the classifier, not the embedding
* Regularization l1 and l2 were applied to the embedding
* Number of units and layers is the following:

'encoding_conf': {
        'reg_categorical': 3.0, 
        'car_categorical': 1, 
        'ind_categorical': 50.0, 
        'ind': 70.0, 
        'car': 35.0, 
        'reg': 34.0}, 
    'n_layers': 1, 
    'n_units_per_layer': 90.0, 

### Notebook with the code
https://www.kaggle.com/ironbar/taylor-made-nn-for-0-285-plb-part-of-8/

----------


Feel free to ask details.

Thanks to MSChuan for being such a good team mate. 