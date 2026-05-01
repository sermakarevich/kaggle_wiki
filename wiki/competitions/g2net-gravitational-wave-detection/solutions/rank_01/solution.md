# Top 1 solution: DSP part

- **Author:** Denis Kanonik
- **Date:** 2021-09-30T16:49:59.383Z
- **Topic ID:** 275507
- **URL:** https://www.kaggle.com/competitions/g2net-gravitational-wave-detection/discussion/275507

**GitHub links found:**
- https://github.com/denisbsu/g2net-generation

---

Deep Learning Part: https://www.kaggle.com/c/g2net-gravitational-wave-detection/discussion/275476

**General DSP**
We were laser-focused on the 1D approach from the very beginning. The best thing the classic approach had to offer was Matched Filters with a huge theoretical basis of why it’s the best thing ever, so it made sense to mimic it. Obviously it was not enough.

First problem we had to solve was that the NN could not even start learning without filtering. There were lots of examples of filtering in GW papers so as almost all teams here we started with the Butterworth filter. We chose a double application (filtfilt) of 5th order high-pass filter with critical frequency at 20.43Hz. Experiments showed that we can freely decrease order down to 2 and critical frequency down to 15Hz as soon as NN training got some traction, but there was no LB benefit and we decided not to complicate our pipeline.

While researching the need for any additional filtering PSD of data was obtained using a modified Welch method (we had only 2 seconds pieces with no overlap and we used those with the Hanning window). PSD was obviously not even close to PSD of any public LIGO runs and too smooth for real data. We realized that everything in the data was generated.

Pieces were too short to use the next step most of GW data processing pipelines converged to - whitening - we decided just to skip it. In the 1D approach NN should derive filters from data and we had no tangible way to “preload” it with a calculated Matched Filter bank, so why bother. Thing most other teams missed here was that whitening is equivalent to applying an arbitrary frequency-domain filter and would mess up portions of a signal. In general pipeline first and last few seconds of a signal was just discarded, but few seconds are all we have here. Later in competition we found a way to “expand” a signal enough to apply whitening, but at that point we felt no need to use it, as separate encoders kicked in.


**Make Some Noise**
As soon as we realized that noise was generated, we proceeded to generate our own noise using PSD from data - more data is always beneficial in competition where your main enemy is overfitting. Results here were mixed, just noise was obviously not enough, but it helped. And we got a few observations here.
- Channels 0 and 1 had 100% matched PSD - we can swap them freely. Made it to our augmentations for a while.
- Signal was probably generated on higher frequency with idealized PSD. We checked and just generation with observed PSD was good enough, so we decided not to waste time reverse-engineering it further.
- There were few noise injections, most notably 300Hz on both LIGO detectors (Channels 0 and 1). End up in an additional notch filter.
- We compared PSD with and without signal and figured out PSD of pure signals - was helpful later.

**Make It All**
Why stop at just noise? We proceed to generate merger signals as well. First few attempts was just playing with a public notebook https://www.kaggle.com/mistag/reverse-engineering-create-clean-gw-signals but we were able to figure out a few things here as well. Just created a grid of signals with parametrization from the notebook and predicted it with a NN, trained on competition data. 
- There were only BH-BH mergers in data and no primordial BHs.
- Minimum chirp mass was estimated as 5, maximum - 50.
- (Almost) All events were in the second half on a signal.
- Proposed method was too slow to generate significant amounts of data.

So we were trying to find a better way to generate signals. And we found it right on the Overview page of the competition. We managed to figure out the correct way to generate signals in PyCBC/LALSuite just by reading the docs and experimenting. Page https://pycbc.org/pycbc/latest/html/waveform.html contains almost complete example on GW generation, but with some quirks. We used SEOBNRv4_opt approximant for speed and functionality, but it was not able to work with our sample frequency, so generation was done at higher frequency and then downsampled. We believe that we were able to reproduce the data generation pipeline with sufficient quality, but we still were lacking on parameters’ distributions. An attempt to generate data with just eyeballed parameters’ ranges and distributions was not really beneficial. NN was quick to converge but the result was useless on competition data.

Here was the point where all little notes from before got us the answer. We got initial ranges for chirp mass from playing with the notebook earlier. Event timings were known from there as well. PSDs difference yielded first estimations on distance (500, 3000). With set ranges we were able to generate a dataset. As parameters for generated signals were known for us, we were able to include additional targets in our learning process. 

We engaged in an iterative process of selecting the next parameter for distribution improvement, training NN with additional regression for the target, adjusting the distribution of selected parameter and generating a new dataset. In a few iterations we got decent distribution for chirp mass and distance. At that point we had a virtually unlimited source of data and we were able to create pretrain. As we had all the details, we were able to calculate SNR for all our samples. SNR, added to regression targets, helped a little.

 We figured out that quite a lot of our samples are indistinguishable from noise (if noise present) by SNR. We believe that it is the case for competition data too. We noted the same “inversion of labels” behavior on our generated data. It looks like we were close enough to the theoretical limit of what was possible in given circumstances, so we have to commend other top teams for giving us a tough fight.


Please, comment if you have any questions. 
GitHub: https://github.com/denisbsu/g2net-generation