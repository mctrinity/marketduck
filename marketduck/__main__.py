from .pilot import controls, permutation_test

print("MarketDuck | Beyond the Random Walk.")
print("Synthetic controls only | 1000 returns | 999 shuffles")
for name, series in controls().items():
    r, p = permutation_test(series)
    print(f"{name:12}  lag-1 absolute correlation {r:+.3f}   p={p:.3f}")
