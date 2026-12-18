# r2_ea1_surp_firmz__edlate

EA1 DIAGNOSTIC (decision 2, not tradable): main score on records last edited more than two years after the release.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.56 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 31% / 38% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0090 / 4.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 1.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.70 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.69 |
| residual Sharpe after momentum and reversal | 0.58 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.71 |
| rank IC x 100 | 0.20 | 0.24 |
| IC t-stat | 4.31 | 4.97 |
| P&L t-stat, gross, unsmoothed | 1.55 | 2.10 |
| Sharpe, gross, best-net half-life | 0.60 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.61 | **0.58** | 0.08 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.47 | 0.45 | 0.08 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.09 | 0.10 | 0.00 | -0.06 | 0.23 | -0.05 | 0.17 | 0.11 | -0.17 | -0.11 | -0.04 | -0.07 | 0.14 | 0.11 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.47 | -0.62% | 2.21% | 17.6% |
| 2 | 0.15 | 0.61 | 0.54% | 1.35% | 10.7% |
| 5 | 0.13 | 0.48 | 0.42% | 0.89% | 7.0% |
| 10 | 0.16 | 0.44 | 0.48% | 0.65% | 5.1% |
| 20 | 0.20 | 0.45 | 0.61% | 0.51% | 4.1% |
| 40 | 0.30 | 0.52 | 0.93% | 0.43% | 3.4% |
| 60 | 0.39 | 0.60 | 1.20% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.20 | 0.19 | 0.20 | 0.19 | 0.22 | 0.20 | 0.19 | 0.16 | 0.19 | 0.20 | 0.18 | 0.17 | 0.20 | 0.21 | 0.21 | 0.19 | 0.18 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.57 | -0.89 | 0.03 | -0.38 | -0.58 | -0.75 |
| 2013 | 0.36 | 2.05 | 0.86 | 2.29 | 0.81 | 0.65 | 0.12 |
| 2014 | 0.29 | 2.48 | 1.24 | 2.75 | 1.11 | 2.10 | 1.64 |
| 2015 | 0.34 | 1.11 | 0.44 | 1.14 | 0.33 | 1.66 | 1.34 |
| 2016 | -0.07 | -2.04 | -2.65 | -1.14 | -1.96 | -1.21 | -1.50 |
| 2017 | 0.29 | 1.13 | 0.62 | 0.78 | 0.08 | 0.63 | 0.41 |
| 2018 | 0.10 | -0.38 | -0.90 | 0.01 | -0.67 | 0.71 | 0.45 |
| 2019 | -0.01 | 0.22 | -0.30 | -1.11 | -1.74 | -0.48 | -0.69 |
| 2020 | 0.29 | 1.94 | 1.57 | 1.64 | 1.09 | 1.02 | 0.86 |
| 2021 | 0.39 | 1.16 | 0.89 | 0.77 | 0.33 | 1.89 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.61

- Top 1% of name-days: 20% of the gross P&L (31% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.91% against 2.12%).
- Against the market: long side 0.45% a year (Sharpe 0.15), short side 1.67% (Sharpe 0.53; positive = its names lagged the market); long share 21%. Raw: long 8.17%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.54% | 0.22 | 0.28 |
| mid | 45% | 0.96% | 0.44 | 0.28 |
| high | 29% | 0.63% | 0.27 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PAMT@2012-03-22 | HEAR | 0.319% | 15.0% | 825 |
| GEB@2004-01-02 | INO | -0.300% | -14.1% | 1246 |
| MSTR@2004-01-02 | MSTR | -0.257% | -12.1% | 2348 |
| RHI@2004-01-02 | RHI | 0.244% | 11.5% | 2064 |
| SCHN@2004-01-02 | SCHN | 0.215% | 10.1% | 2364 |
| MXL@2010-03-24 | MXL | 0.208% | 9.8% | 1519 |
| DTIL@2019-03-28 | DTIL | 0.191% | 9.0% | 371 |
| ABCB@2004-01-02 | ABCB | 0.184% | 8.6% | 1479 |
| ELF@2016-09-22 | ELF | -0.179% | -8.4% | 570 |
| OMAM@2014-10-09 | BSIG | 0.178% | 8.4% | 1060 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.11948 | 17.6% | -2.1062% | -9.9% |  |
| 2021-01-19 | DTIL@2019-03-28 | DTIL | 0.04570 | 29.6% | 1.3509% | 6.4% |  |
| 2020-10-22 | UCBI@2004-01-02 | UCBI | 0.14334 | 8.6% | 1.2259% | 5.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00597 | 199.7% | 1.1915% | 5.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00652 | 168.1% | -1.0957% | -5.2% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01531 | -62.3% | 0.9541% | 4.5% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | 0.03434 | -27.8% | -0.9534% | -4.5% |  |
| 2021-02-08 | MSTR@2004-01-02 | MSTR | -0.03253 | 29.2% | -0.9485% | -4.5% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.05905 | -15.2% | 0.8964% | 4.2% |  |
| 2021-04-23 | GEB@2004-01-02 | INO | 0.03373 | -25.0% | -0.8424% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -31% of the gross P&L (23% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.63% against 1.83%).
- Against the market: long side 0.71% a year (Sharpe 0.21), short side 1.11% (Sharpe 0.32; positive = its names lagged the market); long share 39%. Raw: long 7.97%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.01 | 0.27 |
| mid | 46% | 0.84% | 0.33 | 0.28 |
| high | 53% | 0.97% | 0.40 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RHI@2004-01-02 | RHI | 0.243% | 13.3% | 1169 |
| PAMT@2012-03-22 | HEAR | 0.241% | 13.2% | 543 |
| GEB@2004-01-02 | INO | -0.230% | -12.6% | 873 |
| AXK@2004-01-02 | AXDX | 0.221% | 12.1% | 714 |
| RIMM@2004-01-02 | BB | -0.215% | -11.7% | 746 |
| AAVL@2014-07-31 | ADVM | 0.203% | 11.1% | 245 |
| MXL@2010-03-24 | MXL | 0.201% | 11.0% | 1008 |
| MSTR@2004-01-02 | MSTR | -0.200% | -10.9% | 1427 |
| ELF@2016-09-22 | ELF | -0.190% | -10.4% | 405 |
| ABCB@2004-01-02 | ABCB | 0.187% | 10.2% | 1008 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.11948 | 17.6% | -2.1062% | -11.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00952 | 199.7% | 1.9013% | 10.4% |  |
| 2015-07-14 | VNCE@2013-11-22 | VNCE | 0.07332 | -18.7% | -1.3733% | -7.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00768 | 168.1% | -1.2909% | -7.1% |  |
| 2020-10-22 | UCBI@2004-01-02 | UCBI | 0.14334 | 8.6% | 1.2259% | 6.7% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | 0.03841 | -27.8% | -1.0665% | -5.8% |  |
| 2021-10-11 | SHLL@2019-04-22 | HYLN | 0.08632 | -11.8% | -1.0155% | -5.6% |  |
| 2018-10-12 | SGH@2017-05-24 | SGH | 0.11526 | 8.2% | 0.9412% | 5.2% |  |
| 2020-07-13 | AAVL@2014-07-31 | ADVM | -0.11664 | -8.0% | 0.9388% | 5.1% |  |
| 2020-07-13 | ELF@2016-09-22 | ELF | 0.24260 | -3.7% | -0.8949% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.27 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **13,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
