# [ods.ai] Power Fist solution and data explanation (11th public -> 43rd private)

- **Author:** n01z3
- **Date:** 2018-10-19T22:32:31.673Z
- **Topic ID:** 69039
- **URL:** https://www.kaggle.com/competitions/tgs-salt-identification-challenge/discussion/69039

**GitHub links found:**
- https://github.com/google/ffn

---

# Problem statement and data exploration.  
The **first problem** of this competition is the fundamental leak between train-set and test-set (most likely between the public and private too). This can be understood by looking to puzzles. You could see that every puzzle contains train and test tiles. I don’t understand the reason for what. It could be easy to overcome by placing different locations in different parts of the dataset.  
The **second problem** is too small tiles. I understand that the whole dataset is not very big. But if you assemble a puzzle and predict it entirely, then the neural network starts working much better.  
![enter image description here][1]
![enter image description here][2]
The **third problem** is the target. About this already [wrote][3] Heng CherKeng. The idea is there is no filled masks. And the mask present only on boundaries salt-not salt. Because of this, when learning the neural network is going crazy, because as can be seen from the picture above, it perfectly detects salt in texture. But net have to zeroing the mask due to filling.  
![enter image description here][4]
We founded weird mask samples. They were predicted with high confidence, but they looked absolutely incomprehensible as to what the puzzles showed.  
The Z coordinate is mystery for us. 

# The solution part that is useful for production.  
In this part about techniques that will help develop a good solution for production, if one fix the problems that I described above.  
1. The Unet-like neural network with the Imagenet-like encoder performed best in this competition.  
2. se-resnext50 - the most optimal encoder in terms of accuracy / speed. Densenet161 / se-resnext101 is slightly more accurate, but slower.  
3. Lovasz loss with elu + 1 worked better than BCE, DICE and their combinations.  
4. 2x upscale images improves the result. It worked better than removing the max pooling from the encoder.  
5. SE-block / scSE-block in the decoder. Both work the same way.  
6. Aux output with additional target (mask / nomask). In many ways, this works because of bad target with zero masks.  
7. Cosine learning rate annealing with RMSprop. This not only improves final accuracy, but also speeds up learning.  
8. Pseudo Labeling. Significantly improved the final ensemble. Most likely, due to small dataset.  
![enter image description here][5]
Here is logs of 8folds se-resnext50.  

Because of the leak, I can’t be completely sure of the methods of working and not working, but most likely it didn’t work or had no significant effect:
1. FPN did not start
2. Hypercolumn showed a good gain during experiments with (legendary) resnet-34, but did not help on large nets.  

# Difference between 100th place and top10.  
If you implement all above techniques without tricks and just train the model, it seems that you able to get score around 865. All above is overfit or exploitation of puzzles.  
* Assembling puzzle. If you assemble a puzzle and put neural network predictions and markup from train, then first it will be a facepalm. But then you will realize that you can write over9000 heuristics and get the markup of parts of the test that neural networks cannot predict.  
* Find neighbors. Using perceptual loss, it’s possible to find neighbors for tiles outside of the puzzles.  
![enter image description here][6]
* Multicheckpoint TTA. Because of the leak, it is also impossible to design solid local validation. In some ways you even have to overfitting to the LB. And in order to neglect the effect of underfitting and overtraining of models, the technique with averaging the predictions of different checkpoints worked well here. We used an average of 15-21 checkpoints from 8 folds.  
* Small tricks, such as trash removal, if the sum of the pixels in the mask is less than 10 pixels.  

# Special thanks  
I want to thank [Heng CherKeng][7] and [Peter][8] for sharing their ideas. It was very useful for us.  
Thanks also to the my teammates ([Ilya][9] and [Miras][10]), you rock! It was fun!


  [1]: https://pp.userapi.com/c850432/v850432829/28902/Ys4gIFRhgaw.jpg
  [2]: https://pp.userapi.com/c850432/v850432829/288f9/PjY24jE0rak.jpg
  [3]: https://www.kaggle.com/c/tgs-salt-identification-challenge/discussion/68949
  [4]: https://pp.userapi.com/c850432/v850432829/28909/LutrUeBkCCM.jpg
  [5]: https://pp.userapi.com/c850432/v850432829/28912/vIpLkukho9M.jpg
  [6]: https://pp.userapi.com/c850432/v850432829/2891b/Xr14ZwIyleg.jpg
  [7]: https://www.kaggle.com/hengck23
  [8]: https://www.kaggle.com/pestipeti
  [9]: https://www.kaggle.com/ikibardin
  [10]: https://www.kaggle.com/amiras