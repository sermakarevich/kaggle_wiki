# 20th partial solution : MASKRCNN

- **Author:** atom1231
- **Date:** 2018-11-02T15:25:07.587Z
- **Topic ID:** 70370
- **URL:** https://www.kaggle.com/competitions/rsna-pneumonia-detection-challenge/discussion/70370

**GitHub links found:**
- https://github.com/matterport/Mask_RCNN

---

I would like to share some works about MASKRCNN.

The based model from
https://github.com/matterport/Mask_RCNN

Since I only have about one week to finetune the network before the due date,
the parameters may not be optimized.

The classifier of MASKRCNN  performs badly , so I use **retinanet model** as classifier

(Thanks for my teammate [andrewwang][1] )

Final result : Stage1 score 0.236 / Stage2 score 0.217

**Hyperparameter Setting**

    class DetectorConfig(Config):
        """Configuration for training pneumonia detection on the RSNA pneumonia dataset.
        Overrides values in the base Config class.
        """
        # Give the configuration a recognizable name  
        NAME = 'pneumonia'
        
        # Train on 1 GPU and 8 images per GPU. We can put multiple images on each
        # GPU because the images are small. Batch size is 8 (GPUs * images/GPU).
        GPU_COUNT = 1
        IMAGES_PER_GPU = 8 #256:8 
        BACKBONE = 'resnet101'
        NUM_CLASSES = 2  # background + 1 pneumonia classes   
        IMAGE_MIN_DIM = 256
        IMAGE_MAX_DIM = 256
        RPN_ANCHOR_SCALES = (64, 128,192)
        RPN_NMS_THRESHOLD  = 0.9
        TRAIN_ROIS_PER_IMAGE = 16
        MAX_GT_INSTANCES = 3
        DETECTION_MAX_INSTANCES = 2 #ytt
        DETECTION_MIN_CONFIDENCE = 0.7
        DETECTION_NMS_THRESHOLD = 0.3
        STEPS_PER_EPOCH = 500 
        TRAIN_BN =True 

Set NMS threshold 0.9 boosts the lb score.


**Augmentation**

 - many kind of augmentation methods improve training loss , but **only
   horizontal flip helps LB score**.

**Model modification**

 - add scSE blocks  in resnet101 backbone

 - add dropout in resnet101 backbone

The changes reduce training loss but not much.


 **Training**

only positive samples (5659) used in training

Training on 5093 samples
,Validating on 566 samples


    LEARNING_RATE = 0.005
    
    model.train(dataset_train, dataset_val,
                 learning_rate=LEARNING_RATE*2,
                 epochs=1, #default 2
                 layers='heads',
                 augmentation=None)  ## no need to augment yet
    
    model.train(dataset_train, dataset_val,
                 learning_rate=LEARNING_RATE,
                 epochs=6,
                 layers='all',
                 augmentation=augmentation)  
                
    model.train(dataset_train, dataset_val,
                learning_rate=LEARNING_RATE/5,
                epochs=9,
                layers='all',
                augmentation=augmentation)
    model.train(dataset_train, dataset_val,
            #learning_rate=LEARNING_RATE/5,
            learning_rate=LEARNING_RATE/10,
            epochs=12,
            layers='all',
            augmentation=augmentation)


  [1]: https://www.kaggle.com/andrewwang7