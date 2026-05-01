# 15th Place (3DResnet Part)

- **Author:** Rob Mulla
- **Date:** 2020-06-30T02:02:11.490Z
- **Topic ID:** 162749
- **URL:** https://www.kaggle.com/competitions/trends-assessment-prediction/discussion/162749

**GitHub links found:**
- https://github.com/JihongJu/keras-resnet3d

---

Thanks to Kaggle and the host for putting on a really interesting competition. It was really great being on a super talented team with @cpmpml @philippsinger @ericfreeman and @fakeplastictrees - I learned a lot from them in such a short period of time and thankful that they teamed. Also congratulations to all the gold medal finishers, I'm really looking forward to reading your solutions!

## 3D (4D?) Resnet

My main contribution to our team was through building a 3D Resnet. I decided to use Keras and most of the architecture was built off [this code I found on github](https://github.com/JihongJu/keras-resnet3d/blob/master/resnet3d/resnet3d.py) I just had it modify it some to work with tf2.0. The models themselves did not fare well on the LB, but when blended with good tabular provided a good jump.

We initially had a 0.1589LB Tabular model -&gt; Blending 20/80 with 3D Resnet improved to 0.1587 LB  --&gt; Adding mixup augmentation improved to 0.1578 LB

I also converted all the fMRI and tabular data to [tfrecords] (https://www.tensorflow.org/tutorials/load_data/tfrecord) format to optimize loading from disk.

The main part of the model itself looked like this:
```
input = Input(shape=input_shape, name='fMRI')
# first conv
conv1 = conv_bn_relu3D(filters=64, kernel_size=(7, 7, 7),
                        strides=(2, 2, 2),
                        kernel_regularizer=l2(reg_factor)
                        )(input)
pool1 = MaxPooling3D(pool_size=(3, 3, 3),
                     strides=(2, 2, 2),
                     padding="same")(conv1)
# repeat blocks
block = pool1
filters = 64
for i, r in enumerate(repetitions):
    block = residual_block3d(block_fn, filters=filters,
                                kernel_regularizer=l2(reg_factor),
                                repetitions=r, is_first_layer=(i == 0)
                                )(block)
    filters *= 2
# last activation
block_output = bn_relu(block)
# average poll and classification
pool2 = AveragePooling3D()(block_output)
pool_dense = Dense(256*4*4, activation='sigmoid')(pool2)
flatten1 = Flatten()(pool_dense)
# Dense output
dense_out = Dense(units=num_outputs))(flatten1)
```

## Augmentations

## 4D Mixup
The biggest gain I made with this model was by adding a customized version of mixup for 4D. It was the same idea as mixup with images - I combined two random images and then made the target for this "new" brain as the weighted averages of the labels. I did this in the tensorflow dataset pipeline per batch. While it did slow down training a good bit (200seconds per epoch became 300 seconds per epoch) it improved CV and LB score by ~0.001 after blending.

The augmentation code was based off of @cdeotte 's notebook for 2d images [here](https://www.kaggle.com/cdeotte/cutmix-and-mixup-on-gpu-tpu): 

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F644036%2Ff05fcc9a899b7cd0efbe56523c17cb24%2F4dmixup.png?generation=1593481515794349&amp;alt=media)

```
def mixup4D(image, label, prob=1.0):
    """
    4D Mixup of fMRI images size (BATCH,53, 63, 52, 53)
    """
    imgs = []; labs = []
    for j in range(BATCH):
        P = tf.cast( tf.random.uniform([],0,1)&lt;=prob, tf.float32)
        k = tf.cast( tf.random.uniform([],0,BATCH),tf.int32)
        a = tf.random.uniform([],0,1)*P
        # MAKE MIXUP IMAGE
        img1 = image[j,]
        img2 = image[k,]
        label1 = label[j,]
        label2 = label[k,]
        imgs.append((1-a)*img1 + a*img2)
        # Average Labels
        labs.append((1-a)*label1 + a*label2)
    image2 = tf.reshape(tf.stack(imgs),(BATCH,53, 63, 52, 53))
    label2 = tf.reshape(tf.stack(labs),(BATCH,5))
    return image2,label2
```

### 4D Cutmix
After mixup worked so well I took a lot more time to get 4D cutmix working... but that didn't show any CV or LB improvements. I'm assuming I could've gotten it to work better if I had perfected the cube shape, but experimentation took too long to fully flesh out. I'm guessing with my implementation most of the time the cube consisted of area not within the mask region.

### Mirror Flip

```
def random_mirror_flip(image, label):
    imgs = []
    for j in range(AUG_BATCH):
        uniform_random = random_ops.random_uniform([], 0, 1.0)
        mirror_cond = math_ops.less(uniform_random, .5)
        result = control_flow_ops.cond(
            mirror_cond,
            lambda: flip_left_right(tf.reverse(image[j,], axis=[0, 2])),
            lambda: image[j,]
        )
        imgs.append(result)
    image2 = tf.reshape(tf.stack(imgs),(AUG_BATCH, 53, 63, 52, 53))
    return image2, label
```

I created a custom augmentation for mirror flip. After reading some literature it seemed like this was a common technique, but it didn't improve my CV or LB score. I think that since the left/right side of the brain has more meaning than MRI images of different organs - My intuition is that the mirror flip just made the model lose the knowledge of different brain regions.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F644036%2Fbb1f1e7d95f685db2a3cb7e17b6b52b8%2Fmirror_flips.png?generation=1593482089335977&amp;alt=media)

That's all. It's a bummer to miss out on gold but I am grateful to have learned so much in this competition.



