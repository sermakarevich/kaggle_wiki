# Konwinski Prize (2024)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** software_engineering · **Prize:** $1,225,000 · **Teams:** 617

The Konwinski Prize challenged participants to classify and repair software code errors using text inputs in a software engineering domain. Winning solutions leveraged advanced LLM pipelines, often utilizing frameworks like LangGraph, to automate issue resolution and patch generation. The most critical technical insight was implementing robust, multi-stage 'Select-Patch-Verify' workflows that combined LLM inference with deterministic validation using structured diff formats and syntax parsing.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [software_engineering](../../by_domain/software_engineering.md) · [2024](../../by_year/2024.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)

Top solutions for this code repair competition leveraged LLM-based pipelines, heavily utilizing the Agentless framework and Qwen2.5-Coder-32B models to automate issue resolution and patch generation. Winning approaches emphasized robust context retrieval, structured SEARCH/REPLACE diff formats, and rigorous multi-stage verification to ensure patch validity while managing strict runtime constraints. Success also depended on strategic scoring optimization, including dynamic skip mechanisms and hypergeometric analysis to navigate high-penalty distributions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_huikang-starter-notebook-select-patch-verify](notebooks/votes_01_huikang-starter-notebook-select-patch-verify/starter-notebook-select-patch-verify.ipynb)
- [votes_02_sohier-konwinski-prize-demo-submission](notebooks/votes_02_sohier-konwinski-prize-demo-submission/konwinski-prize-demo-submission.ipynb)
- [votes_03_olaflundstrom-konwinski-prize-ai-github-issue-resolver-tb](notebooks/votes_03_olaflundstrom-konwinski-prize-ai-github-issue-resolver-tb/konwinski-prize-ai-github-issue-resolver-tb.ipynb)
- [votes_04_jinssaa-agent-system-langgraph-vllm-elasticsearch-qwen](notebooks/votes_04_jinssaa-agent-system-langgraph-vllm-elasticsearch-qwen/agent-system-langgraph-vllm-elasticsearch-qwen.ipynb)
- [votes_05_quannguyn12-starter-notebook-select-patch-verify](notebooks/votes_05_quannguyn12-starter-notebook-select-patch-verify/starter-notebook-select-patch-verify.ipynb)
- [votes_06_zhudong1949-starter-notebook-select-patch-verify-ca53bc](notebooks/votes_06_zhudong1949-starter-notebook-select-patch-verify-ca53bc/starter-notebook-select-patch-verify-ca53bc.ipynb)
- [votes_07_ducnh279-grpo-train-reasoning-model](notebooks/votes_07_ducnh279-grpo-train-reasoning-model/grpo-train-reasoning-model.ipynb)
- [votes_08_akhiljethwa-konwinski-prize-gemma-llm](notebooks/votes_08_akhiljethwa-konwinski-prize-gemma-llm/konwinski-prize-gemma-llm.ipynb)
- [votes_09_smartmanoj-kprize-openhands-fork](notebooks/votes_09_smartmanoj-kprize-openhands-fork/kprize-openhands-fork.ipynb)
- [votes_10_umar47-konwinski-minimal-qwen-agent](notebooks/votes_10_umar47-konwinski-minimal-qwen-agent/konwinski-minimal-qwen-agent.ipynb)

The community's top notebooks focus on inference pipelines for code generation and repository repair, utilizing large language models (e.g., Qwen, DeepSeek, Gemma) orchestrated via frameworks like vLLM, LangGraph, and custom agents. Key strategies include retrieval-augmented generation with syntax parsing (tree-sitter) and vector search, multi-step 'Select-Patch-Verify' workflows with deterministic validation, and parameter-efficient fine-tuning baselines. Efforts emphasize managing large context windows, offline dependency resolution, and integrating LLMs with external tools to generate and verify git diff patches within competition constraints.
