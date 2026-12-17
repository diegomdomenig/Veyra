# r2_ps11_voltime_rev__z5_dif

-Z_5 only where |av_5| > 0.5 (control for __dif).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.52 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.85 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 27% / 2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 14.8% |
| cost-model cost a year | 6.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 1.55% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.69 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.55 | 0.46 |
| residual Sharpe after momentum and reversal | 0.52 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.72 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.45 | 0.55 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.26 |
| Sharpe, gross, best-net half-life | 0.71 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.40 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.79 | **0.52** | -0.15 | 0.60 | 0.42 |
| unsmoothed (h0) | 0.55 | -0.02 | -0.03 | 1.10 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.32 | 0.01 | -0.09 | 0.03 | 0.16 | -0.27 | -0.45 | -0.03 | -0.33 | 0.12 | 0.22 | 0.15 | 0.07 | -0.05 | 0.40 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 0.55 | -7.89% | 10.61% | 84.2% |
| 2 | -0.45 | 0.74 | -2.00% | 5.02% | 39.8% |
| 5 | -0.10 | 0.79 | -0.34% | 2.94% | 23.3% |
| 10 | 0.03 | 0.71 | 0.08% | 1.86% | 14.8% |
| 20 | -0.06 | 0.44 | -0.17% | 1.21% | 9.6% |
| 40 | -0.26 | 0.12 | -0.77% | 0.88% | 7.0% |
| 60 | -0.35 | -0.02 | -1.09% | 0.79% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.00 | -0.02 | -0.00 | 0.04 | -0.03 | 0.02 | 0.03 | -0.02 | 0.01 | -0.02 | 0.03 | -0.05 | -0.01 | 0.08 | 0.14 | 0.05 | -0.03 | -0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.17 | 0.83 | 2.66 | -0.47 | 1.85 | 0.93 |
| 2013 | 0.14 | -1.43 | -3.11 | -0.71 | -4.52 | -1.58 | -2.74 |
| 2014 | 0.07 | 0.90 | -0.37 | -0.52 | -3.48 | 0.54 | -0.41 |
| 2015 | -0.24 | -0.99 | -2.15 | -1.22 | -3.99 | -1.08 | -1.92 |
| 2016 | -0.07 | -0.01 | -1.13 | -0.30 | -2.86 | 0.20 | -0.65 |
| 2017 | 0.07 | 1.71 | 0.37 | 0.46 | -2.71 | 1.56 | 0.60 |
| 2018 | 0.16 | 0.60 | -0.65 | 2.07 | -0.74 | 0.12 | -0.78 |
| 2019 | -0.13 | 0.40 | -0.67 | -0.05 | -2.56 | 0.69 | -0.15 |
| 2020 | -0.03 | 1.61 | 1.16 | 1.13 | 0.09 | 1.63 | 1.26 |
| 2021 | 0.12 | 1.59 | 0.93 | 1.12 | -0.27 | 1.48 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.79

- Top 1% of name-days: 98% of the gross P&L (27% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.92% against 2.85%).
- Against the market: long side 0.93% a year (Sharpe 0.38), short side 1.91% (Sharpe 0.64; positive = its names lagged the market); long share 33%. Raw: long 8.76%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.67% | 0.39 | 0.36 |
| mid | 27% | 0.77% | 0.45 | 0.36 |
| high | 49% | 1.41% | 0.85 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.105% | -3.7% | 838 |
| ITCI@2014-01-31 | ITCI | -0.099% | -3.5% | 1584 |
| GPRO@2014-06-26 | GPRO | 0.095% | 3.3% | 1182 |
| EROS@2013-11-13 | EROS | -0.095% | -3.3% | 946 |
| SGMS@2004-01-02 | SGMS | -0.075% | -2.6% | 2517 |
| PCG@2004-01-02 | PCG | 0.074% | 2.6% | 2517 |
| INHX@2004-06-04 |  | 0.074% | 2.6% | 38 |
| LXFT@2013-06-26 |  | 0.070% | 2.5% | 1125 |
| CARA@2014-01-31 | CARA | 0.063% | 2.2% | 1338 |
| AERI@2013-10-25 | AERI | 0.062% | 2.2% | 1693 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00529 | 193.5% | -1.0231% | -3.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00510 | 140.1% | 0.7147% | 2.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00892 | 74.6% | 0.6654% | 2.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00842 | 78.6% | -0.6626% | -2.3% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00767 | 82.0% | 0.6284% | 2.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01198 | -41.2% | 0.4936% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00364 | 134.8% | -0.4913% | -1.7% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.00828 | 58.5% | -0.4844% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00491 | 95.2% | -0.4674% | -1.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00525 | 87.0% | 0.4565% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 77% of the gross P&L (13% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.97% against 2.97%).
- Against the market: long side 0.51% a year (Sharpe 0.14), short side 2.47% (Sharpe 0.57; positive = its names lagged the market); long share 17%. Raw: long 8.35%, short -5.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.82% | 0.31 | 0.37 |
| mid | 31% | 0.91% | 0.32 | 0.36 |
| high | 42% | 1.25% | 0.50 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 |  | 0.216% | 7.3% | 237 |
| RETA@2016-05-26 | RETA | -0.162% | -5.5% | 193 |
| OSTK@2004-01-02 | OSTK | -0.153% | -5.2% | 779 |
| GME@2004-01-02 | GME | -0.140% | -4.7% | 436 |
| EXAS@2004-01-02 | EXAS | -0.119% | -4.0% | 462 |
| CONN@2004-01-02 | CONN | -0.117% | -3.9% | 407 |
| MAIN@2004-01-02 | MAIN | 0.106% | 3.6% | 181 |
| GTHX@2017-05-17 | GTHX | -0.105% | -3.5% | 216 |
| SGMS@2004-01-02 | SGMS | -0.100% | -3.4% | 545 |
| EROS@2013-11-13 | EROS | -0.100% | -3.3% | 289 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.02281 | 82.0% | 1.8693% | 6.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00990 | 112.4% | -1.1128% | -3.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01209 | -84.5% | 1.0220% | 3.4% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01051 | 95.2% | -1.0011% | -3.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00677 | 140.1% | 0.9493% | 3.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00912 | 99.8% | 0.9101% | 3.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00716 | 121.7% | 0.8711% | 2.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00803 | 97.6% | 0.7835% | 2.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00975 | 71.6% | -0.6977% | -2.3% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.01315 | -50.2% | -0.6599% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.01 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **3,866**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
