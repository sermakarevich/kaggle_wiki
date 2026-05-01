# [12th place] Solution Overview

- **Author:** Ian Pan
- **Date:** 2020-07-21T00:08:43.667Z
- **Topic ID:** 168507
- **URL:** https://www.kaggle.com/competitions/alaska2-image-steganalysis/discussion/168507

**GitHub links found:**
- https://github.com/lukemelas/EfficientNet-PyTorch
- https://github.com/rwightman/pytorch-image-models

---

Congrats to all the winners and participants. Thank you to the organizers for this interesting competition! 

Wow, @felipekitamura and I are super surprised that we somehow ended up in the gold medal range! Our solution doesn't really have a lot of novelty, but here it is, in brief:

4-model ensemble:
- EfficientNet-B8 (0.930 -&gt; 0.920)
- EfficientNet-B5, change initial stride 2 to stride 1 (0.926 -&gt; 0.920)
- EfficientNet-B4, change initial stride 2 to stride 1 (0.928 -&gt; 0.920)
- EfficientNet-B0, change first two stride 2 to stride 1 (0.930 -&gt; 0.921)

All models were trained on original 512x512 RGB input with flip augmentation.

- Initialization: ImageNet
- 4 classes
- Multisample dropout, dropout 0.2
- Concat pooling (concatenate global max and global average pooling)
- Vanilla cross-entropy loss
- AdamW optimizer, cosine decay, initial LR 5.0e-4, 50 epochs. B4 trained slightly differently, using OneCycleLR (30% warmup, peak LR 3.0e-4, 30 epochs) with original striding, then fine-tuned for 30 epochs with initial stride 1
- Single 90/10 split
- Models were trained on 4x Quadro RTX 6000 24GB using a batch size of around 32-40. B8/B5 models were trained on 8x V100 32GB. We didn't start seriously participating in this competition until the last 2 weeks, so without these hardware resources it would have been very difficult to do well. This is probably the competition where I used the most GPU compute, as I usually don't even bother with multi-GPU training.

It was tough to get local CV because I kept running into a bug with the wAUC computation... In order to fix it, it made all the wAUCs for the models fall into the 0.34-0.35 range. Still unsure what was going on!

Best single model public LB 0.930 (private 0.921) -&gt; simple ensemble LB 0.936 (private 0.928).

Other things we tried:
- TTA: many other teams had improvements with TTA, but we did not. For example, the B0 model went from 0.930 to 0.926 on public LB with TTA. **However**, this improved private LB performance from 0.920 to 0.924! 
- Mixup: we experimented with a mixup strategy where we mixed together the cover and stego images of the same source. It took much longer to train, though, so we abandoned the idea. 
- ResNet/ResNeSt: didn't work as well. Removing the max pooling helped, but EfficientNets were better. MixNet also performed well, but EfficientNets were the best overall. 