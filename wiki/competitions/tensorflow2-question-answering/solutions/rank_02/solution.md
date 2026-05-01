# 2nd place solution

- **Author:** See--
- **Date:** 2020-01-23T10:42:30.750Z
- **Topic ID:** 127333
- **URL:** https://www.kaggle.com/competitions/tensorflow2-question-answering/discussion/127333

**GitHub links found:**
- https://github.com/see--/natural-question-answering
- https://github.com/huggingface/transformers

---

Good evening,

first of all, I'd like to thank Kaggle and the hosts for this awesome challenge! It was really fun to work with TF2.0 and TPUs. What would have taken days on my local 2 x 1080 TI machine just took a couple of hours. For example, the actual training time for my final model (excluding tokenization and post-processing) is just a little more than 2 hours.

Secondly, congrats to all the winners. I locked my submissions a week ago with +0.04 on public but everyone kept improving. Maybe I should have had continued working on this challenged as well.

My solution is just a single TF2.0 model. It uses custom heads and a BERT transformers backbone (large version). For modeling and training I am using the great [transformers](https://github.com/huggingface/transformers) library. I think that the [following snippet](https://github.com/see--/natural-question-answering/blob/master/models.py#L8-L28) is useful to understand the modeling:
```python
class TFBertForNaturalQuestionAnswering(TFBertPreTrainedModel):
    def __init__(self, config, *inputs, **kwargs):
        super().__init__(config, *inputs, **kwargs)
        self.num_labels = config.num_labels

        self.bert = TFBertMainLayer(config, name='bert')
        self.initializer = get_initializer(config.initializer_range)
        self.qa_outputs = L.Dense(config.num_labels,
            kernel_initializer=self.initializer, name='qa_outputs')
        self.long_outputs = L.Dense(1, kernel_initializer=self.initializer,
            name='long_outputs')

    def call(self, inputs, **kwargs):
        outputs = self.bert(inputs, **kwargs)
        sequence_output = outputs[0]
        logits = self.qa_outputs(sequence_output)
        start_logits, end_logits = tf.split(logits, 2, axis=-1)
        start_logits = tf.squeeze(start_logits, -1)
        end_logits = tf.squeeze(end_logits, -1)
        long_logits = tf.squeeze(self.long_outputs(sequence_output), -1)
        return start_logits, end_logits, long_logits
```

As you can see, the natural question answering task can be treated like SQUAD-2.0 with an additional head for long answers. Note that we just need a single output: The opening tag of the HTML bounding box. I guess most competitors used a similar modeling so I think what made the difference to most other solutions is the sampling.

I changed the empty answer ratio so that it is similar to the full dataset. I.e. roughly as many empty answers as answers with a long answer. I started with a really low empty answer ratio which I got from the [`bert-joint` paper](https://arxiv.org/abs/1901.08634), but I couldn't reach a good score. I tuned a few hyper parameters but overall I got good results with a wide range of parameters. Adding HTML tags as custom tokens helped a bit. I also tried different start weights and found that:

`bert-large-uncased` (~0.70 LB) &lt; `bert-large-uncased-whole-word-masking` (~0.72 LB) &lt; `bert-large-uncased-whole-word-masking-finetuned-squad` (~0.73 LB).

That's about it. Thanks to @boliu0, @christofhenkel and @kentaronakanishi for fixing and providing the metric!

Please refer to my repository for implementation details and instructions to reproduce:
* https://github.com/see--/natural-question-answering

You can find the 2nd place kernel and pretrained weights on Kaggle:
* https://www.kaggle.com/seesee/submit-full
* https://www.kaggle.com/seesee/nq-bert-uncased-68

Feel free to ask questions and / or create GitHub issues.