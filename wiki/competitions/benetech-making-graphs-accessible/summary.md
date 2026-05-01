# Benetech - Making Graphs Accessible (2023)

**Modality:** image · **Task:** generation · **Metric:** other · **Domain:** education_accessibility · **Prize:** $50,000 · **Teams:** 608

This competition required extracting structured data from diverse chart images to improve educational accessibility. Winning solutions utilized modular, multi-stage pipelines combining vision-language models with chart-type-specific routing and extensive post-processing. The most critical insight was that success required iterative data augmentation and targeted ensembling to handle domain gaps and complex edge cases.

---

**Tags:** [image](../../by_modality/image.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [education_accessibility](../../by_domain/education_accessibility.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_40](solutions/rank_40/solution.md)

This competition focused on extracting structured data from diverse chart images, with top solutions converging on modular, multi-stage pipelines rather than single end-to-end models. Winning approaches heavily relied on extensive synthetic data generation, chart-type-specific routing, and targeted post-processing to bridge domain gaps and handle edge cases like scatter plots and rotated text. Success was driven by iterative data augmentation, careful annotation cleaning, and strategic model ensembling tailored to each chart category.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_nbroad-donut-infer-lb-0-44-benetech](notebooks/votes_01_nbroad-donut-infer-lb-0-44-benetech/donut-infer-lb-0-44-benetech.ipynb)
- [votes_02_nbroad-donut-train-benetech](notebooks/votes_02_nbroad-donut-train-benetech/donut-train-benetech.ipynb)
- [votes_03_cody11null-tuned-donut](notebooks/votes_03_cody11null-tuned-donut/tuned-donut.ipynb)
- [votes_04_ryanholbrook-competition-metric-benetech-mixed-match](notebooks/votes_04_ryanholbrook-competition-metric-benetech-mixed-match/competition-metric-benetech-mixed-match.ipynb)
- [votes_05_leonidkulyk-eda-mga-graphs-with-interactive-annotations](notebooks/votes_05_leonidkulyk-eda-mga-graphs-with-interactive-annotations/eda-mga-graphs-with-interactive-annotations.ipynb)
- [votes_06_heyytanay-training-pix2struct-pytorch-amp-w-b](notebooks/votes_06_heyytanay-training-pix2struct-pytorch-amp-w-b/training-pix2struct-pytorch-amp-w-b.ipynb)
- [votes_07_nadhirhasan-let-s-finetune-easyocr-boom](notebooks/votes_07_nadhirhasan-let-s-finetune-easyocr-boom/let-s-finetune-easyocr-boom.ipynb)
- [votes_08_gomaki-deplot-trying-out](notebooks/votes_08_gomaki-deplot-trying-out/deplot-trying-out.ipynb)
- [votes_09_thanhhau097a-deplot-inference](notebooks/votes_09_thanhhau097a-deplot-inference/deplot-inference.ipynb)
- [votes_10_vinitkp-change-parameters-work](notebooks/votes_10_vinitkp-change-parameters-work/change-parameters-work.ipynb)

The community's top-voted notebooks primarily focus on fine-tuning and deploying vision-language models like Donut and Pix2Struct (DePlot) for extracting structured chart data from images. A strong emphasis is placed on robust post-processing pipelines, including regex-based cleaning, coordinate parsing, and handling edge cases like grayscale inputs. Additionally, several notebooks provide foundational EDA, metric implementations, and practical training recipes to bridge generative model outputs with competition submission formats.
