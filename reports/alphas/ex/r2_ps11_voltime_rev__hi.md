# r2_ps11_voltime_rev__hi

PS11 main only after heavy volume (av_5 > 0.5), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.57** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.17 / -0.53 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 145% / 30% / -14% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.53 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -2.45 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 17.5% |
| cost-model cost a year | 7.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.32% / 1.71% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.42 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.02 | -0.16 |
| residual Sharpe after momentum and reversal | 0.17 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.46 |
| rank IC x 100 | -0.09 | -0.08 |
| IC t-stat | -1.53 | -1.35 |
| P&L t-stat, gross, unsmoothed | -0.06 | -0.47 |
| Sharpe, gross, best-net half-life | 0.53 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.36 |
| best-net half-life | 10 | 10 |
| style R² | 0.36 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.57 | **0.17** | -0.08 | 0.56 | 0.44 |
| unsmoothed (h0) | -0.02 | -0.53 | -0.02 | 0.77 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.26 | 0.02 | -0.07 | 0.04 | 0.16 | -0.22 | -0.50 | -0.02 | -0.21 | 0.10 | 0.18 | 0.13 | 0.05 | -0.01 | 0.36 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.67 | -0.02 | -13.67% | 13.31% | 105.6% |
| 2 | -1.24 | 0.34 | -5.10% | 6.23% | 49.4% |
| 5 | -0.61 | 0.57 | -1.95% | 3.55% | 28.2% |
| 10 | -0.40 | 0.53 | -1.06% | 2.21% | 17.5% |
| 20 | -0.43 | 0.27 | -1.03% | 1.42% | 11.2% |
| 40 | -0.51 | 0.02 | -1.21% | 1.02% | 8.1% |
| 60 | -0.53 | -0.06 | -1.31% | 0.90% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.06 | -0.05 | -0.05 | -0.02 | 0.03 | -0.00 | -0.06 | -0.06 | -0.11 | -0.01 | 0.04 | 0.08 | 0.06 | 0.03 | 0.08 | 0.05 | 0.06 | 0.06 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 2.04 | 0.39 | 2.21 | -1.82 | 1.81 | 0.64 |
| 2013 | -0.18 | -1.22 | -3.15 | -1.77 | -6.00 | -1.17 | -2.60 |
| 2014 | -0.02 | 0.09 | -1.44 | -1.29 | -4.99 | -0.34 | -1.50 |
| 2015 | -0.16 | -0.38 | -1.80 | -0.51 | -3.73 | -0.31 | -1.37 |
| 2016 | -0.27 | -0.84 | -2.33 | -1.02 | -4.23 | -0.57 | -1.73 |
| 2017 | -0.23 | 0.59 | -1.06 | -1.50 | -4.94 | 1.10 | -0.12 |
| 2018 | 0.25 | 1.52 | -0.08 | 2.13 | -1.30 | 0.66 | -0.55 |
| 2019 | -0.10 | 0.45 | -0.89 | -0.08 | -3.03 | 0.39 | -0.71 |
| 2020 | 0.04 | 1.13 | 0.51 | 0.73 | -0.69 | 1.15 | 0.63 |
| 2021 | -0.14 | 1.42 | 0.47 | -0.16 | -2.19 | 1.41 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.57

- Top 1% of name-days: 145% of the gross P&L (30% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.86% against 1.85%).
- Against the market: long side -0.34% a year (Sharpe -0.14), short side 2.18% (Sharpe 0.74; positive = its names lagged the market); long share -18%. Raw: long 7.50%, short -5.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.62% | 0.38 | 0.35 |
| mid | 11% | 0.21% | 0.12 | 0.36 |
| high | 55% | 1.02% | 0.68 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.133% | -7.2% | 2178 |
| RETA@2016-05-26 | RETA | -0.128% | -6.9% | 838 |
| SGMS@2004-01-02 | SGMS | -0.103% | -5.6% | 2517 |
| INHX@2004-06-04 |  | 0.094% | 5.1% | 38 |
| GPRO@2014-06-26 | GPRO | 0.091% | 4.9% | 1182 |
| EROS@2013-11-13 | EROS | -0.091% | -4.9% | 946 |
| MOXC@2016-11-15 | MOXC | 0.086% | 4.7% | 85 |
| SI@2019-11-07 | SI | -0.077% | -4.1% | 232 |
| IMMU@2004-01-02 |  | 0.076% | 4.1% | 924 |
| MVIS@2004-01-02 | MVIS | -0.074% | -4.0% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00639 | 140.1% | 0.8954% | 4.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00616 | 112.4% | -0.6928% | -3.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00568 | 121.7% | 0.6916% | 3.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00515 | 99.8% | 0.5141% | 2.8% |  |
| 2019-10-03 | GPRO@2014-06-26 | GPRO | -0.02685 | -19.0% | 0.5103% | 2.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00624 | -81.2% | 0.5062% | 2.7% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00519 | 96.0% | -0.4984% | -2.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00587 | -84.5% | 0.4962% | 2.7% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00622 | -75.9% | 0.4718% | 2.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00644 | 71.6% | -0.4607% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -154% of the gross P&L (13% of the absolute contributions); top 10 names: 252%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.21% against -0.11%).
- Against the market: long side -1.58% a year (Sharpe -0.39), short side 1.50% (Sharpe 0.33; positive = its names lagged the market); long share 1992%. Raw: long 6.26%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 673% | -0.74% | -0.26 | 0.36 |
| mid | -100% | 0.11% | 0.04 | 0.36 |
| high | -472% | 0.52% | 0.22 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.271% | 246.7% | 413 |
| IMMU@2004-01-02 |  | 0.184% | -167.5% | 204 |
| ITCI@2014-01-31 | ITCI | 0.145% | -131.7% | 246 |
| SRNE@2013-10-25 | SRNE | 0.134% | -122.3% | 115 |
| SSYS@2004-01-02 | SSYS | -0.129% | 117.8% | 427 |
| AVII@2004-01-02 | SRPT | 0.129% | -117.1% | 461 |
| EXAS@2004-01-02 | EXAS | -0.119% | 108.1% | 359 |
| HTI@2004-11-01 | HALO | -0.117% | 106.6% | 303 |
| BETR@2015-08-05 | BETR | -0.117% | 106.4% | 50 |
| LEAP@2005-06-29 |  | -0.115% | 105.1% | 85 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01721 | 99.8% | 1.7173% | -156.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00668 | 193.5% | 1.2931% | -117.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01023 | 112.4% | -1.1504% | 104.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01287 | -84.5% | 1.0880% | -99.2% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00875 | 121.7% | 1.0646% | -97.1% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.01442 | 71.6% | -1.0319% | 94.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01347 | 73.9% | 0.9951% | -90.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.01077 | -87.3% | -0.9405% | 85.7% | yes |
| 2016-09-15 | AERI@2013-10-25 | AERI | 0.02058 | 44.9% | 0.9235% | -84.2% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.01346 | -60.0% | -0.8078% | 73.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.04 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **4,202**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
