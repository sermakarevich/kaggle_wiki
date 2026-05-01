# Generative Dog Images (2019)

**Modality:** image · **Task:** generation · **Metric:** custom · **Domain:** image_generation · **Prize:** $10,000 · **Teams:** 927

This competition required generating high-quality dog images using advanced generative models, with top solutions utilizing modified BigGAN or StyleGAN architectures. Success hinged on rigorous data preprocessing, architectural modifications, and selecting appropriate loss functions to balance image diversity and visual fidelity. A critical technical insight was the necessity of stabilizing adversarial training through techniques like spectral normalization and label smoothing.

---

**Tags:** [image](../../by_modality/image.md) · [generation](../../by_task/generation.md) · [custom](../../by_metric/custom.md) · [image_generation](../../by_domain/image_generation.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_xx_104211](solutions/rank_xx_104211/solution.md)
- [rank_xx_104281](solutions/rank_xx_104281/solution.md)
- [rank_xx_106305](solutions/rank_xx_106305/solution.md)

This competition focused on generating high-quality dog images using Generative Adversarial Networks, with winning approaches primarily leveraging modified BigGAN architectures alongside variants like StyleGAN, DCGAN, and ACGAN. Successful strategies centered on careful data preprocessing (cropping, aspect ratio filtering, and augmentation), architectural tweaks (channel width reduction, latent truncation, and hybrid mechanisms), and loss function selection (BCE, RaLS, and hinge losses). A recurring theme across top solutions was balancing image diversity against visual fidelity, with some authors noting significant score randomness in the final evaluation.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jesucristo-gan-introduction](notebooks/votes_01_jesucristo-gan-introduction/gan-introduction.ipynb)
- [votes_02_cdeotte-dog-memorizer-gan](notebooks/votes_02_cdeotte-dog-memorizer-gan/dog-memorizer-gan.ipynb)
- [votes_03_wendykan-gan-dogs-starter](notebooks/votes_03_wendykan-gan-dogs-starter/gan-dogs-starter.ipynb)
- [votes_04_cdeotte-supervised-generative-dog-net](notebooks/votes_04_cdeotte-supervised-generative-dog-net/supervised-generative-dog-net.ipynb)
- [votes_05_roydatascience-introduction-to-generative-adversarial-networks](notebooks/votes_05_roydatascience-introduction-to-generative-adversarial-networks/introduction-to-generative-adversarial-networks.ipynb)
- [votes_06_phoenix9032-gan-dogs-starter-24-jul-custom-layers](notebooks/votes_06_phoenix9032-gan-dogs-starter-24-jul-custom-layers/gan-dogs-starter-24-jul-custom-layers.ipynb)
- [votes_07_jesucristo-memorizer-cgan-for-dummies](notebooks/votes_07_jesucristo-memorizer-cgan-for-dummies/memorizer-cgan-for-dummies.ipynb)
- [votes_08_jesucristo-introducing-dcgan-dogs-images](notebooks/votes_08_jesucristo-introducing-dcgan-dogs-images/introducing-dcgan-dogs-images.ipynb)
- [votes_09_cdeotte-dog-autoencoder](notebooks/votes_09_cdeotte-dog-autoencoder/dog-autoencoder.ipynb)
- [votes_10_speedwagon-ralsgan-dogs](notebooks/votes_10_speedwagon-ralsgan-dogs/ralsgan-dogs.ipynb)

The top-voted notebooks primarily serve as educational tutorials focused on building and training generative models, with a heavy emphasis on GANs, DCGANs, and autoencoders for dog image generation. They cover foundational pipelines including XML-based bounding box cropping, image normalization, and custom PyTorch/Keras architectures. Key technical discussions revolve around stabilizing adversarial training through label smoothing, spectral normalization, and relativistic loss functions, while also exposing vulnerabilities in competition metrics like MiFID.
