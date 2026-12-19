# r2_an57_bk_skill_rc__h5

As main with the skill measured over k'+1 .. k'+5.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 20% / 37% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.55 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.55 |
| residual Sharpe after momentum and reversal | 0.43 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.60 |
| rank IC x 100 | 0.11 | 0.16 |
| IC t-stat | 2.37 | 3.40 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.81 |
| Sharpe, gross, best-net half-life | 0.57 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.43** | 0.13 | 0.03 | 0.10 |
| unsmoothed (h0) | 0.56 | 0.50 | 0.11 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.04 | 0.03 | 0.08 | 0.00 | -0.08 | 0.31 | -0.08 | 0.08 | -0.01 | -0.18 | -0.12 | -0.08 | -0.08 | 0.06 | 0.17 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.56 | -0.50% | 1.74% | 13.8% |
| 2 | -0.11 | 0.48 | -0.27% | 1.23% | 9.7% |
| 5 | -0.03 | 0.48 | -0.07% | 0.99% | 7.8% |
| 10 | -0.02 | 0.44 | -0.05% | 0.79% | 6.3% |
| 20 | -0.01 | 0.41 | -0.02% | 0.61% | 4.8% |
| 40 | 0.11 | 0.50 | 0.21% | 0.47% | 3.8% |
| 60 | 0.20 | 0.57 | 0.35% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.07 | 0.08 | 0.09 | 0.07 | 0.05 | 0.03 | 0.03 | 0.02 | 0.05 | 0.02 | 0.04 | 0.03 | 0.04 | 0.05 | 0.04 | 0.02 | 0.04 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.50 | 0.07 | -0.01 | -0.85 | 0.50 | 0.07 |
| 2013 | 0.29 | 1.42 | 0.96 | 2.55 | 1.67 | 1.42 | 0.96 |
| 2014 | 0.09 | 1.62 | 1.23 | 1.19 | 0.37 | 1.62 | 1.23 |
| 2015 | 0.10 | 0.83 | 0.40 | 2.62 | 1.86 | 0.83 | 0.40 |
| 2016 | 0.31 | -1.49 | -1.86 | -0.40 | -1.22 | -1.49 | -1.86 |
| 2017 | 0.06 | 1.41 | 0.94 | 0.07 | -0.80 | 1.41 | 0.94 |
| 2018 | -0.07 | -0.14 | -0.57 | -1.00 | -1.75 | -0.14 | -0.57 |
| 2019 | 0.10 | 0.12 | -0.32 | -0.50 | -1.31 | 0.12 | -0.32 |
| 2020 | -0.06 | -0.05 | -0.34 | -0.06 | -0.65 | -0.05 | -0.34 |
| 2021 | 0.19 | 1.90 | 1.62 | 1.28 | 0.71 | 1.90 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 7% of the gross P&L (20% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.06% against 1.02%).
- Against the market: long side 0.81% a year (Sharpe 0.58), short side 0.16% (Sharpe 0.11; positive = its names lagged the market); long share 83%. Raw: long 8.68%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.05% | 0.07 | 0.18 |
| mid | 8% | 0.08% | 0.09 | 0.32 |
| high | 86% | 0.88% | 0.67 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.282% | 27.6% | 464 |
| AVII@2004-01-02 | SRPT | -0.093% | -9.1% | 2195 |
| FB@2012-05-18 | FB | 0.090% | 8.8% | 2162 |
| SNAP@2017-03-02 | SNAP | 0.086% | 8.4% | 967 |
| TDSC@2004-01-02 | DDD | 0.075% | 7.3% | 2296 |
| PLUG@2004-01-02 | PLUG | 0.072% | 7.0% | 381 |
| APHA@2018-11-02 |  | -0.068% | -6.6% | 102 |
| PCYC@2004-01-02 |  | -0.066% | -6.4% | 857 |
| W@2014-10-02 | W | -0.063% | -6.2% | 1574 |
| NTAP@2004-01-02 | NTAP | 0.062% | 6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.01021 | 62.5% | 0.6385% | 6.3% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.01173 | 29.6% | 0.3472% | 3.4% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00505 | 65.0% | -0.3278% | -3.2% |  |
| 2020-05-11 | NVAX@2004-01-02 | NVAX | 0.01035 | 30.8% | 0.3190% | 3.1% |  |
| 2020-04-20 | NVAX@2004-01-02 | NVAX | 0.01205 | 24.7% | 0.2980% | 2.9% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.01191 | 25.0% | 0.2978% | 2.9% |  |
| 2020-05-18 | NVAX@2004-01-02 | NVAX | 0.00963 | 30.6% | 0.2941% | 2.9% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.01382 | 19.7% | -0.2729% | -2.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00278 | 97.6% | -0.2712% | -2.7% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00415 | 60.5% | 0.2510% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: -34% of the gross P&L (14% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.50% against 1.49%).
- Against the market: long side 1.29% a year (Sharpe 0.63), short side 0.19% (Sharpe 0.08; positive = its names lagged the market); long share 87%. Raw: long 9.17%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.09% | 0.07 | 0.16 |
| mid | 30% | 0.45% | 0.27 | 0.31 |
| high | 64% | 0.95% | 0.49 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 | BCEI | 0.145% | 9.8% | 218 |
| TLRY@2018-07-19 | TLRY | 0.138% | 9.3% | 245 |
| NVAX@2004-01-02 | NVAX | 0.131% | 8.8% | 180 |
| OXY@2004-01-02 | OXY | -0.127% | -8.6% | 1136 |
| TRGP@2010-12-07 | TRGP | 0.116% | 7.8% | 1089 |
| MWK@2019-06-12 | ATER | -0.111% | -7.4% | 42 |
| PLUG@2004-01-02 | PLUG | 0.108% | 7.2% | 164 |
| SAVE@2011-05-26 | SAVE | -0.108% | -7.2% | 1008 |
| SNAP@2017-03-02 | SNAP | 0.107% | 7.2% | 606 |
| XEC@2004-01-02 |  | 0.099% | 6.7% | 923 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00833 | 130.4% | -1.0860% | -7.3% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.01367 | -46.1% | -0.6308% | -4.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00873 | 70.0% | 0.6115% | 4.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00612 | -92.8% | 0.5674% | 3.8% | yes |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00883 | -54.2% | 0.4781% | 3.2% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00821 | -53.5% | 0.4395% | 3.0% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00839 | 52.4% | -0.4393% | -3.0% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.01477 | 28.7% | -0.4238% | -2.8% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00865 | 48.9% | -0.4235% | -2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00386 | 103.9% | 0.4015% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.11 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **93,389**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
