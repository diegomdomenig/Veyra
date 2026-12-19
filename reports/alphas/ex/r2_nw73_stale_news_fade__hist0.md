# r2_nw73_stale_news_fade__hist0

As main with articles that have no earlier article within 30 days counted as fully fresh (ST 0) instead of left out.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.14 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.38 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 24% / -31% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.23% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.34 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.14 | 0.14 |
| residual Sharpe after momentum and reversal | 0.14 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.35 |
| rank IC x 100 | 0.01 | 0.08 |
| IC t-stat | 0.14 | 1.22 |
| P&L t-stat, gross, unsmoothed | 0.42 | 0.42 |
| Sharpe, gross, best-net half-life | 0.12 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.23 |
| best-net half-life | 60 | 20 |
| style R² | 0.44 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.38 | **0.14** | -0.12 | 0.28 | 0.26 |
| unsmoothed (h0) | 0.14 | -0.26 | -0.03 | 0.58 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.32 | 0.00 | -0.11 | 0.05 | 0.13 | -0.50 | -0.23 | -0.22 | -0.24 | 0.26 | 0.29 | 0.20 | 0.23 | -0.18 | 0.44 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.14 | -9.28% | 9.67% | 76.7% |
| 2 | -1.43 | 0.09 | -4.66% | 4.69% | 37.2% |
| 5 | -0.87 | 0.28 | -2.31% | 2.79% | 22.1% |
| 10 | -0.49 | 0.38 | -1.14% | 1.78% | 14.2% |
| 20 | -0.33 | 0.32 | -0.71% | 1.15% | 9.1% |
| 40 | -0.34 | 0.17 | -0.71% | 0.81% | 6.4% |
| 60 | -0.32 | 0.12 | -0.69% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | 0.02 | 0.01 | 0.04 | 0.03 | 0.04 | 0.11 | 0.07 | -0.01 | 0.01 | -0.08 | -0.07 | -0.01 | -0.03 | -0.02 | -0.02 | -0.02 | 0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.00 | -1.12 | 0.94 | -1.61 | -0.12 | -0.60 |
| 2013 | -0.16 | -0.20 | -1.45 | -0.46 | -3.84 | -0.44 | -0.99 |
| 2014 | 0.08 | 0.35 | -0.73 | -1.17 | -4.20 | 0.27 | -0.30 |
| 2015 | -0.06 | -0.81 | -1.71 | -0.04 | -2.18 | -1.28 | -1.74 |
| 2016 | 0.12 | 2.11 | 1.16 | 0.76 | -1.53 | 2.94 | 2.46 |
| 2017 | -0.04 | -0.70 | -1.69 | -1.19 | -3.69 | -1.96 | -2.49 |
| 2018 | -0.00 | 0.36 | -0.68 | 0.38 | -2.37 | -0.19 | -0.66 |
| 2019 | -0.04 | 0.72 | -0.26 | 0.24 | -2.27 | 0.36 | -0.13 |
| 2020 | 0.25 | 1.01 | 0.50 | 1.60 | 0.17 | 0.83 | 0.53 |
| 2021 | 0.01 | 0.37 | -0.50 | -0.74 | -2.59 | -0.05 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.38

- Top 1% of name-days: 52% of the gross P&L (24% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.85% against 0.89%).
- Against the market: long side 0.24% a year (Sharpe 0.13), short side 0.64% (Sharpe 0.36; positive = its names lagged the market); long share 27%. Raw: long 8.11%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.06% | -0.06 | 0.19 |
| mid | 4% | 0.03% | 0.03 | 0.31 |
| high | 103% | 0.92% | 0.62 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | -0.102% | -11.4% | 650 |
| GMCR@2004-01-02 |  | 0.073% | 8.2% | 1068 |
| OIS@2004-01-02 | OIS | -0.069% | -7.7% | 2075 |
| FOLD@2007-05-31 | FOLD | -0.065% | -7.3% | 1783 |
| MDCO@2004-01-02 |  | -0.062% | -6.9% | 2034 |
| PBYI@2012-10-19 | PBYI | 0.058% | 6.5% | 1885 |
| MRTX@2013-07-15 | MRTX | -0.058% | -6.5% | 1042 |
| MMR@2004-01-02 |  | 0.058% | 6.5% | 375 |
| DVAX@2004-02-19 | DVAX | -0.057% | -6.4% | 970 |
| TGI@2004-01-02 | TGI | -0.055% | -6.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00738 | 71.9% | 0.5311% | 6.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00600 | 87.0% | 0.5217% | 5.9% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00922 | 51.7% | 0.4767% | 5.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00529 | -82.8% | 0.4381% | 4.9% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00582 | 74.6% | 0.4344% | 4.9% |  |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | 0.02826 | 13.2% | 0.3738% | 4.2% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | 0.00848 | -39.4% | -0.3340% | -3.7% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | -0.02872 | 11.2% | -0.3211% | -3.6% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00602 | 51.7% | -0.3112% | -3.5% |  |
| 2016-04-04 | VA@2014-11-14 | VA | -0.00726 | 41.7% | -0.3025% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: 53% of the gross P&L (17% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.41% against 0.64%).
- Against the market: long side 0.10% a year (Sharpe 0.03), short side 0.52% (Sharpe 0.15; positive = its names lagged the market); long share 16%. Raw: long 7.97%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.09% | -0.04 | 0.17 |
| mid | 25% | 0.16% | 0.06 | 0.28 |
| high | 89% | 0.57% | 0.19 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.221% | -34.7% | 361 |
| HRTX@2014-01-23 | HRTX | 0.171% | 26.9% | 194 |
| VVUS@2004-01-02 | VVUS | 0.163% | 25.6% | 198 |
| GBT@2015-08-12 | GBT | 0.157% | 24.7% | 277 |
| INSY@2013-05-02 | INSY | -0.155% | -24.3% | 268 |
| TLRY@2018-07-19 | TLRY | 0.152% | 23.9% | 117 |
| JCP@2004-01-02 | JCP | -0.146% | -22.9% | 571 |
| AVII@2004-01-02 | SRPT | 0.144% | 22.6% | 624 |
| SQ@2015-11-19 | SQ | -0.132% | -20.8% | 549 |
| FB@2012-05-18 | FB | 0.132% | 20.7% | 1603 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.02048 | 77.5% | 1.5879% | 25.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01576 | 95.2% | -1.5004% | -23.6% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.02056 | 52.9% | 1.0878% | 17.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01582 | -61.9% | -0.9799% | -15.4% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.01825 | -50.7% | 0.9253% | 14.6% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.01839 | -49.7% | 0.9135% | 14.4% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.01679 | -54.2% | -0.9094% | -14.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01215 | 73.9% | 0.8972% | 14.1% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.01693 | 51.7% | -0.8748% | -13.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00932 | 92.7% | -0.8640% | -13.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.04 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **83,757**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
