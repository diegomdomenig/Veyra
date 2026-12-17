# r2_ps3_rev_open_to_open__gap_held

Minus z_on(t) where the open -> 15:30 move of t went the gap's way (the gap held or extended by 15:30), neutral elsewhere.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.14 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.64 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 15% / -8% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 3.78 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.25 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.54 |
| annual return, net of 5 bps | -1.92% |
| daily turnover | 14.5% |
| cost-model cost a year | 5.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 0.24% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.36 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.19 |
| residual Sharpe after momentum and reversal | 0.14 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.40 |
| rank IC x 100 | 0.46 | 0.56 |
| IC t-stat | 3.78 | 3.48 |
| P&L t-stat, gross, unsmoothed | 1.31 | 0.66 |
| Sharpe, gross, best-net half-life | 0.05 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.37 |
| best-net half-life | 40 | 40 |
| style R² | 0.71 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.60 | **0.14** | -0.05 | 0.60 | 0.49 |
| unsmoothed (h0) | 0.48 | 0.29 | 0.01 | 0.24 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.29 | -0.04 | -0.06 | 0.05 | 0.07 | -0.69 | -0.38 | -0.29 | -0.29 | 0.26 | 0.36 | 0.25 | 0.14 | -0.23 | 0.71 | -1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.59 | 0.48 | -19.84% | 21.28% | 168.9% |
| 2 | -2.25 | 0.60 | -7.18% | 8.85% | 70.2% |
| 5 | -1.26 | 0.51 | -4.02% | 5.40% | 42.9% |
| 10 | -0.81 | 0.43 | -2.58% | 3.70% | 29.4% |
| 20 | -0.60 | 0.25 | -1.99% | 2.56% | 20.3% |
| 40 | -0.54 | 0.05 | -1.92% | 1.83% | 14.5% |
| 60 | -0.55 | -0.06 | -2.02% | 1.55% | 12.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.04 | -0.04 | 0.05 | -0.20 | -0.21 | -0.15 | -0.05 | -0.04 | -0.08 | -0.13 | -0.09 | 0.11 | 0.09 | -0.18 | -0.15 | -0.10 | 0.06 | 0.00 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 1.35 | -4.56 | -0.97 | -12.14 | 1.21 | 0.19 |
| 2013 | 0.25 | 0.30 | -5.48 | -0.34 | -11.34 | -0.42 | -1.39 |
| 2014 | 0.79 | -0.44 | -4.58 | 0.12 | -8.05 | -0.51 | -1.29 |
| 2015 | 0.85 | 0.45 | -3.20 | 1.02 | -7.02 | -0.97 | -1.46 |
| 2016 | 0.87 | 1.26 | -2.49 | 1.68 | -4.56 | 1.55 | 0.67 |
| 2017 | 0.61 | -0.01 | -4.97 | 0.70 | -8.61 | -0.28 | -1.09 |
| 2018 | 0.29 | 2.77 | -2.33 | 1.65 | -7.34 | 0.96 | 0.08 |
| 2019 | 0.25 | -1.02 | -5.05 | -0.37 | -8.67 | 1.03 | 0.20 |
| 2020 | 0.35 | 1.11 | -0.16 | 0.05 | -2.90 | -0.26 | -0.54 |
| 2021 | 0.63 | 0.68 | -1.57 | 1.18 | -3.49 | -0.25 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.60

- Top 1% of name-days: 30% of the gross P&L (15% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.97% against 1.92%).
- Against the market: long side 0.58% a year (Sharpe 0.33), short side 1.34% (Sharpe 0.83; positive = its names lagged the market); long share 30%. Raw: long 8.43%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.70% | 0.58 | 0.34 |
| mid | 41% | 0.78% | 0.52 | 0.33 |
| high | 22% | 0.43% | 0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOA@2017-09-29 | SPCE | -0.041% | -2.2% | 545 |
| SEAS@2013-04-19 | SEAS | -0.039% | -2.0% | 1932 |
| ASPS@2009-08-10 | ASPS | -0.037% | -2.0% | 2180 |
| OSTK@2004-01-02 | OSTK | -0.036% | -1.9% | 2178 |
| HTI@2004-11-01 | HALO | -0.034% | -1.8% | 2517 |
| HNI@2004-01-02 | HNI | 0.033% | 1.7% | 2517 |
| KPTI@2013-11-06 | KPTI | 0.032% | 1.7% | 1696 |
| LBIO@2015-02-26 | IOVA | 0.031% | 1.6% | 946 |
| OMER@2009-10-08 | OMER | -0.030% | -1.6% | 1742 |
| NTLA@2016-05-06 | NTLA | -0.029% | -1.5% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00192 | 134.8% | -0.2587% | -1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00190 | 124.5% | 0.2365% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2138% | -1.1% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00362 | 57.0% | 0.2063% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00170 | 119.6% | 0.2029% | 1.1% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00070 | 281.1% | -0.1964% | -1.0% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00327 | -57.8% | 0.1889% | 1.0% |  |
| 2014-01-10 | ICPT@2004-01-02 | ICPT | -0.00283 | 61.6% | -0.1743% | -0.9% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.00541 | 30.8% | -0.1664% | -0.9% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | 0.00442 | 37.5% | 0.1658% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -33% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.82% against 1.69%).
- Against the market: long side -0.10% a year (Sharpe -0.05), short side 1.78% (Sharpe 0.93; positive = its names lagged the market); long share -6%. Raw: long 7.76%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.75% | 0.49 | 0.34 |
| mid | 48% | 0.81% | 0.47 | 0.33 |
| high | 8% | 0.13% | 0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | -0.063% | -3.8% | 1188 |
| ASPS@2009-08-10 | ASPS | -0.059% | -3.5% | 1095 |
| BAS@2005-12-09 | BAS | -0.057% | -3.4% | 671 |
| GES@2004-01-02 | GES | 0.057% | 3.4% | 1215 |
| LE@2014-04-07 | LE | 0.051% | 3.0% | 832 |
| SEAS@2013-04-19 | SEAS | -0.050% | -2.9% | 908 |
| ACAD@2004-05-27 | ACAD | -0.046% | -2.7% | 1048 |
| HNI@2004-01-02 | HNI | 0.044% | 2.6% | 1235 |
| Z@2011-07-20 | Z | -0.043% | -2.6% | 1129 |
| OMER@2009-10-08 | OMER | -0.042% | -2.5% | 802 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00368 | 134.8% | -0.4964% | -2.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00278 | 124.5% | 0.3459% | 2.1% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00107 | 281.1% | -0.2998% | -1.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00510 | 57.0% | 0.2904% | 1.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00488 | 55.7% | -0.2715% | -1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00226 | 119.6% | 0.2709% | 1.6% |  |
| 2014-01-10 | ICPT@2004-01-02 | ICPT | -0.00436 | 61.6% | -0.2689% | -1.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00328 | 80.4% | 0.2637% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 230.9% | -0.2576% | -1.5% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00369 | -68.0% | -0.2509% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.38 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **1,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
