# MarketDuck
*Beyond the Random Walk.*

Can a model tell when someone has rearranged the trading days in a stock index's return history?

Imagine two months with exactly the same daily returns. In one, the largest swings happen together. In the other, they are scattered. Both finish at the same price. The order of the swings is our clue.

## MD-001 · Run the pilot

From the extracted project folder with Python 3.10+ on Windows, run

```powershell
py -m unittest discover -s tests -v
py -m marketduck
```

On Linux or macOS use python3 in place of py. No dependencies, account or network access required.

The pilot compares artificial log returns with their shuffled twins. It measures whether large movements cluster using the lag-one correlation of absolute returns. A small upper-tail permutation p-value means few random orderings score as high as the original. The independent series is a negative control. The alternating volatility series is a positive control. Neither represents a real index.

See [research protocol](docs/protocol.md) and [sample run](docs/sample.txt). MD-002 will verify data sources before any market analysis. No raw market data is bundled. Code licensing remains open for a decision before public release.
