# Sampling variability in e-means

Run `python3 monte_carlo.py` with Python 3.10 or newer. No dependencies are required.

The script compares direct simulation of the weighted sum and count update with exact hypergeometric averages over the domain count. Each batch size uses 100,000 independent draws from the same starting state. The first ten of 100 indices form the fixed domain with values 0 through 9. Other units only affect the count. Batches missing the domain retain the old center.

Each pair gives the simulation estimate followed by its theoretical value. The last column is the sample standard deviation of squared errors divided by the square root of the trial count. The random seed is 440. Random sampling sequences may vary across Python versions.

Paper: [Bessa et al., e-means](https://arxiv.org/abs/2611.09501v2).
