"""Synthetic controls for temporal ordering experiments."""
from math import sqrt
from random import Random
from statistics import mean


def controls(seed=42):
    rng = Random(seed)
    shocks = [rng.gauss(0, 1) for _ in range(1000)]
    return {
        "Independent": [0.01 * z for z in shocks],
        "Clustered": [z * (0.03 if i // 50 % 2 else 0.005)
                      for i, z in enumerate(shocks)],
    }


def score(returns):
    values = list(map(abs, returns))
    if len(values) < 3:
        raise ValueError("Need at least three observations")
    x, y = values[:-1], values[1:]
    a, b = mean(x), mean(y)
    scale = sqrt(sum((v-a)**2 for v in x) * sum((v-b)**2 for v in y))
    if not scale:
        raise ValueError("Undefined correlation for constant magnitudes")
    return sum((u-a)*(v-b) for u, v in zip(x, y)) / scale


def permutation_test(returns, repeats=999, seed=73):
    if repeats < 1:
        raise ValueError("Need at least one shuffle")
    rng = Random(seed)
    sample = list(returns)
    observed = score(sample)
    hits = 0
    for _ in range(repeats):
        rng.shuffle(sample)
        hits += score(sample) >= observed
    return observed, (hits + 1) / (repeats + 1)
