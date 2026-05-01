# Bengali.AI Speech Recognition (2023)

**Modality:** audio · **Task:** generation · **Metric:** other · **Domain:** speech_recognition · **Prize:** $53,000 · **Teams:** 744

The competition focused on building robust automatic speech recognition and punctuation restoration pipelines for low-resource Bengali audio. Winning approaches combined fine-tuned wav2vec2 or Whisper backbones with custom language models and specialized token classification for punctuation. Success heavily relied on iterative pseudo-labeling and strategic ensembling to overcome annotation noise and domain shift.

---

**Tags:** [audio](../../by_modality/audio.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [speech_recognition](../../by_domain/speech_recognition.md) · [2023](../../by_year/2023.md)
**Models:** [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_31](solutions/rank_31/solution.md)
- [rank_44](solutions/rank_44/solution.md)
- [rank_57](solutions/rank_57/solution.md)
- [rank_xx_425496](solutions/rank_xx_425496/solution.md)
- [rank_xx_433722](solutions/rank_xx_433722/solution.md)

The Bengali AI Speech Recognition competition focused on building robust automatic speech recognition (ASR) and punctuation restoration pipelines for low-resource Bengali audio. Winning approaches consistently combined fine-tuned wav2vec2 or Whisper backbones with custom language models, rigorous data quality filtering, and specialized token classification for punctuation. Success heavily relied on iterative pseudo-labeling, dynamic batching, and strategic ensembling to overcome annotation noise and domain shifts in audio duration.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_reasat-yellowking-dlsprint-inference](notebooks/votes_01_reasat-yellowking-dlsprint-inference/yellowking-dlsprint-inference.ipynb)
- [votes_02_nischaydnk-bengali-finetuning-baseline-wav2vec2-inference](notebooks/votes_02_nischaydnk-bengali-finetuning-baseline-wav2vec2-inference/bengali-finetuning-baseline-wav2vec2-inference.ipynb)
- [votes_03_takanashihumbert-bengali-sr-wav2vec-v1-bengali-inference](notebooks/votes_03_takanashihumbert-bengali-sr-wav2vec-v1-bengali-inference/bengali-sr-wav2vec-v1-bengali-inference.ipynb)
- [votes_04_ttahara-bengali-sr-public-wav2vec2-0-w-lm-baseline](notebooks/votes_04_ttahara-bengali-sr-public-wav2vec2-0-w-lm-baseline/bengali-sr-public-wav2vec2-0-w-lm-baseline.ipynb)
- [votes_05_goelyash-bengali-ai-wave-2-vec-2](notebooks/votes_05_goelyash-bengali-ai-wave-2-vec-2/bengali-ai-wave-2-vec-2.ipynb)
- [votes_06_sujaykapadnis-bengali-speech-recognition-for-everyone](notebooks/votes_06_sujaykapadnis-bengali-speech-recognition-for-everyone/bengali-speech-recognition-for-everyone.ipynb)
- [votes_07_takanashihumbert-bengali-sr-wav2vec-v1-bengali-training](notebooks/votes_07_takanashihumbert-bengali-sr-wav2vec-v1-bengali-training/bengali-sr-wav2vec-v1-bengali-training.ipynb)
- [votes_08_imtiazprio-fast-whisper-large-v2-fine-tuning-with-lora](notebooks/votes_08_imtiazprio-fast-whisper-large-v2-fine-tuning-with-lora/fast-whisper-large-v2-fine-tuning-with-lora.ipynb)
- [votes_09_nbroad-whisper-training-starter-kit](notebooks/votes_09_nbroad-whisper-training-starter-kit/whisper-training-starter-kit.ipynb)
- [votes_10_tugstugi-bengali-ai-asr-competition](notebooks/votes_10_tugstugi-bengali-ai-asr-competition/bengali-ai-asr-competition.ipynb)

The top-voted notebooks primarily focus on establishing strong baselines and efficient inference pipelines for Bengali automatic speech recognition using pre-trained Wav2Vec2 and Whisper architectures. Contributors emphasize practical deployment strategies, including integrating external KenLM decoders, applying LoRA fine-tuning, and implementing rigorous Bengali text post-processing for Unicode normalization and punctuation restoration. Across these works, the community highlights critical challenges such as domain shift, data leakage from overlapping datasets, and the necessity of mixed-precision training to optimize GPU throughput.
