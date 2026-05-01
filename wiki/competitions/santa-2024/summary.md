# Santa 2024 - The Perplexity Permutation Puzzle (2024)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** text_puzzles · **Prize:** $50,000 · **Teams:** 1,514

The competition focused on minimizing text perplexity by optimizing sequences through combinatorial permutation rather than traditional machine learning models. Winning approaches universally leveraged advanced meta-heuristic local search algorithms, such as Simulated Annealing and Iterated Local Search, to navigate the complex solution space. The most critical technical insight was treating the frozen large language model as a fixed scoring function, requiring optimization efforts to focus on custom neighborhood operations and efficient batched inference.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [text_puzzles](../../by_domain/text_puzzles.md) · [2024](../../by_year/2024.md)
**Models:** [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_548476](solutions/rank_xx_548476/solution.md)
- [rank_xx_559339](solutions/rank_xx_559339/solution.md)

This competition centered on optimizing text sequences through combinatorial permutation rather than traditional machine learning. Winning approaches universally leveraged advanced local search algorithms like Simulated Annealing and Iterated Local Search, emphasizing strategic initialization, custom neighborhood operations, and positional bias mitigation to navigate complex solution spaces.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_metric-santa-2024-metric](notebooks/votes_01_metric-santa-2024-metric/santa-2024-metric.ipynb)
- [votes_02_jazivxt-to-winning-sort-off](notebooks/votes_02_jazivxt-to-winning-sort-off/to-winning-sort-off.ipynb)
- [votes_03_jazivxt-diminutive-effort](notebooks/votes_03_jazivxt-diminutive-effort/diminutive-effort.ipynb)
- [votes_04_jazivxt-diminutive-effort-tpu](notebooks/votes_04_jazivxt-diminutive-effort-tpu/diminutive-effort-tpu.ipynb)
- [votes_05_cdeotte-brute-force-first-sample-perplexity-470](notebooks/votes_05_cdeotte-brute-force-first-sample-perplexity-470/brute-force-first-sample-perplexity-470.ipynb)
- [votes_06_veniaminnelin-fine-tuning-word4-simple-permutation](notebooks/votes_06_veniaminnelin-fine-tuning-word4-simple-permutation/fine-tuning-word4-simple-permutation.ipynb)
- [votes_07_kirderf-fast-ensemble-of-multi-solutions-scores-analysis](notebooks/votes_07_kirderf-fast-ensemble-of-multi-solutions-scores-analysis/fast-ensemble-of-multi-solutions-scores-analysis.ipynb)
- [votes_08_jazivxt-regression-test](notebooks/votes_08_jazivxt-regression-test/regression-test.ipynb)
- [votes_09_richolson-santa-claude-s-approach-simulated-annealing](notebooks/votes_09_richolson-santa-claude-s-approach-simulated-annealing/santa-claude-s-approach-simulated-annealing.ipynb)
- [votes_10_egortrushin-santa24-improving-sample-2](notebooks/votes_10_egortrushin-santa24-improving-sample-2/santa24-improving-sample-2.ipynb)

The community's top-voted notebooks for the Santa 2024 competition focus on optimizing text permutations to minimize perplexity using a frozen large language model (Gemma-2-9B) as a fixed scoring function. Authors predominantly employ heuristic and meta-heuristic search strategies (simulated annealing, greedy swaps, brute-force permutations) combined with quantization and batched inference to manage GPU memory and accelerate metric computation. A few notebooks explore hybrid approaches, such as training lightweight regression proxies for sequence quality or ensembling multiple submissions via row-wise greedy selection.
