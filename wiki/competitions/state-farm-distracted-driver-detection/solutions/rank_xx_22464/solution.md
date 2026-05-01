# fine-tuning Caffe-net [~45 min] [L.B. 0.72636]

- **Author:** alireza
- **Date:** 2016-07-24T21:09:26.847Z
- **Topic ID:** 22464
- **URL:** https://www.kaggle.com/competitions/state-farm-distracted-driver-detection/discussion/22464
---

Since this is my first time fine-tuning a deep net, I have decided to use Caffe. It has elaborate examples and lets you focus on changing the parameters of the Solver.

I drove my solution from the fine-tuning example in Caffe github repository and wrapped it in a docker container.

With the current parameters, the model achieved 0.72636 score on the leader board. It took only 15 min to train the caffe-net and about 30 min to process the test-set on an AWS g2.2xlarge instance. The fast running time let me experiment with the parameters of the solver. However, I have not been able to get a score close to 0.2 which many on the leader board currently have. With final exams approaching and my bank account getting major hits by AWS, I am going to leave this here, hoping more people will experiment with the parameters.