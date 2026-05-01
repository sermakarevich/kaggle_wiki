# 1st place code with reproducibility

- **Author:** hoyso48
- **Date:** 2023-05-04T16:49:23.123Z
- **Topic ID:** 406978
- **URL:** https://www.kaggle.com/competitions/asl-signs/discussion/406978

**GitHub links found:**
- https://github.com/hoyso48/Google---Isolated-Sign-Language-Recognition-1st-place-solution

---

- training notebook:
https://www.kaggle.com/code/hoyso48/1st-place-solution-training
- inference notebook:
https://www.kaggle.com/code/hoyso48/1st-place-solution-inference

- original colab notebook I used:
https://github.com/hoyso48/Google---Isolated-Sign-Language-Recognition-1st-place-solution

Currently, Kaggle TPU-VM training in the training notebook is strangely slow (2x times slower than Colab). Let me know how to debug this issue if you are familiar with TPU and TensorFlow.

reproducible result from the above training notebook is as follows.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F5003978%2Fbe49144829fb999b091d0502ceec8237%2F2023-05-05%20%201.41.28.png?generation=1683218508312074&alt=media)

single seed model of 17ms latency took around 20minutes and got 2nd place in private


![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F5003978%2F26e5323e751aa724bdd12daf140387d5%2F2023-05-05%20%201.43.46.png?generation=1683218642562166&alt=media)

The 4-seed model often fails with submission scoring error. You can try a 3-seed model and may get a higher private score(?).

If you have any questions or issues regarding these codes, please leave a comment below. Thanks!
