# r2_fl73_surprisal_warning_score__brd3p_w126

FL73 breadth bucket: -1 for a firm with 3 or more distinct warning kinds (the full set of the main) with an event known on rows t-125 .. t; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.89 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 43% / -24% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.54 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0125 / -2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 2.80% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 3.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.74 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.72 | 0.59 |
| residual Sharpe after momentum and reversal | 0.89 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.69 |
| rank IC x 100 | -0.30 | 0.02 |
| IC t-stat | -1.54 | 0.15 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.78 |
| Sharpe, gross, best-net half-life | 0.85 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.85 | **0.89** | 0.14 | -0.12 | 0.04 |
| unsmoothed (h0) | 0.72 | 0.72 | 0.14 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.06 | 0.08 | -0.04 | -0.08 | 0.15 | 0.15 | 0.07 | 0.10 | -0.12 | -0.10 | -0.11 | -0.07 | 0.03 | 0.08 | 0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 0.72 | 2.75% | 0.93% | 7.4% |
| 2 | 0.45 | 0.62 | 2.47% | 0.69% | 5.4% |
| 5 | 0.41 | 0.57 | 2.24% | 0.59% | 4.6% |
| 10 | 0.44 | 0.58 | 2.30% | 0.52% | 4.1% |
| 20 | 0.52 | 0.66 | 2.61% | 0.45% | 3.6% |
| 40 | 0.65 | 0.79 | 2.88% | 0.39% | 3.1% |
| 60 | 0.69 | 0.85 | 2.80% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.33 | -0.32 | -0.39 | -0.40 | -0.38 | -0.41 | -0.39 | -0.40 | -0.39 | -0.37 | -0.35 | -0.37 | -0.37 | -0.37 | -0.33 | -0.32 | -0.32 | -0.33 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.68 | -1.56 | -1.80 | -1.43 | -1.80 | -1.56 | -1.80 |
| 2013 | -0.44 | 3.26 | 2.99 | 1.18 | 0.80 | 3.26 | 2.99 |
| 2014 | -0.90 | 0.84 | 0.62 | 1.19 | 0.86 | 0.84 | 0.62 |
| 2015 | -0.59 | 1.13 | 0.96 | 1.27 | 1.03 | 1.13 | 0.96 |
| 2016 | 0.40 | 0.10 | -0.09 | -0.35 | -0.64 | 0.10 | -0.09 |
| 2017 | -0.34 | 1.80 | 1.63 | 1.54 | 1.33 | 1.80 | 1.63 |
| 2018 | 0.60 | 2.29 | 2.12 | 1.94 | 1.71 | 2.29 | 2.12 |
| 2019 | 0.60 | -0.37 | -0.55 | 0.50 | 0.23 | -0.37 | -0.55 |
| 2020 | 0.19 | 1.17 | 1.06 | 1.26 | 1.10 | 1.17 | 1.06 |
| 2021 | -1.84 | 0.47 | 0.36 | -0.11 | -0.25 | 0.47 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.85

- Top 1% of name-days: -41% of the gross P&L (43% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 3.00% against 3.41%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 3.39% (Sharpe 0.79; positive = its names lagged the market); long share -1%. Raw: long 7.84%, short -4.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.91% | 0.54 | 0.37 |
| mid | 7% | 0.25% | 0.10 | 0.32 |
| high | 37% | 1.25% | 0.59 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PUMP@2017-03-17 | PUMP | 0.500% | 14.7% | 525 |
| FLR@2004-01-02 | FLR | -0.473% | -13.9% | 2517 |
| GVA@2004-01-02 | GVA | -0.464% | -13.6% | 2517 |
| CIR@2004-01-02 | CIR | -0.335% | -9.8% | 2454 |
| NTRA@2015-07-02 | NTRA | -0.267% | -7.8% | 838 |
| XON@2013-08-08 |  | 0.234% | 6.9% | 1343 |
| AEGR@2010-10-22 | AEGR | 0.199% | 5.8% | 817 |
| CSC@2004-01-02 |  | -0.199% | -5.8% | 1340 |
| WFR@2004-01-02 | SUNE | -0.189% | -5.5% | 671 |
| TLRY@2018-07-19 | TLRY | 0.187% | 5.5% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.05054 | -41.8% | 2.1107% | 6.2% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.05242 | 39.7% | -2.0831% | -6.1% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.05183 | -33.5% | 1.7368% | 5.1% |  |
| 2020-06-01 | CIR@2004-01-02 | CIR | -0.05272 | 30.2% | -1.5903% | -4.7% |  |
| 2020-03-18 | CIR@2004-01-02 | CIR | -0.04619 | -32.2% | 1.4864% | 4.4% |  |
| 2020-03-18 | PUMP@2017-03-17 | PUMP | -0.05239 | -24.9% | 1.3032% | 3.8% |  |
| 2020-05-26 | CIR@2004-01-02 | CIR | -0.05246 | 23.3% | -1.2236% | -3.6% |  |
| 2020-03-18 | NANO@2004-01-02 | ONTO | -0.04537 | -26.5% | 1.2028% | 3.5% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.03860 | 30.5% | -1.1785% | -3.5% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.02140 | 52.4% | -1.1208% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: -29% of the gross P&L (52% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 3.49% against 3.93%).
- Against the market: long side -0.07% a year (Sharpe -0.03), short side 3.90% (Sharpe 0.68; positive = its names lagged the market); long share -2%. Raw: long 7.80%, short -3.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 3.02% | 0.70 | 0.36 |
| mid | 18% | 0.71% | 0.21 | 0.32 |
| high | 5% | 0.20% | 0.06 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.809% | -20.6% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.732% | 18.6% | 525 |
| BE@2018-07-25 | BE | -0.553% | -14.1% | 547 |
| GVA@2004-01-02 | GVA | -0.526% | -13.4% | 2517 |
| ARC@2004-02-12 | HTH | 0.318% | 8.1% | 2517 |
| DPHC@2019-04-17 | RIDE | 0.314% | 8.0% | 128 |
| XON@2013-08-08 |  | 0.261% | 6.6% | 1343 |
| END@2004-06-15 | END | 0.260% | 6.6% | 291 |
| GME@2004-01-02 | GME | 0.258% | 6.6% | 2285 |
| ESI@2004-01-02 | ESI | 0.253% | 6.4% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.04307 | 64.9% | -2.7939% | -7.1% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.06670 | -41.8% | 2.7856% | 7.1% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.06663 | -33.5% | 2.2328% | 5.7% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.05019 | 39.7% | -1.9942% | -5.1% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.04744 | -41.2% | 1.9527% | 5.0% |  |
| 2020-03-18 | CIR@2004-01-02 | CIR | -0.05812 | -32.2% | 1.8703% | 4.8% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.02967 | -62.3% | 1.8488% | 4.7% |  |
| 2020-03-16 | CIR@2004-01-02 | CIR | -0.06620 | -24.2% | 1.6006% | 4.1% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.03036 | 52.4% | -1.5902% | -4.0% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | -0.05970 | -26.5% | 1.5833% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.35 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **64,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
