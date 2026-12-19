# r2_an78_sr_defended_drop__mkt

As main, market + style neutralisation (a thin event book keeps names alone in their industry).

Family AN, catalogue idea AN78; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / -0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 22% / 64% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.79.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.43 | -0.47 |
| residual Sharpe after momentum and reversal | -0.09 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | -0.03 |
| rank IC x 100 | 0.01 | 0.05 |
| IC t-stat | 0.20 | 0.80 |
| P&L t-stat, gross, unsmoothed | -1.40 | -1.46 |
| Sharpe, gross, best-net half-life | 0.21 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **-0.09** | 0.27 | 0.01 | 0.34 |
| unsmoothed (h0) | -0.43 | -0.58 | 0.29 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.22 | -0.03 | 0.01 | 0.09 | 0.56 | -0.01 | 0.28 | 0.04 | -0.30 | -0.30 | -0.27 | -0.29 | 0.23 | 0.38 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | -0.43 | -5.99% | 3.05% | 24.2% |
| 2 | -0.61 | -0.22 | -3.54% | 2.00% | 15.9% |
| 5 | -0.45 | -0.12 | -2.33% | 1.46% | 11.6% |
| 10 | -0.34 | -0.04 | -1.44% | 1.04% | 8.3% |
| 20 | -0.19 | 0.09 | -0.65% | 0.71% | 5.6% |
| 40 | -0.08 | 0.18 | -0.23% | 0.50% | 3.9% |
| 60 | -0.04 | 0.21 | -0.11% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.06 | 0.08 | 0.05 | 0.04 | 0.03 | 0.03 | 0.05 | 0.04 | 0.07 | 0.04 | 0.03 | 0.01 | 0.02 | 0.02 | -0.01 | -0.02 | 0.01 | 0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -1.75 | -2.04 | 0.02 | -0.64 | -1.75 | -2.04 |
| 2013 | 0.06 | 0.94 | 0.48 | 0.32 | -0.45 | 0.94 | 0.48 |
| 2014 | 0.05 | 2.31 | 2.04 | 1.15 | 0.73 | 2.31 | 2.04 |
| 2015 | -0.02 | -0.27 | -0.51 | -1.93 | -2.50 | -0.27 | -0.51 |
| 2016 | -0.23 | -1.07 | -1.39 | -1.31 | -1.93 | -1.07 | -1.39 |
| 2017 | -0.12 | 0.18 | -0.11 | -1.77 | -2.29 | 0.18 | -0.11 |
| 2018 | -0.02 | 0.41 | 0.14 | -0.64 | -1.17 | 0.41 | 0.14 |
| 2019 | 0.24 | -0.27 | -0.48 | 0.04 | -0.56 | -0.27 | -0.48 |
| 2020 | 0.14 | 0.26 | 0.06 | -0.81 | -1.22 | 0.26 | 0.06 |
| 2021 | 0.03 | 1.30 | 1.09 | 0.32 | -0.18 | 1.30 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -14% of the gross P&L (22% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.30% against 0.56%).
- Against the market: long side 0.53% a year (Sharpe 0.28), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 98%. Raw: long 8.41%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | -0.29% | -0.28 | 0.21 |
| mid | 174% | 0.97% | 0.67 | 0.33 |
| high | -22% | -0.12% | -0.07 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.187% | 33.6% | 270 |
| EXPI@2018-05-21 | EXPI | 0.121% | 21.6% | 285 |
| TSLA@2010-06-29 | TSLA | 0.107% | 19.1% | 2505 |
| PENN@2004-01-02 | PENN | 0.076% | 13.7% | 2124 |
| ENDP@2004-01-02 | ENDP | -0.076% | -13.6% | 1865 |
| TUSK@2016-10-14 | TUSK | 0.068% | 12.2% | 253 |
| WTW@2004-01-02 | WW | -0.063% | -11.3% | 2411 |
| DKS@2004-01-02 | DKS | -0.063% | -11.2% | 2513 |
| PLCE@2004-01-02 | PLCE | -0.061% | -10.9% | 2517 |
| ROKU@2017-09-28 | ROKU | 0.060% | 10.8% | 788 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01060 | -92.8% | 0.9835% | 17.7% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00267 | 295.4% | 0.7899% | 14.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01095 | -55.0% | 0.6023% | 10.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01110 | -51.9% | 0.5758% | 10.3% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01093 | 51.2% | -0.5604% | -10.1% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01054 | 49.0% | 0.5159% | 9.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00249 | 193.5% | 0.4818% | 8.6% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.00827 | 52.5% | 0.4343% | 7.8% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.01116 | -37.2% | 0.4152% | 7.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00610 | 67.6% | 0.4124% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 53% of the gross P&L (14% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -2.93% against -2.69%).
- Against the market: long side -1.17% a year (Sharpe -0.25), short side -1.52% (Sharpe -0.32; positive = its names lagged the market); long share 44%. Raw: long 6.32%, short -9.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -1.93% | -0.63 | 0.19 |
| mid | -13% | 0.35% | 0.10 | 0.32 |
| high | 42% | -1.12% | -0.27 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 | GTAT | 0.581% | -21.6% | 50 |
| EB@2018-09-20 | EB | 0.398% | -14.8% | 40 |
| HLF@2004-12-16 | HLF | 0.364% | -13.5% | 132 |
| VRX@2004-01-02 | BHC | -0.327% | 12.1% | 182 |
| FXCM@2010-12-02 | FXCM | -0.322% | 11.9% | 30 |
| ACIA@2016-05-13 | ACIA | 0.257% | -9.5% | 105 |
| TSLA@2010-06-29 | TSLA | 0.222% | -8.2% | 398 |
| MBLY@2014-08-01 | MBLY | -0.199% | 7.4% | 61 |
| OAS@2010-06-17 | OAS | -0.199% | 7.4% | 148 |
| CMG@2006-01-26 | CMG | -0.196% | 7.3% | 423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.05836 | -92.8% | 5.4136% | -20.1% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.05932 | 45.6% | -2.7064% | 10.1% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.06836 | 35.7% | -2.4410% | 9.1% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.07236 | 31.5% | 2.2758% | -8.5% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.04379 | 51.2% | -2.2440% | 8.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02356 | 87.0% | 2.0500% | -7.6% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.06194 | 33.0% | -2.0469% | 7.6% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | -0.07649 | -26.3% | 2.0116% | -7.5% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.03023 | -55.7% | -1.6839% | 6.3% |  |
| 2020-05-18 | EB@2018-09-20 | EB | 0.06514 | 24.6% | 1.6006% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.08 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **94,061**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
