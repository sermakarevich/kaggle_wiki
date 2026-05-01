# Santa 2025 - Christmas Tree Packing Challenge (2025)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** logistics · **Prize:** $50,000 · **Teams:** 3,357

The competition required minimizing the bounding dimensions of packed Christmas trees while strictly adhering to complex geometric constraints like non-overlap, symmetry, and scaling. Winning solutions utilized metaheuristic optimizers, such as genetic algorithms and simulated annealing, combined with strategic seeding derived from crystal lattices. The most critical technical insight was the necessity of GPU-accelerated relaxation and robust diversity management to ensure convergence to feasible, zero-overlap configurations.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [logistics](../../by_domain/logistics.md) · [2025](../../by_year/2025.md)
**Models:** [mlp](../../by_model_family/mlp.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_12](solutions/rank_12/solution.md)

This competition centered on geometric tree-packing and layout optimization, where participants aimed to minimize bounding dimensions while strictly enforcing overlap, symmetry, and scaling constraints. Winning approaches predominantly leveraged metaheuristic optimizers (e.g., genetic algorithms, Sparrow/Spurrow, simulated annealing, and memetic algorithms) combined with strategic seeding from crystal lattices and symmetry enforcement. Success heavily depended on GPU-accelerated relaxation, dynamic scaling across tree counts (N), and robust diversity management to escape local minima and converge to feasible zero-overlap solutions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_inversion-santa-2025-getting-started](notebooks/votes_01_inversion-santa-2025-getting-started/santa-2025-getting-started.ipynb)
- [votes_02_saspav-santa-submission](notebooks/votes_02_saspav-santa-submission/santa-submission.ipynb)
- [votes_03_jazivxt-why-not](notebooks/votes_03_jazivxt-why-not/why-not.ipynb)
- [votes_04_smartmanoj-santa-claude](notebooks/votes_04_smartmanoj-santa-claude/santa-claude.ipynb)
- [votes_05_yongsukprasertsuk-santa-2025-best-keeping-bbox3-runner](notebooks/votes_05_yongsukprasertsuk-santa-2025-best-keeping-bbox3-runner/santa-2025-best-keeping-bbox3-runner.ipynb)
- [votes_06_jazivxt-eazy-optimizer](notebooks/votes_06_jazivxt-eazy-optimizer/eazy-optimizer.ipynb)
- [votes_07_nctuan-happy-christmas](notebooks/votes_07_nctuan-happy-christmas/happy-christmas.ipynb)
- [votes_08_zaburo-88-32999-a-well-aligned-initial-solution](notebooks/votes_08_zaburo-88-32999-a-well-aligned-initial-solution/88-32999-a-well-aligned-initial-solution.ipynb)
- [votes_09_jonathanchan-santa25-ensemble-sa-fractional-translation](notebooks/votes_09_jonathanchan-santa25-ensemble-sa-fractional-translation/santa25-ensemble-sa-fractional-translation.ipynb)
- [votes_10_hvanphucs112-bbox3-ensemble-update](notebooks/votes_10_hvanphucs112-bbox3-ensemble-update/bbox3-ensemble-update.ipynb)

The community's top-voted notebooks focus exclusively on geometric packing optimization, high-precision arithmetic, and spatial indexing rather than traditional machine learning or EDA. Authors predominantly develop utility pipelines and custom C++/Python hybrid optimizers (e.g., simulated annealing, gradient descent, and external solvers like bbox3) to minimize bounding box sizes while rigorously validating non-overlap constraints. Ensemble strategies and iterative post-processing are frequently employed to blend public submissions and repair invalid configurations within strict computational budgets.
