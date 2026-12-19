# r2_an79_sr_confirmed_move__mkt

As main, market + style neutralisation (a thin event book keeps names alone in their industry).

Family AN, catalogue idea AN79; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.30 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.59 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 18% / 3% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.16 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.84.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.57 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.17 | 0.04 |
| residual Sharpe after momentum and reversal | 0.30 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.64 |
| rank IC x 100 | 0.19 | 0.23 |
| IC t-stat | 3.16 | 3.20 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.12 |
| Sharpe, gross, best-net half-life | 0.53 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.31 |
| best-net half-life | 40 | 60 |
| style R² | 0.18 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.53 | **0.30** | 0.13 | 0.06 | 0.13 |
| unsmoothed (h0) | 0.17 | -0.16 | 0.17 | 0.18 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | 0.12 | -0.00 | -0.04 | 0.04 | 0.37 | -0.10 | 0.19 | 0.04 | -0.20 | -0.12 | -0.06 | -0.06 | 0.20 | 0.18 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.17 | -2.35% | 2.64% | 21.0% |
| 2 | -0.47 | 0.22 | -1.41% | 1.82% | 14.5% |
| 5 | -0.28 | 0.32 | -0.76% | 1.36% | 10.8% |
| 10 | -0.09 | 0.43 | -0.21% | 1.00% | 8.0% |
| 20 | 0.10 | 0.53 | 0.22% | 0.72% | 5.7% |
| 40 | 0.17 | 0.53 | 0.37% | 0.53% | 4.2% |
| 60 | 0.16 | 0.48 | 0.34% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.21 | 0.22 | 0.22 | 0.20 | 0.18 | 0.18 | 0.16 | 0.18 | 0.16 | 0.12 | 0.12 | 0.12 | 0.15 | 0.15 | 0.14 | 0.13 | 0.12 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.04 | 0.57 | 0.96 | -0.09 | 0.85 | 0.48 |
| 2013 | 0.21 | 1.49 | 0.83 | -0.16 | -1.46 | 1.47 | 0.93 |
| 2014 | 0.16 | 0.05 | -0.39 | -0.83 | -1.93 | -0.17 | -0.54 |
| 2015 | -0.22 | 0.52 | 0.01 | -0.73 | -1.78 | 0.30 | -0.13 |
| 2016 | 0.40 | -0.04 | -0.50 | 0.73 | -0.09 | -0.12 | -0.52 |
| 2017 | 0.01 | -0.08 | -0.55 | -0.12 | -1.19 | 0.03 | -0.36 |
| 2018 | 0.12 | 2.19 | 1.70 | -0.16 | -1.35 | 2.01 | 1.61 |
| 2019 | 0.48 | -0.64 | -1.06 | 0.47 | -0.45 | -0.73 | -1.06 |
| 2020 | 0.01 | 0.79 | 0.45 | -0.17 | -0.76 | 1.04 | 0.73 |
| 2021 | 0.54 | 0.51 | 0.18 | 1.24 | 0.49 | 0.80 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.53

- Top 1% of name-days: -30% of the gross P&L (18% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.28% against 1.18%).
- Against the market: long side 1.09% a year (Sharpe 0.56), short side 0.09% (Sharpe 0.06; positive = its names lagged the market); long share 92%. Raw: long 8.95%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.15% | 0.19 | 0.14 |
| mid | 37% | 0.43% | 0.38 | 0.33 |
| high | 51% | 0.60% | 0.38 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.098% | 8.3% | 438 |
| TSLA@2010-06-29 | TSLA | 0.089% | 7.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.087% | -7.4% | 2323 |
| CWEI@2004-01-02 |  | -0.064% | -5.4% | 1194 |
| CONN@2004-01-02 | CONN | 0.050% | 4.2% | 1857 |
| ICPT@2012-10-11 | ICPT | 0.049% | 4.1% | 2006 |
| ESPR@2013-06-26 | ESPR | -0.048% | -4.1% | 1650 |
| FB@2012-05-18 | FB | 0.048% | 4.0% | 2122 |
| JCP@2004-01-02 | JCP | -0.047% | -4.0% | 1362 |
| MFRM@2011-11-18 |  | -0.046% | -3.9% | 960 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00526 | -92.8% | 0.4879% | 4.1% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00372 | 114.4% | -0.4250% | -3.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00497 | 74.1% | -0.3688% | -3.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00586 | -55.0% | 0.3225% | 2.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00395 | 74.6% | -0.2945% | -2.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00551 | -51.9% | 0.2859% | 2.4% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00543 | 51.2% | -0.2781% | -2.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00605 | -44.4% | 0.2690% | 2.3% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.00557 | 43.2% | -0.2406% | -2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00218 | 103.9% | -0.2262% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -308% of the gross P&L (14% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.72% against 0.54%).
- Against the market: long side 0.66% a year (Sharpe 0.24), short side -0.11% (Sharpe -0.04; positive = its names lagged the market); long share 120%. Raw: long 8.52%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.11% | 0.09 | 0.14 |
| mid | 2% | 0.01% | 0.01 | 0.33 |
| high | 78% | 0.42% | 0.19 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.196% | -36.7% | 713 |
| SOLR@2008-07-24 |  | 0.123% | 23.0% | 160 |
| FTCH@2018-09-21 | FTCH | 0.107% | 19.9% | 126 |
| EAT@2004-01-02 | EAT | 0.107% | 19.9% | 780 |
| SPLK@2012-04-19 | SPLK | -0.104% | -19.4% | 640 |
| TSLA@2010-06-29 | TSLA | 0.103% | 19.3% | 425 |
| FD@2004-01-02 | M | -0.102% | -19.1% | 713 |
| SPWRA@2008-09-30 | SPWR | 0.097% | 18.1% | 982 |
| P@2011-06-15 |  | -0.090% | -16.9% | 437 |
| PCG@2004-01-02 | PCG | -0.078% | -14.6% | 853 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01268 | 74.6% | -0.9459% | -17.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00917 | -92.8% | 0.8507% | 15.9% | yes |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.01822 | 35.7% | -0.6505% | -12.2% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00976 | -62.2% | -0.6067% | -11.3% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.02247 | 26.3% | -0.5907% | -11.0% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01230 | 45.6% | -0.5611% | -10.5% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01024 | -51.5% | 0.5272% | 9.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00227 | 230.9% | -0.5242% | -9.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00586 | -86.4% | -0.5059% | -9.5% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00539 | 92.6% | -0.4995% | -9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.26 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **94,607**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
