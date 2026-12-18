# r2_ea24_surp_carry_next_window__pre_x4_small

EA24: the latest release's SZ (own scale) held from X - 12 to X - 4 only (X: the next fiscal quarter's release date a year earlier + 364 days), ended by any release; the run-up before the expected date; less liquid half (63-session dollar volume rank through t-1).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.76 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 15% / 30% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0034 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / -0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.64 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | 0.01 |
| residual Sharpe after momentum and reversal | 0.76 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.60 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 1.21 | 1.56 |
| P&L t-stat, gross, unsmoothed | 1.41 | 0.05 |
| Sharpe, gross, best-net half-life | 0.80 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.76** | 0.12 | -0.02 | 0.09 |
| unsmoothed (h0) | 0.42 | 0.39 | 0.09 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | -0.09 | 0.03 | 0.00 | -0.06 | 0.26 | 0.03 | 0.09 | 0.09 | -0.13 | -0.12 | 0.04 | -0.06 | 0.06 | 0.11 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.42 | -2.14% | 4.22% | 33.5% |
| 2 | -0.04 | 0.38 | -0.24% | 2.51% | 19.9% |
| 5 | 0.05 | 0.55 | 0.14% | 1.35% | 10.7% |
| 10 | 0.24 | 0.76 | 0.48% | 0.84% | 6.7% |
| 20 | 0.33 | 0.78 | 0.59% | 0.61% | 4.8% |
| 40 | 0.41 | 0.79 | 0.72% | 0.47% | 3.7% |
| 60 | 0.45 | 0.80 | 0.79% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.04 | 0.08 | 0.07 | 0.08 | 0.04 | 0.07 | 0.13 | 0.08 | 0.02 | 0.02 | 0.05 | 0.13 | 0.09 | 0.07 | 0.07 | 0.11 | 0.17 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.07 | 0.82 | 0.52 | 0.77 | -0.10 | 0.82 | 0.52 |
| 2014 | 0.16 | 1.18 | 0.71 | 2.04 | 0.97 | 1.18 | 0.71 |
| 2015 | -0.02 | 1.63 | 1.23 | -0.37 | -1.45 | 1.63 | 1.23 |
| 2016 | -0.03 | -0.23 | -0.59 | -0.62 | -1.60 | -0.23 | -0.59 |
| 2017 | 0.20 | 1.16 | 0.78 | 0.09 | -0.89 | 1.16 | 0.78 |
| 2018 | 0.17 | 1.05 | 0.64 | 0.18 | -0.89 | 1.05 | 0.64 |
| 2019 | -0.12 | -1.44 | -1.83 | 0.48 | -0.35 | -1.44 | -1.83 |
| 2020 | -0.03 | 0.98 | 0.63 | 0.06 | -0.52 | 0.98 | 0.63 |
| 2021 | 0.25 | 2.48 | 2.15 | 2.29 | 1.28 | 2.48 | 2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: 33% of the gross P&L (15% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.21% against 1.41%).
- Against the market: long side 1.51% a year (Sharpe 0.80), short side -0.10% (Sharpe -0.05; positive = its names lagged the market); long share 107%. Raw: long 7.27%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.09% | 0.72 | 0.53 |
| mid | 28% | 0.39% | 0.38 | 0.29 |
| high | -6% | -0.08% | -0.65 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGEN@2004-01-02 | AGEN | 0.088% | 6.3% | 78 |
| PTCT@2013-06-20 | PTCT | 0.074% | 5.2% | 1485 |
| MED@2004-01-02 | MED | 0.071% | 5.0% | 2066 |
| ITCI@2014-01-31 | ITCI | 0.068% | 4.8% | 980 |
| ESPR@2013-06-26 | ESPR | 0.068% | 4.8% | 1733 |
| LPSN@2004-01-02 | LPSN | -0.061% | -4.3% | 2065 |
| QLYS@2012-09-28 | QLYS | 0.060% | 4.2% | 1749 |
| EBIX@2004-01-02 | EBIX | 0.059% | 4.2% | 2063 |
| AGS@2018-01-26 | AGS | 0.058% | 4.2% | 243 |
| FTAI@2015-05-15 | FTAI | -0.058% | -4.1% | 434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00333 | 193.5% | 0.6450% | 4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00215 | 230.9% | 0.4966% | 3.5% |  |
| 2020-02-07 | SVM@2017-05-15 | SVM | 0.01773 | -23.7% | -0.4210% | -3.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00304 | 108.0% | -0.3281% | -2.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00437 | 74.1% | 0.3241% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00182 | 171.6% | -0.3116% | -2.2% |  |
| 2013-10-02 | AF@2004-01-02 | AF | 0.16129 | -1.9% | -0.3070% | -2.2% |  |
| 2014-02-26 | ANIK@2004-01-02 | ANIK | 0.00876 | 33.2% | 0.2906% | 2.1% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | 0.00531 | -53.9% | -0.2862% | -2.0% |  |
| 2015-04-29 | IG@2004-01-02 | IG | 0.00791 | -34.6% | -0.2736% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 81% of the gross P&L (27% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.25% against 2.23%).
- Against the market: long side -0.24% a year (Sharpe -0.05), short side 2.45% (Sharpe 0.52; positive = its names lagged the market); long share -11%. Raw: long 4.26%, short -2.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.71% | 0.15 | 0.39 |
| mid | 68% | 1.51% | 0.46 | 0.20 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCS@2004-01-02 | SCS | -0.483% | -21.7% | 64 |
| FRAN@2011-07-22 | FRAN | -0.464% | -20.8% | 122 |
| MLHR@2004-01-02 | MLKN | 0.440% | 19.7% | 57 |
| DLTH@2015-11-20 | DLTH | 0.410% | 18.4% | 70 |
| EXPR@2010-05-13 | EXPR | 0.382% | 17.2% | 114 |
| GCO@2004-01-02 | GCO | -0.380% | -17.1% | 257 |
| HIBB@2004-01-02 | HIBB | -0.349% | -15.7% | 128 |
| MTSC@2004-01-02 | MTSC | 0.327% | 14.7% | 211 |
| HQY@2014-07-31 | HQY | 0.321% | 14.4% | 83 |
| NAV@2004-01-02 | NAV | 0.294% | 13.2% | 110 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | GIII@2004-01-02 | GIII | 0.10041 | -30.5% | -3.0627% | -13.8% |  |
| 2020-03-12 | MLHR@2004-01-02 | MLHR | -0.14414 | -15.6% | 2.2503% | 10.1% |  |
| 2020-03-16 | HIBB@2004-01-02 | HIBB | 0.13394 | -15.6% | -2.0925% | -9.4% |  |
| 2020-03-16 | CSIQ@2006-11-09 | CSIQ | -0.09828 | -21.2% | 2.0826% | 9.4% |  |
| 2020-03-12 | SCS@2004-01-02 | SCS | 0.14414 | -14.2% | -2.0407% | -9.2% |  |
| 2020-03-12 | GIII@2004-01-02 | GIII | 0.10602 | -18.2% | -1.9318% | -8.7% |  |
| 2020-03-13 | ARCO@2011-04-14 | ARCO | 0.10513 | 17.9% | 1.8825% | 8.5% |  |
| 2020-03-10 | HOME@2016-08-04 | HOME | 0.05852 | 30.3% | 1.7721% | 8.0% |  |
| 2014-03-05 | XOMA@2004-01-02 | XOMA | -0.06378 | -27.8% | 1.7702% | 8.0% |  |
| 2020-03-16 | LE@2014-04-07 | LE | -0.06220 | -27.7% | 1.7206% | 7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.11 | nan |

## Trials

Trials in this window, every evaluation counted: **62,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
