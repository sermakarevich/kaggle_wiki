# #1 solution

- **Author:** idle_speculation
- **Date:** 2016-12-22T16:17:07.987Z
- **Topic ID:** 26835
- **URL:** https://www.kaggle.com/competitions/santander-product-recommendation/discussion/26835

**GitHub links found:**
- https://github.com/yaxinus/santander-product-recommendation-8th-place

---

This solution is an ensemble of 12 neural nets and 8 GBMs with several hundred features, so I'll try to stick to the highlights.  Please let me know if I inadvertently gloss over anything interesting.

 - **Features**

For the most part, these are similar to what people mentioned on the forums:  lags of products, time since presence of products, average of products, time since last purchase of products, etc.
 
Some features which I have not seen mentioned elsewhere were time since change and lags for a few non-product attributes: segmento, ind_actividad_cliente, cod_prov, canal_entrada, indrel_1mes, tiprel_1mes. 

Features which seemed to hurt individual submodels but made their way into the ensemble anyway were historical averages of products segmented by combinations of: canal_entrada, segmento, cod_prov.

 - **GBM Models**

These submodels are all similar to each other but slightly different from the popular approach on the forum.  They are 17-class multinomial models targeting the 16 most popular product additions.  The remaining 17th class indicates either no additions or an addition of one of the eight remaining products.  

As described elsewhere, multiple product additions are handled by adding duplicate rows with different targets.  These duplicate rows are weighted by the reciprocal of the number of added products.  

Adding the 17th "no addition" class expands the amount of training data substantially.  The largest submodel covers Jun-15 to May-16 and weighs in around 10 million rows.  LightGBM is key to building these models in an expeditious manner.

Differences between submodels are primarily due to training on different time frames and using varying combinations of features.

 - **NN Models**

Rather than target the addition of a product, these submodels target presence of product in a given month.  They are ambivalent whether the product is new or whether the customer has carried the product all along.

These models are multi-target rather than multinomial.  They target a length 16 vector of the more more popular products and are trained on all customers regardless of whether they added a product.

The structure of all the nets is the same.  They have an input layer, two hidden layers of 512 nodes, and the 16 node output layer.  The largest training set here is also around 10 million rows but Keras made these nets easy to set up and relatively quick to build.

Differences between these models are again on time frames and features as well as multiple runs with different seeds.

 - **Post Processing**

Where applicable, each submodel is scored once as Jun-16, once as Jun-15, and once as Dec-15.  By "score as" I mean that fecha_dato is incorporated into the models by converting it to numeric, 1 to 18.  Modifying fecha_dato on the test set causes us to "score as" a different month.

Generally speaking, the Jun-16 scores for each submodel are retained with the exception of the reca score, which is replaced by the Jun-15 score, and the cco score, which is replaced by the Dec-15 score.

Submodel scores are set to zero when the customer had a product in the previous month.  The individual product scores are then baselined to level of public leaderboard.  This is accomplished by multiplying by the ratio of the average product score to the value obtained on the public leaderboard by submitting only that product.

The final ensemble is a weighted average of the submodels with weights obtained from leaderboard feedback.


----------
Thanks for reading and thanks to Santander and Kaggle for making this competition happen.