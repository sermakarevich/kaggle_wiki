# NeurIPS 2023 - Machine Unlearning (2023)

**Modality:** other · **Task:** other · **Metric:** other · **Domain:** machine_unlearning · **Prize:** $50,000 · **Teams:** 1,188

The competition required efficiently erasing the influence of specific data points from trained models while maintaining high accuracy on the remaining retained data. Winning solutions utilized multi-stage training pipelines that combined KL-divergence minimization, contrastive learning, and targeted layer resets. The most critical technical insight was the practical application of these advanced unlearning techniques within constrained environments, often relying on strategic pseudo-labeling and efficient checkpoint management.

---

**Tags:** [other](../../by_modality/other.md) · [other](../../by_task/other.md) · [other](../../by_metric/other.md) · [machine_unlearning](../../by_domain/machine_unlearning.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_12](solutions/rank_12/solution.md)

This machine unlearning competition focused on efficiently erasing specific data from trained models while preserving performance on retained data. Winning approaches predominantly leveraged multi-stage training pipelines combining KL-divergence minimization, contrastive learning, and targeted layer resets, often relying on implicit ensembling techniques or strategic pseudo-labeling rather than complex architectural changes.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_eleni30fillou-run-unlearn-finetune](notebooks/votes_01_eleni30fillou-run-unlearn-finetune/run-unlearn-finetune.ipynb)
- [votes_02_asarvazyan-unlearn-faces-or-cifar10-submit-w-o-exceptions](notebooks/votes_02_asarvazyan-unlearn-faces-or-cifar10-submit-w-o-exceptions/unlearn-faces-or-cifar10-submit-w-o-exceptions.ipynb)
- [votes_03_scottclowe-run-unlearn-finetune-with-classweights](notebooks/votes_03_scottclowe-run-unlearn-finetune-with-classweights/run-unlearn-finetune-with-classweights.ipynb)
- [votes_04_dangnguyen97-neurips-finetuned-efa0bc](notebooks/votes_04_dangnguyen97-neurips-finetuned-efa0bc/neurips-finetuned-efa0bc.ipynb)
- [votes_05_usharengaraju-keras-efficientformerv2-w-b](notebooks/votes_05_usharengaraju-keras-efficientformerv2-w-b/keras-efficientformerv2-w-b.ipynb)
- [votes_06_fanchuan-2nd-place-machine-unlearning-solution](notebooks/votes_06_fanchuan-2nd-place-machine-unlearning-solution/2nd-place-machine-unlearning-solution.ipynb)
- [votes_07_luispintoc-selective-synaptic-dampening-ssd](notebooks/votes_07_luispintoc-selective-synaptic-dampening-ssd/selective-synaptic-dampening-ssd.ipynb)
- [votes_08_ipythonx-keras-core-machine-unlearning-challenge](notebooks/votes_08_ipythonx-keras-core-machine-unlearning-challenge/keras-core-machine-unlearning-challenge.ipynb)
- [votes_09_mgorinova-machine-unlearning-evaluation-on-cifar-10](notebooks/votes_09_mgorinova-machine-unlearning-evaluation-on-cifar-10/machine-unlearning-evaluation-on-cifar-10.ipynb)
- [votes_10_hmasui-debugging-notebook-based-on-run-unlearn-finetune](notebooks/votes_10_hmasui-debugging-notebook-based-on-run-unlearn-finetune/debugging-notebook-based-on-run-unlearn-finetune.ipynb)

The community's top-voted notebooks primarily establish baseline machine unlearning pipelines centered on fine-tuning pre-trained vision models like ResNet-18 on retained datasets. While most rely on straightforward cross-entropy optimization and minimal data augmentation, several introduce targeted tricks such as class weight scaling, KL divergence erasure, contrastive learning, and Selective Synaptic Dampening. A strong emphasis is placed on practical competition logistics, including generating exactly 512 model checkpoints, managing Kaggle disk/GPU constraints, and validating logic via CIFAR-10 mock datasets before hidden-data submission.
