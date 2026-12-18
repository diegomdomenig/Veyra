# r2_fl18_accountability_cluster__b_first_narrow

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning; warnings narrowed to 4.02 and NT filings; half-life 42 sessions, cut at 168.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 48% / -29% |
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -2.24 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0094 / -1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 2.41% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 3.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.61 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.61 |
| residual Sharpe after momentum and reversal | 0.68 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.61 |
| rank IC x 100 | -0.46 | 0.10 |
| IC t-stat | -2.24 | 0.70 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.89 |
| Sharpe, gross, best-net half-life | 0.70 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.49 |
| best-net half-life | 2 | 2 |
| style R² | 0.05 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.70 | **0.68** | 0.16 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.70 | 0.68 | 0.16 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | -0.08 | 0.08 | -0.03 | -0.09 | 0.13 | 0.05 | 0.07 | 0.11 | -0.08 | -0.09 | -0.06 | -0.06 | 0.03 | 0.05 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 0.70 | 2.32% | 0.60% | 4.8% |
| 2 | 0.54 | 0.70 | 2.41% | 0.49% | 3.9% |
| 5 | 0.52 | 0.67 | 2.28% | 0.45% | 3.6% |
| 10 | 0.48 | 0.63 | 2.09% | 0.42% | 3.3% |
| 20 | 0.44 | 0.60 | 1.87% | 0.40% | 3.1% |
| 40 | 0.37 | 0.52 | 1.45% | 0.37% | 2.9% |
| 60 | 0.34 | 0.50 | 1.25% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.47 | -0.46 | -0.44 | -0.42 | -0.41 | -0.40 | -0.40 | -0.39 | -0.37 | -0.37 | -0.38 | -0.39 | -0.37 | -0.36 | -0.33 | -0.35 | -0.38 | -0.37 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.17 | -1.11 | -1.29 | -1.14 | -1.35 | -1.11 | -1.29 |
| 2013 | -0.43 | 0.64 | 0.40 | 0.90 | 0.62 | 0.64 | 0.40 |
| 2014 | -1.14 | 2.00 | 1.81 | 1.87 | 1.67 | 2.00 | 1.81 |
| 2015 | -0.41 | 0.09 | -0.09 | 0.02 | -0.18 | 0.09 | -0.09 |
| 2016 | -0.23 | 0.32 | 0.13 | 0.38 | 0.16 | 0.32 | 0.13 |
| 2017 | -0.55 | 0.62 | 0.43 | 0.69 | 0.47 | 0.62 | 0.43 |
| 2018 | 1.07 | 3.63 | 3.47 | 3.47 | 3.28 | 3.63 | 3.47 |
| 2019 | 0.54 | -0.04 | -0.22 | -0.01 | -0.22 | -0.04 | -0.22 |
| 2020 | -0.60 | 1.00 | 0.86 | 1.02 | 0.86 | 1.00 | 0.86 |
| 2021 | -1.72 | -0.08 | -0.21 | -0.10 | -0.24 | -0.08 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.70

- Top 1% of name-days: -64% of the gross P&L (48% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.84% against 3.15%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 3.10% (Sharpe 0.61; positive = its names lagged the market); long share -0%. Raw: long 7.86%, short -4.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.86% | 0.59 | 0.42 |
| mid | 0% | 0.00% | 0.00 | 0.32 |
| high | 41% | 1.29% | 0.50 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.524% | -16.6% | 985 |
| CRS@2004-01-02 | CRS | -0.369% | -11.7% | 2517 |
| SOLR@2008-07-24 |  | 0.352% | 11.2% | 506 |
| FLR@2004-01-02 | FLR | -0.311% | -9.9% | 2517 |
| WCC@2004-01-02 | WCC | -0.311% | -9.9% | 2517 |
| SUPN@2012-05-01 | SUPN | -0.308% | -9.8% | 1638 |
| MDP@2004-01-02 |  | 0.305% | 9.7% | 2517 |
| GVA@2004-01-02 | GVA | -0.300% | -9.5% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.276% | 8.8% | 525 |
| AEGR@2010-10-22 | AEGR | 0.262% | 8.3% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.05107 | 64.9% | -3.3126% | -10.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01696 | -92.8% | 1.5735% | 5.0% | yes |
| 2018-02-02 | ACET@2004-01-02 | ACET | -0.05062 | -27.4% | 1.3874% | 4.4% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01816 | 76.2% | -1.3831% | -4.4% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02506 | -49.9% | 1.2512% | 4.0% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03033 | -41.2% | 1.2482% | 4.0% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.01866 | -64.1% | 1.1955% | 3.8% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.02634 | 45.2% | -1.1911% | -3.8% |  |
| 2021-02-01 | NVAX@2004-01-02 | NVAX | -0.05095 | 21.4% | -1.0922% | -3.5% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02593 | -41.8% | 1.0830% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: -60% of the gross P&L (48% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.87% against 3.17%).
- Against the market: long side -0.04% a year (Sharpe -0.02), short side 3.15% (Sharpe 0.61; positive = its names lagged the market); long share -1%. Raw: long 7.83%, short -4.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.02% | 0.64 | 0.42 |
| mid | 0% | 0.00% | 0.00 | 0.32 |
| high | 36% | 1.15% | 0.45 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.580% | -18.3% | 985 |
| CRS@2004-01-02 | CRS | -0.366% | -11.5% | 2517 |
| SOLR@2008-07-24 |  | 0.353% | 11.1% | 506 |
| WCC@2004-01-02 | WCC | -0.321% | -10.1% | 2517 |
| SUPN@2012-05-01 | SUPN | -0.318% | -10.0% | 1638 |
| FLR@2004-01-02 | FLR | -0.304% | -9.6% | 2517 |
| MDP@2004-01-02 |  | 0.301% | 9.5% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.291% | 9.2% | 525 |
| GVA@2004-01-02 | GVA | -0.288% | -9.1% | 2517 |
| DY@2004-01-02 | DY | -0.282% | -8.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.05114 | 64.9% | -3.3171% | -10.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01711 | -92.8% | 1.5869% | 5.0% | yes |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01830 | 76.2% | -1.3943% | -4.4% |  |
| 2018-02-02 | ACET@2004-01-02 | ACET | -0.05068 | -27.4% | 1.3889% | 4.4% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03113 | -41.2% | 1.2811% | 4.0% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02501 | -49.9% | 1.2488% | 3.9% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.01887 | -64.1% | 1.2089% | 3.8% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.02634 | 45.2% | -1.1910% | -3.8% |  |
| 2021-02-01 | NVAX@2004-01-02 | NVAX | -0.05102 | 21.4% | -1.0936% | -3.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01907 | -55.0% | 1.0489% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.31 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **14,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
