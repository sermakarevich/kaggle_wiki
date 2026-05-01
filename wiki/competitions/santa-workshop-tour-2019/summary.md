# Santa's Workshop Tour 2019 (2019)

**Modality:** tabular · **Task:** segmentation · **Metric:** other · **Domain:** logistics_scheduling · **Prize:** $25,000 · **Teams:** 1,618

This competition required solving a complex combinatorial optimization problem by scheduling families to days while minimizing operational and preference costs. Winning approaches universally converged on Mixed Integer Programming (MIP), leveraging exact mathematical solvers combined with techniques like bound tightening and Large Neighbourhood Search. The most critical technical insight is that the problem must be modeled as a constrained optimization challenge, requiring the linearization of complex, non-linear objective functions.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [logistics_scheduling](../../by_domain/logistics_scheduling.md) · [2019](../../by_year/2019.md)
**Models:** [other](../../by_model_family/other.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_xx_119368](solutions/rank_xx_119368/solution.md)
- [rank_xx_120764](solutions/rank_xx_120764/solution.md)
- [rank_xx_126185](solutions/rank_xx_126185/solution.md)
- [rank_xx_126254](solutions/rank_xx_126254/solution.md)

This competition centered on the Santa's Workshop Tour optimization problem, requiring participants to assign families to days while respecting capacity constraints and minimizing preference and accounting costs. Winning approaches universally converged on formulating the task as a Mixed Integer Programming (MIP) problem, leveraging exact mathematical optimization rather than heuristic or machine learning methods. Key strategies focused on linearizing nonlinear objectives, aggressively pruning variable spaces through bound tightening, and combining MIP with Large Neighbourhood Search to prove global optimality.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_inversion-santa-s-2019-starter-notebook](notebooks/votes_01_inversion-santa-s-2019-starter-notebook/santa-s-2019-starter-notebook.ipynb)
- [votes_02_vipito-santa-ip](notebooks/votes_02_vipito-santa-ip/santa-ip.ipynb)
- [votes_03_golubev-c-stochastic-product-search-65ns](notebooks/votes_03_golubev-c-stochastic-product-search-65ns/c-stochastic-product-search-65ns.ipynb)
- [votes_04_chewzy-santa-finances-a-closer-look-at-the-costs](notebooks/votes_04_chewzy-santa-finances-a-closer-look-at-the-costs/santa-finances-a-closer-look-at-the-costs.ipynb)
- [votes_05_isaienkov-genetic-algorithm-basics](notebooks/votes_05_isaienkov-genetic-algorithm-basics/genetic-algorithm-basics.ipynb)
- [votes_06_mpwolke-competitions-are-rock-n-roll](notebooks/votes_06_mpwolke-competitions-are-rock-n-roll/competitions-are-rock-n-roll.ipynb)
- [votes_07_jazivxt-using-a-baseline](notebooks/votes_07_jazivxt-using-a-baseline/using-a-baseline.ipynb)
- [votes_08_golubev-optimization-preference-cost-mincostflow](notebooks/votes_08_golubev-optimization-preference-cost-mincostflow/optimization-preference-cost-mincostflow.ipynb)
- [votes_09_chudak-another-pytorch-implementation](notebooks/votes_09_chudak-another-pytorch-implementation/another-pytorch-implementation.ipynb)
- [votes_10_golubev-mip-optimization-preference-cost](notebooks/votes_10_golubev-mip-optimization-preference-cost/mip-optimization-preference-cost.ipynb)

The community's top notebooks for the Santa's Workshop Tour 2019 competition primarily focus on combinatorial optimization, EDA, and heuristic baselines rather than traditional machine learning. Contributors demonstrate how to translate complex scheduling constraints into custom cost functions, leveraging exact solvers (MIP, LP, MinCostFlow), evolutionary algorithms, and performance-critical implementations (Numba, C++). Novel approaches also explore gradient-based relaxation via PyTorch, while EDA notebooks emphasize understanding the non-linear accounting costs and occupancy penalties that drive the objective function.
