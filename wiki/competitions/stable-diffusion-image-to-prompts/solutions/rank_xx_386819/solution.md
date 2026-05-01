# Engineering approach (Retrieval based)

- **Author:** Igor Kotenkov
- **Date:** 2023-02-14T17:34:26.237Z
- **Topic ID:** 386819
- **URL:** https://www.kaggle.com/competitions/stable-diffusion-image-to-prompts/discussion/386819
---

Hi everyone, one idea came to my mind. 
Technically, we can upload a 100 GB external dataset with the solution, right? I'm thinking embeddings and [memmaps](https://numpy.org/doc/stable/reference/generated/numpy.memmap.html) then. 
The idea is simple: let's encode prompts and images as quantized vectors, then retrieve similar images and aggregate their text embeddings to get a final embedding to submit. 

What we can do is take an open-source dataset of prompts and generations (~14M total, but only ~3M unique prompts, here's a [link](https://www.kaggle.com/competitions/stable-diffusion-image-to-prompts/discussion/386610)) and calculate textual embeddings using the open-source SD2 model. Then train the autoencoder to reduce the number of dimensions for these embeddings. Each 384-dim emb can be stored as 128 float16 values (probably) without significant losses. this gives us 3M prompts * 128 dims * 2 bytes per value ~= 1 GB of values (prompts). 

Then, we need to store images somehow, so we can search for similar generated ones. If we use VQGAN, its improved version is able to store 512x512 image as a set of codes (from codebook)with the size of 512/16*512/16 (encode each patch) = 1024 tokens ([this model](https://huggingface.co/dalle-mini/vqgan_imagenet_f16_16384) as an example, more details/overview [here](https://www.arxiv-vanity.com/papers/2110.04627/)), each is represented as int14 (14 bits to store the ID of the token=code, 16384 unique codes). In other words, 14М images will take 14M * 1024 (tokens per image) * 14 (bits per token) ~= 28 GB. So we can encode images with higher res or with a larger codebook or encode each patch with two different encoders. So now we have a set of encoded images (get them locally, not in the submit) and encoded corresponding prompts (again, get them locally).

During the submission, we encode a new image with codebook/VQGAN-encoder, then find the closest top-K (with FAISS, for example - it works well with quantized vectors of integers) images, then take their prompt embeddings, and calculate the weighted mean. This will be the answer.

As you can see, there's a lot to do to improve this baseline: you can train better encodings and codebooks specially for SD2. Also, 14M images could not represent the whole variety of prompts and images, so you can scrap/generate a more diverse dataset and put it into the archive as well. Even if you had, like, 100M of images/prompts - it's possible to sample them with respect to diversity (i.e.  Further points sampling will eliminate the most similar points in the dataset -> capture more patterns). The more diverse your dataset, the fewer the chances of Out-of-distribution samples, the better score you'll achieve.

The inference part is very cheap and should fit into submit kernel: 
- encode image with VQGAN to obtain codes from the codebook
- search for K most similar images using prepared FAISS index with millions of embeddings
- load their corresponding text embeddings
- apply decoder part of the text autoencoder to make them 384'dim again
- calculate the weighted average within these K prompt  embeddings
- PROFIT

And the next step after this baseline: fine-tune the VQGANs codebook to align it with SD 2.0 images (how SD generates patterns, shapes, etc.), so ANN will have a better Recall / will find even more similar images. (Until this step, NO TRAINING required/was mentioned, except FAISS index, but it will take a few minutes even at this scale. So, this is IMO a strong competitive baseline with everything-prepared-out-of-box)

From my POV, this should be a great engineering solution with chances to hit medals. I mean, KNN methods are rarely applied here on Kaggle, but as we have seen with whales and other tricky things... well, at least we should give it a try :))

Don't forget that KNN is the best ML approach if you have an infinity (or a VERY VERY HUGE and diverse) dataset :) 