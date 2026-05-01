# End-to-end workflow using MXnet (inception BN + VGG ensemble)

- **Author:** Terry
- **Date:** 2016-07-02T22:38:52.103Z
- **Topic ID:** 22017
- **URL:** https://www.kaggle.com/competitions/state-farm-distracted-driver-detection/discussion/22017

**GitHub links found:**
- https://github.com/dmlc/mxnet
- https://github.com/phunterlau/kaggle_statefarm

---

Acknowledgement:  Thanks to Tianqi, Bing, Terry and Hongliang for the code work. MXnet repo https://github.com/dmlc/mxnet please star and fork this great repo. Special thanks to ysfalo for his fine tune blog https://ysfalo.github.io/2016/04/01/mxnet%E4%B9%8Bfine-tune/ 

 **1. Github link https://github.com/phunterlau/kaggle_statefarm**

 **2. How to use**

a. Install mxnet by following the official instruction for compiling and installing python packages. Please install necessary CUDA packages before compiling. Please turn on the CUDA option, cuDNN option for fast training (cuDNN v5 is suggested), and the most important, OPENCV option for having ‘im2rec’ binary.


b. Run Inception-BN model

1) Go to inception directory, download the pretrained Inception BN model from dmlc.ml by executing `download.sh`. The pretrained model will appear in `model` directory.

2) Generate `.rec` format train-val dataset using `im2rec`: put the training dataset into `train` directory, edit `gen_rec_bin.sh` and replace `im2rec_path` variable to the location of  `im2rec` binary. Usually it is in the `bin` directory after compiling MXNet. Run gen_rec_bin.sh and generate 5 cross-validation datasets for 5 batches of training.


3) Train the model: run `run.cv_inception_bn.sh` to execute the model training on 5 cross-validation datasets. The code will save each epoch snapshot in `model` directory, and the `mean.bin` for each batch. Please save these snapshots and `mean.bin` for testing. Usually in the first couple of epochs, the training and validation accuracy can increase and reach almost 1.000 after some epochs. By default, this script asks for 30 epochs. Each epoch takes about 150 (Titan X) - 300+ (GTX 960) seconds depending on the video card, so usually 30 epochs for all 5 folds can take around 7 hours on a single decent card with less than 2GB memory. If you have multiple video cards, please use `--gpus` options to use multiple cards, and increase batch size if you want.


4) Inference: This is time consuming part because there are about 80k test images. In the inception directory, `run.test.sh` can load the model snapshots for each CV batch, run a center crop of test image, and produce the prediction in the directory, like `submission_test_batch_5_epoch_20.csv`. These output can be merged with other models, or be averaged for a single model submission. The single model inception-BN with the current setup can give 0.59 in the public LB.


c. Run VGG model.

1) Go to VGG directory, download the pretrained VGG models by executing `download.sh`

2) Generate `.rec` format train-val dataset like you have done for inception BN model. Please note that, VGG and Inception BN use different input size.

3) Train the model. Run `run.cv.sh` for run a 5 fold 15 epochs VGG model. You might notice `--finetune-lr-scale 5` parameter in the shell script, that is because we have experimented 5x learning rate can quickly produce some good results. Training time for each epoch is about 450 (Titan X) -1000 (GTX 960) seconds, and the total training time for a 5-fold run 15 epoch each can be around 10 hours.

4) Inference: it is similar as in Inception BN model. With the current setup, the single VGG model can give about 0.56 scores in the public LB.


Ensemble different model output: please go to `merge` directory, make two directories `vgg` and `inception`, put the two set of output to the corresponding directories, run `merge.py` and the output is ready to be submitted. The equal weight ensemble of an inception BN model with VGG can reproduce approximately 0.51 LB.


**3. How pretrain model works:**

In MXnet, we can load a model and keep training with new data. In this problem, we load models from large dataset and continue to train with state farm dataset, that requires that the new data has little impact to the first two layers of the convolutional network, so the network can keep the original weights for the first two CNN layers, and learn from the new dataset for the high level features. In inception model and vgg model’s symbol python file, one can find these convolutional layers having `attr={'lr_mult': '0.00'}` in the layer description. In VGG model, using average pooling instead of two fully connected layer before classifier, because the input size as 320*320 instead of 224*224  for the original VGG model.  


**4. What parameters can be experimented for improving the score**

a.  Data augment: train.py has multiple augment options, and one can experiment with mx.io.ImageRecordIter, for example, random rotation, random illumination, and other options. These options can improve the LB scores by generalizing the model. Please refer to MXnet document for how to use them.

b.  CV: this competition has very small dataset which gives large variance for models. Having multiple runs on multiple different split on train-val dataset can significantly reduce the variance. We provide 5-fold CV, and we have experiment 10-fold CV and other CV tries. Ensembling multiple CV choices can also help smoothing down the variance. Some one has asked if spliting by driver info can help, our experiment shows it is an dangerous choice and it may overfit to some unnecessary features.

c.  Learning rate change: usually pretrained model needs a large learning rate from new data for quickly converging, so in the train_model.py we have a fine tune learning rate scale parameter `--finetune-lr-scale` for tuning up. There are other parameters like `--lr-factor-epoch` for fine tune the parameters for different epochs.

d.  Crop in test set: in the vgg directory, one can also find `run.test_10crop.sh` for running a random crop for 10 times and  average on each test image. It can improve LB score from about 0.05 to 0.1, but it takes much longer time. One can modify and get some other crop methods, e.g. 3 crop etc.


