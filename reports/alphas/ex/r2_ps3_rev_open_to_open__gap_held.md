# r2_ps3_rev_open_to_open__gap_held

Minus z_on(t) where the open -> 15:30 move of t went the gap's way (the gap held or extended by 15:30), neutral elsewhere.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.09 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 15% / -9% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 3.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 3.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.29 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -2.04% |
| daily turnover | 14.5% |
| cost-model cost a year | 5.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.09% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.34 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.49 | 0.19 |
| residual Sharpe after momentum and reversal | 0.09 | -0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.38 |
| rank IC x 100 | 0.47 | 0.56 |
| IC t-stat | 3.90 | 3.54 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.66 |
| Sharpe, gross, best-net half-life | 0.01 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.37 |
| best-net half-life | 40 | 40 |
| style R² | 0.70 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.58 | **0.09** | -0.05 | 0.59 | 0.49 |
| unsmoothed (h0) | 0.49 | 0.30 | 0.01 | 0.23 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.29 | -0.05 | -0.07 | 0.06 | 0.10 | -0.67 | -0.38 | -0.27 | -0.30 | 0.31 | 0.37 | 0.25 | 0.26 | -0.21 | 0.70 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.59 | 0.49 | -19.79% | 21.28% | 168.9% |
| 2 | -2.29 | 0.58 | -7.26% | 8.85% | 70.2% |
| 5 | -1.30 | 0.48 | -4.13% | 5.41% | 42.9% |
| 10 | -0.84 | 0.40 | -2.68% | 3.70% | 29.4% |
| 20 | -0.62 | 0.21 | -2.09% | 2.55% | 20.3% |
| 40 | -0.57 | 0.01 | -2.04% | 1.82% | 14.5% |
| 60 | -0.58 | -0.10 | -2.18% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.03 | -0.03 | 0.05 | -0.20 | -0.21 | -0.15 | -0.06 | -0.06 | -0.08 | -0.12 | -0.09 | 0.11 | 0.08 | -0.15 | -0.16 | -0.08 | 0.07 | 0.01 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 1.20 | -4.71 | -1.08 | -12.33 | 1.27 | 0.24 |
| 2013 | 0.17 | 0.17 | -5.62 | -0.43 | -11.45 | -0.66 | -1.61 |
| 2014 | 0.76 | -0.57 | -4.66 | 0.05 | -8.12 | -0.77 | -1.53 |
| 2015 | 0.88 | 0.43 | -3.16 | 1.21 | -6.76 | -1.05 | -1.53 |
| 2016 | 0.93 | 1.33 | -2.41 | 1.77 | -4.45 | 1.59 | 0.73 |
| 2017 | 0.64 | 0.05 | -4.82 | 0.84 | -8.44 | -0.35 | -1.15 |
| 2018 | 0.30 | 2.78 | -2.33 | 1.64 | -7.28 | 1.09 | 0.20 |
| 2019 | 0.25 | -1.09 | -5.09 | -0.42 | -8.76 | 1.13 | 0.28 |
| 2020 | 0.41 | 1.12 | -0.16 | 0.09 | -2.88 | -0.24 | -0.52 |
| 2021 | 0.58 | 0.65 | -1.62 | 1.15 | -3.59 | -0.34 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.58

- Top 1% of name-days: 26% of the gross P&L (15% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.89% against 1.84%).
- Against the market: long side 0.55% a year (Sharpe 0.31), short side 1.29% (Sharpe 0.81; positive = its names lagged the market); long share 30%. Raw: long 8.43%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.60% | 0.50 | 0.33 |
| mid | 43% | 0.78% | 0.51 | 0.34 |
| high | 25% | 0.45% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.043% | -2.4% | 2223 |
| IPOA@2017-09-29 | SPCE | -0.042% | -2.3% | 545 |
| SEAS@2013-04-19 | SEAS | -0.041% | -2.3% | 1932 |
| OSTK@2004-01-02 | OSTK | -0.037% | -2.0% | 2178 |
| HNI@2004-01-02 | HNI | 0.034% | 1.8% | 2517 |
| HTI@2004-11-01 | HALO | -0.033% | -1.8% | 2517 |
| OMER@2009-10-08 | OMER | -0.032% | -1.7% | 1742 |
| KPTI@2013-11-06 | KPTI | 0.031% | 1.7% | 1678 |
| LBIO@2015-02-26 | IOVA | 0.031% | 1.7% | 946 |
| NTLA@2016-05-06 | NTLA | -0.029% | -1.6% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00197 | 134.8% | -0.2655% | -1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00195 | 124.5% | 0.2433% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2239% | -1.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00361 | 57.0% | 0.2057% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00171 | 119.6% | 0.2045% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00070 | 281.1% | -0.1970% | -1.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00332 | -57.8% | 0.1920% | 1.0% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00286 | 61.6% | -0.1763% | -1.0% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.00561 | 30.8% | -0.1726% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00138 | 121.7% | 0.1679% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -28% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.87% against 1.74%).
- Against the market: long side -0.04% a year (Sharpe -0.02), short side 1.78% (Sharpe 0.93; positive = its names lagged the market); long share -2%. Raw: long 7.85%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.74% | 0.48 | 0.33 |
| mid | 51% | 0.89% | 0.51 | 0.34 |
| high | 7% | 0.12% | 0.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.069% | -4.0% | 1095 |
| PCG@2004-01-02 | PCG | -0.063% | -3.6% | 1188 |
| BAS@2005-12-09 | BAS | -0.060% | -3.4% | 666 |
| GES@2004-01-02 | GES | 0.058% | 3.3% | 1214 |
| SEAS@2013-04-19 | SEAS | -0.053% | -3.0% | 906 |
| LE@2014-04-07 | LE | 0.051% | 2.9% | 825 |
| ACAD@2004-05-27 | ACAD | -0.048% | -2.7% | 1048 |
| OMER@2009-10-08 | OMER | -0.047% | -2.7% | 800 |
| Z@2011-07-20 | Z | -0.044% | -2.5% | 1129 |
| HNI@2004-01-02 | HNI | 0.043% | 2.5% | 1234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00373 | 134.8% | -0.5032% | -2.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00282 | 124.5% | 0.3509% | 2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00106 | 281.1% | -0.2986% | -1.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00500 | 57.0% | 0.2850% | 1.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00503 | 55.7% | -0.2798% | -1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00228 | 119.6% | 0.2732% | 1.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00440 | 61.6% | -0.2709% | -1.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00335 | 80.4% | 0.2696% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00116 | 230.9% | -0.2690% | -1.5% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00373 | -68.0% | -0.2533% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.40 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **6,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
