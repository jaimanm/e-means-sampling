"""Print plot data for Figures 1–3. Run with Python 3."""
from math import comb
from random import Random
from statistics import variance

rng = Random(440)
means = [sum(rng.sample(range(0, 8, 2), 2)) / 2 for _ in range(100_000)]
for batch in range(0, 301, 10):
    print(batch, comb(990, batch) / comb(1000, batch))
print("weight empirical_variance theoretical_variance squared_bias mse")
for i in range(11):
    w = i / 10
    estimates = [2 + w * (b - 2) for b in means]
    predicted = w**2 * 5 / 3
    print(w, variance(estimates), predicted, (1-w)**2, (1-w)**2 + predicted)
