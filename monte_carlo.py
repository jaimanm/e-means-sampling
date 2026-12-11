"""Check one e-means update against its finite-population moments."""
import math
import random
from statistics import mean, variance

SEED = 440
TRIALS = 100_000
POPULATION = 100
DOMAIN = list(range(10))
CENTER = 3
COUNT = 2
ALPHA = 0.5
TARGET = mean(DOMAIN)


def theoretical(batch):
    size = len(DOMAIN)
    bias = mse = 0.0
    for m in range(min(size, batch) + 1):
        probability = (math.comb(size, m) * math.comb(POPULATION - size, batch - m)
                       / math.comb(POPULATION, batch))
        weight = ALPHA * m / ((1 - ALPHA) * COUNT + ALPHA * m)
        batch_variance = (1 - m / size) * variance(DOMAIN) / m if m else 0
        conditional_bias = (1 - weight) * (CENTER - TARGET)
        bias += probability * conditional_bias
        mse += probability * (conditional_bias**2 + weight**2 * batch_variance)
    return bias, mse - bias**2, mse


def simulate(batch, rng):
    errors = []
    for _ in range(TRIALS):
        indices = rng.sample(range(POPULATION), batch)
        values = [DOMAIN[i] for i in indices if i < len(DOMAIN)]
        total = (1 - ALPHA) * COUNT * CENTER + ALPHA * sum(values)
        count = (1 - ALPHA) * COUNT + ALPHA * len(values)
        errors.append(total / count - TARGET)
    squared = [error**2 for error in errors]
    return mean(errors), variance(errors), mean(squared), math.sqrt(variance(squared) / TRIALS)


if __name__ == "__main__":
    rng = random.Random(SEED)
    print("B  bias/theory  variance/theory  MSE/theory  MSE_standard_error")
    for batch in (5, 10, 20, 50):
        observed = simulate(batch, rng)
        predicted = theoretical(batch)
        pairs = [f"{a:.4f}/{b:.4f}" for a, b in zip(observed, predicted)]
        print(batch, *pairs, f"{observed[3]:.4f}")
