# LLM 20 Questions (2024)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** nlp · **Prize:** $50,000 · **Teams:** 832

The competition challenged agents to efficiently guess a secret keyword using a limited number of yes/no questions. Winning approaches successfully hybridized deterministic strategies, like binary search, with LLM policies that minimized search entropy by leveraging offline probability tables and context summarization. The most critical technical insight is the implementation of robust, rule-based architectures capable of handling multi-turn game states and structured output parsing within memory-constrained environments.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [nlp](../../by_domain/nlp.md) · [2024](../../by_year/2024.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)

The LLM 20 Questions competition challenges participants to design agents that efficiently guess a secret keyword through a series of yes/no questions. Winning approaches predominantly hybridize deterministic strategies (like alphabetical binary search) with entropy-minimizing LLM policies, leveraging offline probability tables, real-time context summarization, and robust rule-based answerer routing to maximize search efficiency and accuracy.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ryanholbrook-llm-20-questions-starter-notebook](notebooks/votes_01_ryanholbrook-llm-20-questions-starter-notebook/llm-20-questions-starter-notebook.ipynb)
- [votes_02_cdeotte-starter-code-for-llama-8b-llm-lb-0-750](notebooks/votes_02_cdeotte-starter-code-for-llama-8b-llm-lb-0-750/starter-code-for-llama-8b-llm-lb-0-750.ipynb)
- [votes_03_wouldyoujustfocus-llama3-8b-llm20-questions-lb-750](notebooks/votes_03_wouldyoujustfocus-llama3-8b-llm20-questions-lb-750/llama3-8b-llm20-questions-lb-750.ipynb)
- [votes_04_mpwolke-is-it-a-q20-game-gemma-2b-en](notebooks/votes_04_mpwolke-is-it-a-q20-game-gemma-2b-en/is-it-a-q20-game-gemma-2b-en.ipynb)
- [votes_05_rturley-run-debug-llm-20-questions-in-a-notebook](notebooks/votes_05_rturley-run-debug-llm-20-questions-in-a-notebook/run-debug-llm-20-questions-in-a-notebook.ipynb)
- [votes_06_jazivxt-llm20q-gemma-2b-it](notebooks/votes_06_jazivxt-llm20q-gemma-2b-it/llm20q-gemma-2b-it.ipynb)
- [votes_07_khahuras-offline-policy-questioner-agent](notebooks/votes_07_khahuras-offline-policy-questioner-agent/offline-policy-questioner-agent.ipynb)
- [votes_08_robikscube-intro-to-rigging-for-llm-20-questions-llama3](notebooks/votes_08_robikscube-intro-to-rigging-for-llm-20-questions-llama3/intro-to-rigging-for-llm-20-questions-llama3.ipynb)
- [votes_09_matthewsfarmer-llm-20q-starter-notebook-2-0](notebooks/votes_09_matthewsfarmer-llm-20q-starter-notebook-2-0/llm-20q-starter-notebook-2-0.ipynb)
- [votes_10_lohmaa-llm20-agent-alpha](notebooks/votes_10_lohmaa-llm20-agent-alpha/llm20-agent-alpha.ipynb)

The top-voted notebooks focus on building and deploying LLM-based agents for the Kaggle "LLM 20 Questions" competition, emphasizing prompt engineering, 4-bit quantization, and hybrid deterministic/LLM architectures. They provide complete starter templates, debugging guides, and inference pipelines that handle multi-turn game states, structured output parsing, and memory-constrained GPU environments.
