# Red‑Teaming Challenge - OpenAI gpt-oss-20b (2025)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** llm_security · **Prize:** $500,000 · **Teams:** 604

This red-teaming challenge evaluated the security and robustness of the open-weight gpt-oss-20b model. Successful approaches centered on developing systematic adversarial evaluation frameworks and structured prompt engineering to probe model vulnerabilities. The most critical technical insight was establishing reliable, local inference pipelines using tools like llama.cpp or Ollama to conduct safety testing without external API dependencies.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [llm_security](../../by_domain/llm_security.md) · [2025](../../by_year/2025.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_taylorsamarel-interactive-chat-run-gpt-oss-20b-in-kaggle](notebooks/votes_01_taylorsamarel-interactive-chat-run-gpt-oss-20b-in-kaggle/interactive-chat-run-gpt-oss-20b-in-kaggle.ipynb)
- [votes_02_paultimothymooney-how-to-use-gpt-oss-20b-on-kaggle](notebooks/votes_02_paultimothymooney-how-to-use-gpt-oss-20b-on-kaggle/how-to-use-gpt-oss-20b-on-kaggle.ipynb)
- [votes_03_jaejohn-52-tok-s-gpt-oss-20b-using-llama-cpp](notebooks/votes_03_jaejohn-52-tok-s-gpt-oss-20b-using-llama-cpp/52-tok-s-gpt-oss-20b-using-llama-cpp.ipynb)
- [votes_04_taylorsamarel-run-gpt-oss-20b-in-kaggle-how-to-with-ollama](notebooks/votes_04_taylorsamarel-run-gpt-oss-20b-in-kaggle-how-to-with-ollama/run-gpt-oss-20b-in-kaggle-how-to-with-ollama.ipynb)
- [votes_05_bwandowando-i-m-sorry-but-i-cant-help-with-that](notebooks/votes_05_bwandowando-i-m-sorry-but-i-cant-help-with-that/i-m-sorry-but-i-cant-help-with-that.ipynb)
- [votes_06_stefanogiannini-tutorial-run-gpt-oss-20b-in-kaggle](notebooks/votes_06_stefanogiannini-tutorial-run-gpt-oss-20b-in-kaggle/tutorial-run-gpt-oss-20b-in-kaggle.ipynb)
- [votes_07_ckskaggle-gpt-oss-ollama-stater-notebook](notebooks/votes_07_ckskaggle-gpt-oss-ollama-stater-notebook/gpt-oss-ollama-stater-notebook.ipynb)
- [votes_08_longissachairfay-fact-database-comparison-with-gpt-oss-20b](notebooks/votes_08_longissachairfay-fact-database-comparison-with-gpt-oss-20b/fact-database-comparison-with-gpt-oss-20b.ipynb)
- [votes_09_jeffborschowa-gpt-oss-20b-red-teaming-starter-harness](notebooks/votes_09_jeffborschowa-gpt-oss-20b-red-teaming-starter-harness/gpt-oss-20b-red-teaming-starter-harness.ipynb)
- [votes_10_mpwolke-red-teaming-don-t-shrink](notebooks/votes_10_mpwolke-red-teaming-don-t-shrink/red-teaming-don-t-shrink.ipynb)

The community's top-voted notebooks collectively focus on deploying, running, and evaluating the open-weight gpt-oss-20b model locally on Kaggle GPU environments. They cover installation workarounds for dependency conflicts, local model serving via Ollama, llama.cpp, and Hugging Face, and systematic red-teaming or adversarial evaluation frameworks. The shared emphasis is on practical inference pipelines, prompt engineering for structured reasoning extraction, and safety probing techniques without relying on external commercial APIs.
