# r2_pa7_resid_on_id_split__exj

PA7 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.09 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.29 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 11.8% |
| cost-model cost a year | 3.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.87% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.06 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.12 | 1.01 |
| residual Sharpe after momentum and reversal | 1.09 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 1.06 |
| rank IC x 100 | -0.02 | 0.00 |
| IC t-stat | -0.20 | 0.00 |
| P&L t-stat, gross, unsmoothed | 2.45 | 2.24 |
| Sharpe, gross, best-net half-life | 0.96 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.18 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.29 | **1.09** | -0.04 | 0.38 | 0.50 |
| unsmoothed (h0) | 1.12 | 0.83 | 0.01 | 0.45 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | 0.00 | -0.15 | 0.10 | 0.27 | -0.32 | -0.51 | -0.09 | -0.23 | 0.16 | 0.25 | 0.18 | 0.18 | -0.03 | 0.48 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | 1.12 | -5.20% | 7.24% | 57.5% |
| 2 | -0.87 | 1.27 | -1.73% | 4.01% | 31.8% |
| 5 | -0.25 | 1.29 | -0.49% | 2.82% | 22.4% |
| 10 | 0.05 | 1.22 | 0.11% | 2.07% | 16.5% |
| 20 | 0.10 | 0.96 | 0.19% | 1.49% | 11.8% |
| 40 | -0.05 | 0.59 | -0.11% | 1.06% | 8.4% |
| 60 | -0.18 | 0.36 | -0.37% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.08 | 0.09 | 0.06 | 0.03 | 0.01 | 0.03 | 0.04 | 0.09 | 0.14 | 0.15 | 0.12 | 0.12 | 0.12 | 0.05 | 0.04 | -0.08 | -0.14 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.47 | -1.04 | 1.82 | -5.14 | 2.28 | 1.10 |
| 2013 | 0.11 | 2.41 | -0.73 | 2.97 | -4.93 | 1.85 | 0.26 |
| 2014 | 0.01 | 1.20 | -0.82 | 0.80 | -4.63 | 0.05 | -1.05 |
| 2015 | 0.02 | 0.80 | -1.38 | 1.08 | -4.62 | -0.65 | -1.67 |
| 2016 | -0.29 | 0.80 | -1.29 | 0.09 | -5.41 | 1.11 | -0.01 |
| 2017 | 0.59 | 2.21 | -0.35 | 3.87 | -2.93 | 1.34 | 0.03 |
| 2018 | -0.20 | -1.04 | -3.35 | -0.00 | -5.78 | -1.84 | -2.86 |
| 2019 | -0.49 | 1.09 | -1.10 | -1.47 | -7.46 | 1.12 | 0.04 |
| 2020 | 0.01 | 1.62 | 0.93 | 1.85 | 0.30 | 1.57 | 1.13 |
| 2021 | 0.15 | 3.22 | 1.86 | 1.82 | -1.66 | 3.08 | 2.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.29

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.48% against 2.57%).
- Against the market: long side 1.44% a year (Sharpe 1.32), short side 1.13% (Sharpe 1.09; positive = its names lagged the market); long share 56%. Raw: long 9.32%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.61% | 0.62 | 0.34 |
| mid | 43% | 1.10% | 1.21 | 0.33 |
| high | 33% | 0.86% | 0.98 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.061% | 2.4% | 2199 |
| INSM@2004-01-02 | INSM | 0.034% | 1.3% | 1994 |
| TGI@2004-01-02 | TGI | 0.031% | 1.2% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.2% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.2% | 1700 |
| UNFI@2004-01-02 | UNFI | -0.029% | -1.1% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.028% | -1.1% | 1910 |
| MTW@2004-01-02 | MTW | 0.027% | 1.1% | 2328 |
| ZGNX@2010-11-23 | ZGNX | 0.026% | 1.0% | 1532 |
| ITCI@2014-01-31 | ITCI | 0.026% | 1.0% | 1553 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2268% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00164 | 120.1% | -0.1964% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00110 | 172.2% | 0.1893% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00136 | 130.0% | 0.1762% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00113 | 146.0% | 0.1656% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1559% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1553% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00123 | 109.7% | 0.1353% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00045 | 295.4% | -0.1323% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00160 | 81.1% | -0.1297% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.12

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.21% against 2.29%).
- Against the market: long side 1.30% a year (Sharpe 1.14), short side 0.99% (Sharpe 0.97; positive = its names lagged the market); long share 57%. Raw: long 9.18%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.60% | 0.60 | 0.33 |
| mid | 46% | 1.05% | 1.10 | 0.33 |
| high | 28% | 0.63% | 0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.037% | -1.6% | 1293 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.4% | 2452 |
| NBL@2004-01-02 |  | 0.030% | 1.3% | 2186 |
| UNFI@2004-01-02 | UNFI | -0.027% | -1.2% | 2397 |
| ESPR@2013-06-26 | ESPR | -0.027% | -1.2% | 1619 |
| BWS@2004-01-02 | CAL | 0.027% | 1.2% | 2436 |
| CLNE@2007-05-25 | CLNE | 0.026% | 1.1% | 1023 |
| TGI@2004-01-02 | TGI | 0.025% | 1.1% | 2408 |
| CHRS@2014-11-06 | CHRS | 0.024% | 1.1% | 1378 |
| GME@2004-01-02 | GME | 0.024% | 1.0% | 2067 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00097 | 193.5% | 0.1868% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1798% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1483% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00115 | 120.1% | -0.1378% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00123 | 109.7% | 0.1344% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1262% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00073 | 168.1% | 0.1226% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00112 | 103.9% | 0.1161% | 0.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00135 | -85.4% | 0.1153% | 0.5% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00119 | 95.1% | -0.1131% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.08 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **19,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
