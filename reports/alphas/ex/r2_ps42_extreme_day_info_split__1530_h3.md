# r2_ps42_extreme_day_info_split__1530_h3

__1530 carried 3 sessions.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 14% / 11% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.20% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.17 | -0.17 |
| residual Sharpe after momentum and reversal | -0.06 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.56 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 0.85 | 1.06 |
| P&L t-stat, gross, unsmoothed | -0.52 | -0.54 |
| Sharpe, gross, best-net half-life | 0.40 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **-0.06** | 0.10 | 0.30 | 0.27 |
| unsmoothed (h0) | -0.17 | -0.34 | 0.09 | 0.42 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.14 | 0.08 | -0.11 | 0.06 | 0.19 | 0.20 | -0.50 | 0.14 | 0.01 | -0.06 | 0.05 | 0.09 | 0.03 | 0.11 | 0.35 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | -0.17 | -15.00% | 13.34% | 105.8% |
| 2 | -1.24 | -0.09 | -6.10% | 5.42% | 43.0% |
| 5 | -0.91 | -0.08 | -3.32% | 2.80% | 22.2% |
| 10 | -0.53 | 0.09 | -1.57% | 1.61% | 12.8% |
| 20 | -0.22 | 0.24 | -0.57% | 0.94% | 7.5% |
| 40 | -0.01 | 0.36 | -0.03% | 0.63% | 5.0% |
| 60 | 0.06 | 0.40 | 0.15% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.05 | -0.04 | 0.01 | 0.08 | 0.04 | 0.09 | 0.06 | 0.02 | 0.07 | 0.04 | -0.04 | -0.01 | -0.04 | -0.03 | 0.02 | -0.01 | -0.01 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.54 | -0.13 | -0.05 | -2.21 | 0.54 | -0.13 |
| 2013 | 0.30 | 0.00 | -0.73 | 2.25 | -0.08 | 0.00 | -0.73 |
| 2014 | -0.05 | -0.66 | -1.23 | 0.49 | -1.58 | -0.66 | -1.23 |
| 2015 | 0.06 | 0.10 | -0.47 | -1.64 | -3.56 | 0.10 | -0.47 |
| 2016 | -0.16 | 0.06 | -0.46 | -1.00 | -2.77 | 0.06 | -0.46 |
| 2017 | 0.22 | 1.53 | 1.00 | 0.49 | -1.40 | 1.53 | 1.00 |
| 2018 | -0.12 | 0.74 | 0.17 | -0.41 | -2.21 | 0.74 | 0.17 |
| 2019 | -0.21 | -0.09 | -0.59 | -1.34 | -3.04 | -0.09 | -0.59 |
| 2020 | 0.13 | 0.72 | 0.57 | 0.63 | -0.23 | 0.72 | 0.57 |
| 2021 | 0.26 | 1.10 | 0.70 | -0.74 | -1.78 | 1.10 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -15% of the gross P&L (14% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.96% against 0.92%).
- Against the market: long side 0.75% a year (Sharpe 0.54), short side 0.20% (Sharpe 0.15; positive = its names lagged the market); long share 79%. Raw: long 8.60%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.03% | 0.03 | 0.33 |
| mid | 41% | 0.38% | 0.34 | 0.34 |
| high | 56% | 0.52% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BNFT@2013-09-18 | BNFT | 0.068% | 7.4% | 1424 |
| HUBS@2014-10-09 | HUBS | 0.050% | 5.5% | 1495 |
| ITMN@2004-01-02 |  | -0.042% | -4.5% | 691 |
| WFR@2004-01-02 | SUNE | -0.039% | -4.2% | 619 |
| AVII@2004-01-02 | SRPT | -0.038% | -4.2% | 2250 |
| SOLR@2008-07-24 |  | 0.037% | 4.0% | 441 |
| MRNA@2018-12-07 | MRNA | 0.037% | 4.0% | 479 |
| SGMS@2004-01-02 | SGMS | -0.036% | -3.9% | 2517 |
| HIBB@2004-01-02 | HIBB | 0.035% | 3.8% | 2517 |
| FLDM@2011-02-10 | FLDM | 0.034% | 3.7% | 681 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00202 | 170.8% | -0.3451% | -3.7% |  |
| 2016-02-24 | BNFT@2013-09-18 | BNFT | 0.01406 | 20.5% | 0.2880% | 3.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00229 | 103.9% | 0.2380% | 2.6% |  |
| 2016-02-10 | BNFT@2013-09-18 | BNFT | 0.02000 | 10.9% | 0.2172% | 2.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00250 | 78.6% | -0.1967% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00142 | 134.8% | -0.1911% | -2.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00224 | 74.6% | -0.1672% | -1.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00133 | 124.5% | 0.1661% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00137 | 120.1% | -0.1651% | -1.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00275 | -60.0% | -0.1650% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 126% of the gross P&L (17% of the absolute contributions); top 10 names: 211%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.18% against -1.43%).
- Against the market: long side -5.77% a year (Sharpe -0.92), short side 4.38% (Sharpe 0.70; positive = its names lagged the market); long share 415%. Raw: long 0.72%, short -2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | 0.51% | 0.11 | 0.31 |
| mid | 148% | -2.11% | -0.40 | 0.32 |
| high | -12% | 0.17% | 0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.557% | 39.0% | 72 |
| BBIO@2019-06-27 | BBIO | -0.476% | 33.3% | 8 |
| SAGE@2014-07-18 | SAGE | -0.451% | 31.6% | 78 |
| ESPR@2013-06-26 | ESPR | -0.403% | 28.2% | 106 |
| IMMU@2004-01-02 | IMMU | -0.317% | 22.2% | 47 |
| HRTX@2014-01-23 | HRTX | -0.296% | 20.7% | 75 |
| UNT@2004-01-02 | UNT | -0.254% | 17.8% | 99 |
| PBYI@2012-10-19 | PBYI | -0.252% | 17.6% | 110 |
| FIZ@2004-01-02 | FIZZ | -0.224% | 15.7% | 76 |
| DRNA@2014-01-30 | DRNA | 0.212% | -14.8% | 27 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.07049 | -72.0% | -5.0739% | 35.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.04218 | 74.1% | -3.1272% | 21.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.02288 | 134.8% | -3.0849% | 21.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.03089 | 99.8% | -3.0825% | 21.6% |  |
| 2021-06-15 | SAGE@2014-07-18 | SAGE | 0.13343 | -19.3% | -2.5748% | 18.0% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.04980 | 40.2% | -2.0008% | 14.0% |  |
| 2014-07-10 | LL@2007-11-09 | LL | 0.08421 | -21.5% | -1.8141% | 12.7% |  |
| 2018-05-25 | ZOES@2014-04-11 | ZOES | 0.04362 | -40.2% | -1.7544% | 12.3% |  |
| 2016-03-15 | TDSC@2004-01-02 | DDD | 0.12772 | -12.6% | -1.6086% | 11.3% |  |
| 2020-07-23 | AUPH@2014-09-02 | AUPH | 0.09808 | -16.3% | -1.5954% | 11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.05 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **37,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
