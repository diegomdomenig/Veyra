# r2_an78_sr_defended_drop__h10

As main, DECAY over 10 sessions.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.33 / -0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.12 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 274% / 24% / 88% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.42 | -0.63 |
| residual Sharpe after momentum and reversal | -0.33 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.13 |
| rank IC x 100 | -0.01 | -0.05 |
| IC t-stat | -0.30 | -0.90 |
| P&L t-stat, gross, unsmoothed | -1.41 | -1.89 |
| Sharpe, gross, best-net half-life | -0.13 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.13 | **-0.33** | 0.24 | -0.00 | 0.20 |
| unsmoothed (h0) | -0.42 | -0.43 | 0.13 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.18 | -0.00 | 0.02 | 0.03 | 0.43 | -0.01 | 0.20 | 0.04 | -0.22 | -0.20 | -0.23 | -0.22 | 0.15 | 0.23 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | -0.42 | -9.15% | 5.72% | 45.4% |
| 2 | -0.93 | -0.42 | -6.31% | 3.26% | 25.9% |
| 5 | -0.83 | -0.42 | -4.67% | 2.07% | 16.4% |
| 10 | -0.85 | -0.49 | -3.51% | 1.24% | 9.8% |
| 20 | -0.64 | -0.33 | -2.17% | 0.79% | 6.2% |
| 40 | -0.49 | -0.20 | -1.31% | 0.53% | 4.2% |
| 60 | -0.41 | -0.13 | -1.01% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.05 | 0.04 | -0.04 | 0.03 | 0.01 | 0.02 | 0.01 | 0.03 | 0.01 | 0.03 | 0.05 | 0.02 | -0.01 | 0.02 | -0.00 | -0.02 | 0.03 | 0.05 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -1.19 | -1.52 | 0.19 | -0.47 | -1.19 | -1.52 |
| 2013 | -0.14 | -0.44 | -0.84 | -0.47 | -1.73 | -0.44 | -0.84 |
| 2014 | 0.02 | 1.91 | 1.57 | 0.00 | -0.93 | 1.91 | 1.57 |
| 2015 | -0.07 | -0.46 | -0.73 | -1.32 | -1.99 | -0.46 | -0.73 |
| 2016 | 0.07 | -0.80 | -1.09 | 0.38 | -0.49 | -0.80 | -1.09 |
| 2017 | -0.29 | 0.15 | -0.12 | -1.54 | -2.12 | 0.15 | -0.12 |
| 2018 | 0.10 | 0.51 | 0.23 | -1.23 | -2.11 | 0.51 | 0.23 |
| 2019 | 0.14 | -0.28 | -0.55 | 0.55 | -0.39 | -0.28 | -0.55 |
| 2020 | 0.10 | -0.27 | -0.50 | -0.39 | -0.92 | -0.27 | -0.50 |
| 2021 | -0.06 | -0.20 | -0.45 | -0.24 | -0.85 | -0.20 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.13

- Top 1% of name-days: 274% of the gross P&L (24% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.28% against -0.31%).
- Against the market: long side 0.16% a year (Sharpe 0.08), short side -0.48% (Sharpe -0.25; positive = its names lagged the market); long share -49%. Raw: long 8.03%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | -0.07% | -0.05 | 0.23 |
| mid | 45% | -0.14% | -0.09 | 0.33 |
| high | 34% | -0.11% | -0.06 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.151% | 47.9% | 1473 |
| ENDP@2004-01-02 | ENDP | -0.143% | 45.3% | 1865 |
| TSLA@2010-06-29 | TSLA | 0.105% | -33.4% | 2505 |
| SOLR@2008-07-24 |  | 0.089% | -28.3% | 225 |
| PBYI@2012-10-19 | PBYI | -0.088% | 28.1% | 1844 |
| DKS@2004-01-02 | DKS | -0.088% | 27.9% | 2511 |
| HRIw@2016-06-20 | HRI | 0.086% | -27.4% | 929 |
| WDC@2004-01-02 | WDC | -0.085% | 26.9% | 2517 |
| FANG@2012-10-12 | FANG | -0.084% | 26.6% | 848 |
| RLYP@2013-11-15 |  | 0.082% | -26.2% | 235 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00342 | 193.5% | 0.6619% | -21.1% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00895 | 67.6% | 0.6053% | -19.3% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01152 | 52.5% | 0.6047% | -19.2% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.01390 | 43.2% | -0.6000% | 19.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00477 | 114.4% | -0.5460% | 17.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00172 | 295.4% | -0.5073% | 16.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00530 | -92.8% | 0.4913% | -15.6% | yes |
| 2017-04-20 | OCN@2004-01-02 | OCN | 0.00862 | -53.9% | -0.4647% | 14.8% |  |
| 2021-08-25 | PTIE@2004-01-02 | SAVA | 0.01480 | -31.4% | -0.4645% | 14.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00512 | -87.3% | -0.4473% | 14.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: 83% of the gross P&L (15% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -3.63% against -3.26%).
- Against the market: long side -0.73% a year (Sharpe -0.11), short side -2.52% (Sharpe -0.43; positive = its names lagged the market); long share 23%. Raw: long 5.41%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.55% | -0.12 | 0.15 |
| mid | 36% | -1.17% | -0.23 | 0.23 |
| high | 47% | -1.54% | -0.34 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MMR@2004-01-02 | MMR | 0.706% | -21.7% | 13 |
| OAS@2010-06-17 | OAS | -0.514% | 15.8% | 53 |
| EB@2018-09-20 | EB | 0.453% | -13.9% | 17 |
| TTS@2012-08-22 | TTS | -0.419% | 12.9% | 9 |
| WVE@2015-11-11 | WVE | 0.386% | -11.8% | 16 |
| ZFGN@2014-06-19 | ZFGN | -0.366% | 11.2% | 18 |
| PTIE@2004-01-02 | SAVA | 0.309% | -9.5% | 17 |
| OCZ@2010-04-23 | OCZ | -0.301% | 9.3% | 20 |
| ESPR@2013-06-26 | ESPR | 0.300% | -9.2% | 78 |
| CIEN@2004-01-02 | CIEN | -0.294% | 9.0% | 56 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.09000 | 87.0% | 7.8300% | -24.1% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.08118 | -50.7% | -4.1169% | 12.7% |  |
| 2017-07-07 | OCUL@2014-07-25 | OCUL | -0.14870 | -25.1% | 3.7254% | -11.5% |  |
| 2017-10-03 | TTS@2012-08-22 | TTS | 0.09148 | -36.0% | -3.2918% | 10.1% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.07043 | -40.7% | 2.8642% | -8.8% |  |
| 2020-05-18 | EB@2018-09-20 | EB | 0.11593 | 24.6% | 2.8486% | -8.8% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.05619 | -49.5% | 2.7792% | -8.5% |  |
| 2015-10-22 | LRW@2004-01-02 | TBI | -0.12465 | 20.9% | -2.6035% | 8.0% |  |
| 2019-12-12 | CIEN@2004-01-02 | CIEN | -0.12443 | 20.4% | -2.5335% | 7.8% |  |
| 2016-05-12 | LXU@2004-01-02 | LXU | 0.07184 | 34.3% | 2.4672% | -7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.01 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **94,005**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
