# MD-002 | MarketDuck dataset discovery

29 December 2026 · Open · Metadata review only

## Decision

Keep the Philippine Stock Exchange Index (PSEi price index) as the primary market. No series has passed both the coverage and publication checks. No data downloaded or purchased. A shorter series can support an exploratory study under the [research protocol](../protocol.md).

## Candidate register

| Source | Evidence | Outstanding checks |
|---|---|---|
| [Kaggle notebook inputs](https://www.kaggle.com/code/kerneler/starter-covid-19-world-major-indices-9e34868a-2/input) | Lists PSEi-Composite.csv and potential comparators IDX-Composite, SET, Nikkei-225 and Dow-30 | Locate the original dataset card, version, provider, license and actual date ranges. A notebook license alone cannot establish data permissions. |
| [PSE historical products](https://www.pse.com.ph/data-products/) | Daily Market Indices OHLC in Excel, earliest listed year 2007, PHP 240 per index per year | Confirm PSEi coverage, permitted uses and fees before ordering. Too short alone for the planned 20 test windows. |
| [PSE index history](https://www.pse.com.ph/index-history/) | Website footer limits downloads by default to personal, non-commercial use | Verify terms for research, publication of derived figures and redistribution separately. |
| [Yahoo Finance PSEI.PS](https://ca.finance.yahoo.com/quote/PSEI.PS/history/) | Daily closing levels displayed | Verify earliest date, acquisition method, provider and publication terms. |

## Coverage calculation

The final 20% needs 20 disjoint windows of 63 returns. That means 1,260 returns from at least 1,261 consecutive valid closes inside the test partition. Plan for about 6,305 closes overall before gaps and rounding. Count actual eligible windows after splitting. Disjoint windows can still be statistically dependent.

## Acquisition and review checklist

1. Capture the original provider, exact product or dataset URL, version, citation and dated terms. Record permissions for local analysis, published statistics, figures and raw redistribution separately. Resolve unclear terms with the provider.
2. Once authorized, save the unchanged export under data/raw/ locally. Record retrieval date, filters, file name, byte count and SHA-256 digest. Keep raw data out of Git.
3. Verify local session dates, price index identity, currency and positive finite closing levels. Distinguish the [PSEi and PSEi TRI](https://documents.pse.com.ph/wp-content/uploads/sites/15/2025/11/PSEi-PSEi-TRI-Factsheet_202509.pdf). Record date range, duplicate dates, missing sessions and exclusions. Never fill exchange holidays.
4. Split chronologically before computing returns. Record usable window counts per partition and repeat for common years across comparison markets. Report fewer than 20 test windows as exploratory.
5. Record the selection decision and reproducible retrieval steps before ingestion. Publish only permitted outputs.
