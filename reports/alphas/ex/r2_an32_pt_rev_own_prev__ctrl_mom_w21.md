# r2_an32_pt_rev_own_prev__ctrl_mom_w21

Control: the stock's own 21-session log return through t-1 on the w21 names (the price part of own_w21).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 28% / 31% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.53 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.35% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.25 |
| residual Sharpe after momentum and reversal | 0.23 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.29 |
| rank IC x 100 | -0.04 | 0.01 |
| IC t-stat | -0.53 | 0.13 |
| P&L t-stat, gross, unsmoothed | -1.03 | -0.82 |
| Sharpe, gross, best-net half-life | 0.32 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.23** | 0.78 | -0.18 | 0.55 |
| unsmoothed (h0) | -0.36 | -0.06 | 0.25 | -0.89 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.24 | 0.07 | 0.08 | -0.06 | -0.11 | 0.68 | 0.13 | 0.22 | 0.29 | -0.26 | -0.28 | -0.23 | -0.20 | 0.18 | 0.58 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.36 | -7.12% | 4.35% | 34.6% |
| 2 | -0.55 | -0.16 | -3.58% | 2.29% | 18.2% |
| 5 | -0.48 | -0.18 | -3.02% | 1.61% | 12.8% |
| 10 | -0.25 | -0.01 | -1.46% | 1.17% | 9.3% |
| 20 | -0.11 | 0.10 | -0.57% | 0.84% | 6.6% |
| 40 | 0.09 | 0.27 | 0.44% | 0.64% | 5.0% |
| 60 | 0.15 | 0.32 | 0.72% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.01 | 0.01 | 0.02 | 0.05 | 0.11 | 0.06 | 0.07 | 0.05 | -0.01 | 0.08 | 0.07 | 0.12 | 0.07 | 0.13 | 0.14 | 0.13 | 0.16 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.32 | -0.55 | -1.47 | -2.75 | -0.32 | -0.55 |
| 2013 | 0.02 | 1.44 | 1.21 | 0.10 | -1.06 | 1.44 | 1.21 |
| 2014 | -0.09 | 1.63 | 1.42 | 0.44 | -0.18 | 1.63 | 1.42 |
| 2015 | 0.22 | 0.57 | 0.42 | 0.30 | -0.28 | 0.57 | 0.42 |
| 2016 | -0.03 | -0.37 | -0.57 | 1.71 | 1.08 | -0.37 | -0.57 |
| 2017 | -0.10 | 0.93 | 0.75 | -0.74 | -1.23 | 0.93 | 0.75 |
| 2018 | 0.20 | 1.01 | 0.81 | -1.25 | -2.04 | 1.01 | 0.81 |
| 2019 | -0.17 | -1.47 | -1.67 | -0.35 | -1.23 | -1.47 | -1.67 |
| 2020 | -0.39 | -0.04 | -0.15 | -1.74 | -2.20 | -0.04 | -0.15 |
| 2021 | 0.06 | 0.48 | 0.31 | -0.90 | -1.68 | 0.48 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -69% of the gross P&L (28% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.46% against 1.54%).
- Against the market: long side 1.23% a year (Sharpe 0.33), short side 0.35% (Sharpe 0.10; positive = its names lagged the market); long share 78%. Raw: long 9.06%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.09% | -0.06 | 0.18 |
| mid | 30% | 0.46% | 0.20 | 0.33 |
| high | 76% | 1.17% | 0.39 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.276% | 18.0% | 2363 |
| CWEI@2004-01-02 |  | -0.240% | -15.6% | 1340 |
| SOLR@2008-07-24 |  | 0.239% | 15.5% | 472 |
| NVDA@2004-01-02 | NVDA | 0.171% | 11.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.162% | 10.6% | 508 |
| ESPR@2013-06-26 | ESPR | 0.161% | 10.5% | 1762 |
| SN@2011-12-14 | SN | -0.157% | -10.2% | 949 |
| AMD@2004-01-02 | AMD | 0.154% | 10.0% | 1532 |
| HDP@2014-12-12 |  | -0.145% | -9.5% | 789 |
| ZYNE@2015-08-05 | ZYNE | -0.140% | -9.1% | 425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01204 | -92.8% | 1.1170% | 7.3% | yes |
| 2016-01-19 | HDP@2014-12-12 | HDP | 0.02858 | -37.0% | -1.0573% | -6.9% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.01645 | -60.6% | 0.9963% | 6.5% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01681 | -55.7% | -0.9364% | -6.1% |  |
| 2018-02-08 | SNTA@2007-02-06 | MDGL | 0.08418 | -9.9% | -0.8338% | -5.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.01009 | 78.6% | -0.7938% | -5.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01518 | 50.0% | -0.7594% | -4.9% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | 0.01188 | -61.6% | -0.7320% | -4.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00483 | 145.0% | 0.7001% | 4.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01249 | -55.0% | 0.6867% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 29% of the gross P&L (25% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -2.69% against -2.52%).
- Against the market: long side -1.48% a year (Sharpe -0.33), short side -1.04% (Sharpe -0.19; positive = its names lagged the market); long share 59%. Raw: long 6.03%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.08% | 0.03 | 0.14 |
| mid | 123% | -3.09% | -0.80 | 0.29 |
| high | -19% | 0.49% | 0.11 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXON@2015-06-11 | AXON | 0.533% | -21.1% | 12 |
| MRTX@2013-07-15 | MRTX | 0.362% | -14.4% | 350 |
| SPWRA@2008-09-30 | SPWR | -0.318% | 12.6% | 554 |
| GBT@2015-08-12 | GBT | -0.308% | 12.2% | 362 |
| AVII@2004-01-02 | SRPT | -0.252% | 10.0% | 833 |
| AERI@2013-10-25 | AERI | -0.243% | 9.6% | 246 |
| FOSL@2004-01-02 | FOSL | -0.243% | 9.6% | 247 |
| GRPN@2011-11-04 | GRPN | -0.234% | 9.3% | 348 |
| LITE@2015-08-04 | LITE | 0.224% | -8.9% | 492 |
| ARIA@2004-01-02 | ARIA | 0.223% | -8.9% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.03771 | -92.8% | 3.4981% | -13.9% | yes |
| 2017-07-18 | NFLX@2004-01-02 | NFLX | 0.15338 | 13.5% | 2.0773% | -8.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.03734 | 51.2% | -1.9135% | 7.6% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | 0.05372 | -32.2% | -1.7311% | 6.9% |  |
| 2018-01-10 | GBT@2015-08-12 | GBT | -0.09592 | 17.6% | -1.6884% | 6.7% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.04260 | 37.3% | -1.5904% | 6.3% |  |
| 2017-11-01 | GRPN@2011-11-04 | GRPN | -0.21556 | 7.3% | -1.5817% | 6.3% |  |
| 2017-10-10 | ZGNX@2010-11-23 | ZGNX | 0.25517 | 5.8% | 1.4703% | -5.8% |  |
| 2017-02-17 | SPWRA@2008-09-30 | SPWR | -0.08496 | 16.7% | -1.4202% | 5.6% |  |
| 2015-11-17 | WFR@2004-01-02 | SUNE | -0.04033 | -33.8% | 1.3621% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.01 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **91,457**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
