# r2_fc63_asset_growth_by_funding__cfo_large

__cfo in the larger half by market cap (previous session); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -165% / 18% / 48% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 5.10 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 5.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.13 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.13 |
| residual Sharpe after momentum and reversal | 0.26 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.20 |
| rank IC x 100 | 0.28 | 0.30 |
| IC t-stat | 5.10 | 4.66 |
| P&L t-stat, gross, unsmoothed | 0.51 | 0.37 |
| Sharpe, gross, best-net half-life | 0.21 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.26** | 0.05 | -0.07 | 0.03 |
| unsmoothed (h0) | 0.17 | 0.17 | 0.06 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | -0.17 | 0.08 | 0.02 | -0.19 | 0.05 | 0.11 | -0.01 | 0.11 | -0.10 | -0.13 | 0.15 | -0.18 | -0.01 | 0.16 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.17 | -0.56% | 0.68% | 5.4% |
| 2 | -0.19 | 0.14 | -0.40% | 0.45% | 3.5% |
| 5 | -0.20 | 0.10 | -0.42% | 0.39% | 3.1% |
| 10 | -0.19 | 0.09 | -0.41% | 0.35% | 2.8% |
| 20 | -0.17 | 0.10 | -0.36% | 0.31% | 2.5% |
| 40 | -0.12 | 0.15 | -0.24% | 0.28% | 2.2% |
| 60 | -0.06 | 0.21 | -0.11% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.24 | 0.24 | 0.23 | 0.24 | 0.24 | 0.24 | 0.25 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.22 | 0.23 | 0.23 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.02 | -0.32 | -0.53 | -1.05 | -0.02 | -0.32 |
| 2013 | -0.04 | -0.64 | -0.94 | -0.85 | -1.37 | -0.64 | -0.94 |
| 2014 | 0.31 | 0.80 | 0.49 | 0.64 | 0.14 | 0.80 | 0.49 |
| 2015 | 0.48 | 0.93 | 0.66 | 0.97 | 0.52 | 0.93 | 0.66 |
| 2016 | 0.08 | -0.16 | -0.43 | 0.09 | -0.34 | -0.16 | -0.43 |
| 2017 | 0.51 | 0.70 | 0.32 | 0.36 | -0.23 | 0.70 | 0.32 |
| 2018 | 0.46 | -0.12 | -0.41 | -0.19 | -0.63 | -0.12 | -0.41 |
| 2019 | 0.05 | -1.90 | -2.19 | -1.28 | -1.74 | -1.90 | -2.19 |
| 2020 | 0.13 | -0.16 | -0.38 | -0.30 | -0.65 | -0.16 | -0.38 |
| 2021 | 0.72 | 2.12 | 1.91 | 2.24 | 1.86 | 2.12 | 1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -165% of the gross P&L (18% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.49% against 0.41%).
- Against the market: long side 0.72% a year (Sharpe 0.24), short side -0.30% (Sharpe -0.10; positive = its names lagged the market); long share 170%. Raw: long 8.58%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.12% | 0.51 | 0.03 |
| mid | 47% | 0.19% | 0.19 | 0.32 |
| high | 24% | 0.10% | 0.06 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | 0.183% | 45.1% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.141% | -34.8% | 2478 |
| CVNA@2017-04-28 | CVNA | -0.117% | -28.7% | 855 |
| Z@2011-07-20 | Z | -0.110% | -27.0% | 2119 |
| VEEV@2013-10-16 | VEEV | 0.108% | 26.5% | 1775 |
| TDG@2006-03-15 | TDG | -0.101% | -24.8% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.097% | 23.9% | 2517 |
| ANET@2014-06-06 | ANET | 0.094% | 23.2% | 1611 |
| MKTX@2004-11-05 | MKTX | 0.092% | 22.7% | 1737 |
| LULU@2007-07-30 | LULU | 0.088% | 21.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00467 | 66.3% | 0.3100% | 7.6% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00457 | -59.7% | 0.2725% | 6.7% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.00606 | -44.6% | 0.2707% | 6.7% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00474 | 55.4% | -0.2622% | -6.5% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00388 | -66.0% | 0.2563% | 6.3% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00486 | -50.5% | 0.2454% | 6.0% |  |
| 2020-03-24 | CVNA@2017-04-28 | CVNA | -0.00507 | 43.0% | -0.2184% | -5.4% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00334 | 63.2% | -0.2110% | -5.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00071 | 295.4% | -0.2105% | -5.2% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.00645 | 32.4% | 0.2087% | 5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -291% of the gross P&L (12% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.52% against 0.36%).
- Against the market: long side 0.74% a year (Sharpe 0.22), short side -0.37% (Sharpe -0.12; positive = its names lagged the market); long share 202%. Raw: long 8.62%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.08% | 0.22 | 0.03 |
| mid | 49% | 0.18% | 0.16 | 0.33 |
| high | 30% | 0.11% | 0.06 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.183% | -50.5% | 2238 |
| ALGN@2004-01-02 | ALGN | 0.151% | 41.7% | 2153 |
| CVNA@2017-04-28 | CVNA | -0.117% | -32.2% | 855 |
| Z@2011-07-20 | Z | -0.103% | -28.3% | 1471 |
| ETSY@2015-04-16 | ETSY | -0.099% | -27.2% | 908 |
| VEEV@2013-10-16 | VEEV | 0.097% | 26.8% | 1775 |
| NKTR@2004-01-02 | NKTR | -0.093% | -25.7% | 372 |
| SQ@2015-11-19 | SQ | -0.087% | -24.0% | 1145 |
| DXCM@2005-04-14 | DXCM | 0.085% | 23.3% | 1908 |
| MKTX@2004-11-05 | MKTX | 0.084% | 23.2% | 1713 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-22 | STMP@2004-01-02 | STMP | 0.00632 | -57.8% | -0.3651% | -10.1% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00523 | 66.3% | 0.3471% | 9.6% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00661 | -50.5% | 0.3337% | 9.2% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.00738 | 42.6% | -0.3146% | -8.7% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.00571 | -47.8% | -0.2733% | -7.5% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00403 | -66.0% | 0.2661% | 7.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00236 | 112.2% | -0.2648% | -7.3% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00456 | 56.9% | -0.2594% | -7.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00333 | 74.3% | -0.2472% | -6.8% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00398 | -59.7% | 0.2375% | 6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.32 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **89,049**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
