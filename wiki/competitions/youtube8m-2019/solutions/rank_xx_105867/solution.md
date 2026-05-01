# The Frame-level DBoF baseline walkthrough.

- **Author:** ZHENG XU
- **Date:** 2019-08-26T22:01:03.353Z
- **Topic ID:** 105867
- **URL:** https://www.kaggle.com/competitions/youtube8m-2019/discussion/105867

**GitHub links found:**
- https://github.com/google/youtube-8m
- https://github.com/google/riegeli

---

Hi, All,

Let me share the steps to reproduce the [frame-level DBoF baseline](https://www.kaggle.com/c/youtube8m-2019/leaderboard) with the [starter code framework](https://github.com/google/youtube-8m). This model will train ~40 hrs on a single P100 GPU ([standand_p100 environment](https://cloud.google.com/ml-engine/docs/machine-types#machine_type_table)) on Google Cloud AI Platform. 

## Tech Walkthrough

First, let us assume your target training base dir is `~/yt8m_dbof_train` and data base_dir is `~/yt8m/`. So to train a DBoF baseline (run)

```bash
python train.py --base_learning_rate=0.001 --batch_size=512 --dbof_activation=sigmoid --dbof_add_batch_norm --dbof_cluster_size=2048 --dbof_hidden_size=1024 --dbof_pooling_method=average --feature_names=rgb,audio --feature_sizes=1024,128 --frame_features --learning_rate_decay=0.95 --learning_rate_decay_examples=2000000 --max_steps=100000 --model=DbofModel --moe_num_mixtures=5 --num_epochs=10 --train_data_pattern="~/yt8m/2/frame/train/train*.tfrecord" --train_dir=~/yt8m_dbof_train/dbof_tune_lr0_001_d2M_m5_c2048_h1024_b1_as
```

You can start segment-level evaluation job as a **"side car"** to run validation evaluation on the fly as well. 

**NOTE**: It is not required to run during training the whole time, but it will be required to **run at least once before "inference"**. 

```bash
python eval.py --batch_size=512 --dbof_activation=sigmoid --dbof_add_batch_norm --dbof_cluster_size=2048 --dbof_hidden_size=1024 --dbof_pooling_method=average --eval_data_pattern="~/yt8m/3/frame/validate/validate*.tfrecord" --model=DbofModel --moe_num_mixtures=5 --norun_once --segment_labels --train_dir=~/yt8m_dbof_train/dbof_tune_lr0_001_d2M_m5_c2048_h1024_b1_as
```

This eval should show mAP (mAP@Inf, while competition uses mAP@100000 for test evaluation) curve similar to
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F3140997%2Fad098d304c128e52e23e246cb468a2e1%2Fdbof_map.png?generation=1566854093563564&amp;alt=media)


Once the training is done, you can generate the submission file by 
```bash
python inference.py --input_data_pattern="~/yt8m/3/frame/test/test*.tfrecord" --output_file=~/yt8m_dbof_train/dbof_tune_lr0_001_d2M_m5_c2048_h1024_b1_as/kaggle_test_submission_k1000_n100k.csv --segment_labels --segment_max_pred=100000 --top_k=1000 --train_dir=~/yt8m_dbof_train/dbof_tune_lr0_001_d2M_m5_c2048_h1024_b1_as
```

**NOTE**:  We use **"large_model"** instead of **"standard"** [environment](https://cloud.google.com/ml-engine/docs/machine-types#machine_type_table) for inference on Google Cloud AI Platform due to the OOM (out-of-memory) risk. Running inference inside "standard" environment might occasionally succeed but not always.

The inference is expected to be slow and run for a few hours. Once it is done, submit the submission file from `~/yt8m_dbof_train/dbof_tune_lr0_001_d2M_m5_c2048_h1024_b1_as/kaggle_test_submission_k1000_n100k.csv` to kaggle system. You should be able to get **~0.71** score on the public leader-board. 


## My Google Cloud Settings

In case you need my Google Cloud settings, I posted my settings below. For detailed config and pricing, refer to [this table](https://cloud.google.com/ml-engine/docs/machine-types#machine_type_table).

First, I always use CUSTOM scale tier and only differs master-type.

- **Training**: standard_p100.
- **Evaluation**: standard_gpu. (this means a single k80 GPU).
- **Inference**: large_model (or standard, but has a risk to fail due to OOM).
 
Feel free to share if you guys have found more cost-efficient setting for training. Thanks! 👍 


Have fun hacking. :)