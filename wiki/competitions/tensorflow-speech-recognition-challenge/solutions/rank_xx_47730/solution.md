# Newbie solution. Best private score 0.90908.

- **Author:** JihaoLiu
- **Date:** 2018-01-18T05:30:47.187Z
- **Topic ID:** 47730
- **URL:** https://www.kaggle.com/competitions/tensorflow-speech-recognition-challenge/discussion/47730

**GitHub links found:**
- https://github.com/chengshengchan/model_compression

---

Hi, thank you all. This is my first time to Kaggle. I learned a lot in this competition. Congrats to Heng CherKeng, Ryan Sun, and See!

My best private score is 0.90908.  What I chose as final submissions scores 0.90790 :).

Here is my solution. A very simple solution... Code comes from [Google tutorial](https://www.tensorflow.org/tutorials/audio_recognition) mostly.

- I used vgg11 with an input of 40 * 98 log mel spectrogram. I got 0.86 private LB. After log mel + mfcc ensemble, I got 0.88 private LB.

- I used mixup, I got 0.89 private LB. After ensemble, I got 0.909 private LB, my best LB score. [paper link](https://arxiv.org/abs/1710.09412)
- knowledge distillation to train a smaller model. The small model scores 0.90 private LB, which runs very fast. [paper link](https://arxiv.org/abs/1503.02531)

**Code**

mixup:

    def get_data(args):
      weight = np.random.beta(alpha, alpha, batch_size)
      x_weight = weight.reshape(batch_size, 1)
      y_weight = weight.reshape(batch_size, 1)
      index = np.random.permutation(batch_size)
      x1, x2 = data, data[index]
      x = x1 * x_weight + x2 * (1 - x_weight)
      y1, y2 = labels, labels[index]
      y = y1 * y_weight + y2 * (1 - y_weight)
      return x, y

alpha is set to 2

Knowledge distillation code [here](https://github.com/chengshengchan/model_compression).
