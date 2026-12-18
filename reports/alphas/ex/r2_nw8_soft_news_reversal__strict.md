# r2_nw8_soft_news_reversal__strict

As main with no rumour, short-seller, insider, hedge-fund or IPO item on k either (only commentary and promotional items).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.12 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.16 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 29% / -21% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.22 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0066 / -1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / -0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.16 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.36 | -0.03 |
| residual Sharpe after momentum and reversal | 0.12 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.14 |
| rank IC x 100 | -0.06 | -0.02 |
| IC t-stat | -1.22 | -0.42 |
| P&L t-stat, gross, unsmoothed | -1.30 | -0.10 |
| Sharpe, gross, best-net half-life | 0.18 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.18 | **0.12** | -0.09 | 0.11 | 0.05 |
| unsmoothed (h0) | -0.36 | -0.51 | 0.03 | 0.41 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.07 | 0.00 | -0.05 | -0.02 | 0.06 | -0.14 | -0.16 | -0.06 | -0.10 | 0.07 | 0.11 | 0.08 | 0.09 | 0.01 | 0.07 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | -0.36 | -11.58% | 8.20% | 65.1% |
| 2 | -1.13 | -0.50 | -7.59% | 4.03% | 32.0% |
| 5 | -0.91 | -0.43 | -4.86% | 2.36% | 18.8% |
| 10 | -0.48 | -0.07 | -1.89% | 1.37% | 10.8% |
| 20 | -0.26 | 0.09 | -0.83% | 0.87% | 6.9% |
| 40 | -0.14 | 0.18 | -0.38% | 0.61% | 4.8% |
| 60 | -0.17 | 0.13 | -0.43% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.04 | -0.08 | -0.03 | -0.02 | 0.07 | 0.03 | 0.11 | 0.05 | 0.03 | 0.03 | 0.00 | -0.00 | 0.04 | -0.03 | 0.05 | -0.00 | 0.02 | 0.04 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | 0.56 | 0.23 | -1.36 | -2.45 | 0.56 | 0.23 |
| 2013 | -0.05 | 0.77 | 0.32 | 0.59 | -0.79 | 0.77 | 0.32 |
| 2014 | 0.13 | 1.04 | 0.45 | -1.48 | -3.14 | 1.04 | 0.45 |
| 2015 | -0.21 | -0.79 | -1.18 | 0.73 | -0.21 | -0.79 | -1.18 |
| 2016 | 0.04 | 0.08 | -0.22 | -1.24 | -2.13 | 0.08 | -0.22 |
| 2017 | -0.26 | 0.27 | -0.07 | -0.45 | -1.96 | 0.27 | -0.07 |
| 2018 | -0.21 | 0.57 | 0.31 | -1.39 | -2.50 | 0.57 | 0.31 |
| 2019 | 0.14 | -0.30 | -0.54 | 0.33 | -0.44 | -0.30 | -0.54 |
| 2020 | 0.15 | 0.20 | -0.08 | -0.12 | -0.71 | 0.20 | -0.08 |
| 2021 | -0.05 | -0.02 | -0.34 | -0.69 | -1.62 | -0.02 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.18

- Top 1% of name-days: 106% of the gross P&L (29% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.41% against 0.48%).
- Against the market: long side 1.01% a year (Sharpe 0.37), short side -0.50% (Sharpe -0.18; positive = its names lagged the market); long share 199%. Raw: long 8.87%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.11% | 0.07 | 0.19 |
| mid | 82% | 0.40% | 0.25 | 0.28 |
| high | -4% | -0.02% | -0.01 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.156% | 32.1% | 966 |
| CWEI@2004-01-02 |  | 0.137% | 28.4% | 1340 |
| AAVL@2014-07-31 | ADVM | 0.135% | 27.9% | 411 |
| ARQL@2004-01-02 |  | -0.121% | -25.0% | 159 |
| APHA@2018-11-02 |  | -0.118% | -24.3% | 101 |
| PS@2018-05-17 |  | 0.115% | 23.7% | 472 |
| ROKU@2017-09-28 | ROKU | -0.114% | -23.5% | 805 |
| AVII@2004-01-02 | SRPT | -0.103% | -21.4% | 2226 |
| FSLR@2006-11-17 | FSLR | -0.098% | -20.3% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.090% | -18.6% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.07654 | -20.0% | -1.5308% | -31.7% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.02758 | 36.0% | -0.9936% | -20.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00874 | 103.9% | -0.9077% | -18.8% |  |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | 0.04424 | -18.8% | -0.8336% | -17.2% |  |
| 2019-06-04 | ZYNE@2015-08-05 | ZYNE | -0.06281 | 12.7% | -0.7986% | -16.5% |  |
| 2020-07-06 | PLUG@2004-01-02 | PLUG | -0.06636 | 9.7% | -0.6417% | -13.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00532 | 120.1% | 0.6390% | 13.2% |  |
| 2018-09-06 | ARWR@2004-09-03 | ARWR | -0.01632 | 37.5% | -0.6121% | -12.7% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.01640 | -35.8% | 0.5875% | 12.1% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01528 | 37.5% | 0.5726% | 11.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 24% of the gross P&L (17% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -3.72% against -3.21%).
- Against the market: long side 0.72% a year (Sharpe 0.10), short side -3.95% (Sharpe -0.57; positive = its names lagged the market); long share -22%. Raw: long 7.10%, short -10.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | -0.83% | -0.19 | 0.11 |
| mid | 16% | -0.50% | -0.10 | 0.17 |
| high | 59% | -1.88% | -0.30 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYRX@2015-07-24 | CYRX | -0.810% | 25.2% | 11 |
| AMC@2013-12-18 | AMC | -0.664% | 20.7% | 48 |
| TLRY@2018-07-19 | TLRY | 0.643% | -20.0% | 38 |
| VCG@2005-02-09 | WIN | 0.600% | -18.7% | 11 |
| AIMT@2015-08-06 | AIMT | 0.508% | -15.8% | 25 |
| GMCR@2004-01-02 | GMCR | 0.495% | -15.4% | 45 |
| TTWO@2004-01-02 | TTWO | 0.460% | -14.3% | 142 |
| BLNK@2018-02-14 | BLNK | -0.450% | 14.0% | 70 |
| BLUE@2013-06-19 | BLUE | -0.448% | 14.0% | 74 |
| CYTK@2004-04-29 | CYTK | 0.426% | -13.3% | 47 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.16757 | 35.5% | 5.9494% | -18.6% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.19563 | 27.9% | -5.4664% | 17.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.05434 | 95.2% | -5.1744% | 16.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02579 | 171.6% | 4.4256% | -13.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.06022 | 71.9% | 4.3315% | -13.5% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.07164 | -49.7% | 3.5591% | -11.1% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.06317 | 53.0% | 3.3468% | -10.4% |  |
| 2015-06-01 | SINA@2004-01-02 | SINA | 0.14065 | 23.3% | 3.2736% | -10.2% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | -0.06359 | -42.1% | 2.6801% | -8.4% |  |
| 2020-11-06 | GBT@2015-08-12 | GBT | -0.07160 | -36.7% | 2.6246% | -8.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.07 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **63,877**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
