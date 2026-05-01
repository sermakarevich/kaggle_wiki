# 9th place solution with code: single model

- **Author:** tugstugi
- **Date:** 2018-10-20T00:47:38.350Z
- **Topic ID:** 69053
- **URL:** https://www.kaggle.com/competitions/tgs-salt-identification-challenge/discussion/69053

**GitHub links found:**
- https://github.com/Cadene/pretrained-models.pytorch
- https://github.com/tugstugi/pytorch-saltnet

---

Our team member [xuyuan][1] and I are from the same lab so we particapate mostly together as a team. We have started with a se_resnext50 model and gradually integrated the Heng's proposed ideas like hypercolumn, deep supervision etc. Later we switched to SENet154 which gave us a nice boost. The single fold score of SENet154 was 0.882/0.869 and with 10 folds reflective padding + resizing 0.890/0.875.

The code with the training hyper parameters is here: https://github.com/tugstugi/pytorch-saltnet

What worked for us so far:

 - AdamW with the Noam scheduler
 - cutout
 - SWA after the training on the best loss, pixel accuracy, metric and the last models (+0.004).
 - gitlab pipeline to manage training experiments
 - modifying Lovasz to symmetric which gives a good boost in the LB (on public LB +0.008 on private LB +0.02):
<pre>    def symmetric_lovasz(outputs, targets):
        return (lovasz_hinge(outputs, targets) + lovasz_hinge(-outputs, 1 - targets)) / 2
</pre>

What didn't work:

- SGD
- ensembling. We have used only a single model with 10 folds.
- mixup
- different decoders: We have tried different stuff in the decoders like S&amp;E, DANet, OCNet, pixel shuffling, transposing, upsamling etc. But it didn't affect the LB score. Even a simple single convolution together with a transposed convolution can achieve a high LB score.

Hereby we want to thank Heng. Without his ideas, it would be difficult for us to reach a top 10 place:)


  [1]: https://www.kaggle.com/xuyuan