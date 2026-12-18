# r2_fs88_line_item_withdrawal__acc

As the main score, events known by the acceptance rule.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -830% / 28% / -209% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | -0.05 |
| residual Sharpe after momentum and reversal | 0.26 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.21 |
| rank IC x 100 | 0.18 | -0.10 |
| IC t-stat | 1.08 | -0.68 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.16 |
| Sharpe, gross, best-net half-life | 0.17 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.26** | 0.02 | -0.07 | 0.02 |
| unsmoothed (h0) | -0.02 | 0.05 | 0.01 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.00 | -0.00 | 0.02 | -0.07 | -0.04 | 0.03 | 0.14 | 0.09 | 0.06 | -0.01 | -0.06 | -0.08 | -0.02 | 0.01 | 0.04 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | -0.02 | -0.82% | 0.54% | 4.3% |
| 2 | -0.38 | -0.10 | -0.89% | 0.43% | 3.4% |
| 5 | -0.36 | -0.10 | -0.85% | 0.39% | 3.1% |
| 10 | -0.36 | -0.10 | -0.82% | 0.36% | 2.9% |
| 20 | -0.28 | -0.02 | -0.61% | 0.33% | 2.6% |
| 40 | -0.17 | 0.09 | -0.34% | 0.30% | 2.4% |
| 60 | -0.09 | 0.17 | -0.17% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.20 | 0.15 | 0.16 | 0.18 | 0.18 | 0.18 | 0.19 | 0.16 | 0.16 | 0.17 | 0.18 | 0.16 | 0.16 | 0.15 | 0.12 | 0.11 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.96 | 0.15 | -0.03 | -0.00 | -0.21 | 0.15 | -0.03 |
| 2013 | 0.34 | 1.00 | 0.81 | 0.58 | 0.26 | 1.00 | 0.81 |
| 2014 | 0.64 | -1.03 | -1.29 | -0.99 | -1.39 | -1.03 | -1.29 |
| 2015 | -0.60 | 1.68 | 1.38 | 1.20 | 0.91 | 1.68 | 1.38 |
| 2016 | -0.58 | -0.95 | -1.22 | -1.07 | -1.40 | -0.95 | -1.22 |
| 2017 | 1.00 | 0.41 | 0.14 | 0.26 | -0.09 | 0.41 | 0.14 |
| 2018 | 0.51 | 0.35 | 0.01 | -0.51 | -0.85 | 0.35 | 0.01 |
| 2019 | 0.41 | -0.13 | -0.47 | 0.36 | -0.04 | -0.13 | -0.47 |
| 2020 | 0.91 | 0.02 | -0.24 | -1.02 | -1.33 | 0.02 | -0.24 |
| 2021 | -0.46 | 0.13 | -0.17 | 1.03 | 0.67 | 0.13 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: -830% of the gross P&L (28% of the absolute contributions); top 10 names: -209%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.30% against 0.35%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 0.37% (Sharpe 0.17; positive = its names lagged the market); long share -2%. Raw: long 7.65%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.11% | 0.09 | 0.25 |
| mid | 81% | 0.28% | 0.21 | 0.30 |
| high | -14% | -0.05% | -0.04 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.252% | 72.5% | 382 |
| SGMS@2004-01-02 | SGMS | -0.201% | -57.7% | 2375 |
| GOOG@2004-08-19 | GOOG | -0.176% | -50.4% | 841 |
| YHOO@2004-01-02 | AABA | -0.167% | -48.1% | 1285 |
| ITT@2004-01-02 | ITT | -0.128% | -36.9% | 2375 |
| WFR@2004-01-02 | SUNE | 0.121% | 34.7% | 671 |
| OMI@2004-01-02 | OMI | -0.116% | -33.3% | 2225 |
| CRR@2004-01-02 | CRR | -0.106% | -30.5% | 1579 |
| ICUI@2004-01-02 | ICUI | -0.103% | -29.6% | 2375 |
| SWKS@2004-01-02 | SWKS | -0.102% | -29.4% | 2375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03071 | -26.0% | 0.7984% | 23.0% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03006 | -23.1% | 0.6946% | 20.0% |  |
| 2013-07-08 | UNXLD@2010-12-10 | UNXL | -0.02920 | 16.1% | -0.4701% | -13.5% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04073 | 11.5% | -0.4683% | -13.5% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01625 | 28.3% | -0.4602% | -13.2% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03549 | -12.9% | 0.4569% | 13.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00465 | 98.0% | -0.4553% | -13.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00520 | -87.3% | 0.4544% | 13.1% | yes |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.02451 | -17.6% | 0.4310% | 12.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00520 | 81.4% | -0.4229% | -12.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 9232% of the gross P&L (35% of the absolute contributions); top 10 names: 1435%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.06% against -0.05%).
- Against the market: long side 0.29% a year (Sharpe 0.26), short side -0.33% (Sharpe -0.13; positive = its names lagged the market); long share -799%. Raw: long 7.65%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 615% | -0.30% | -0.19 | 0.25 |
| mid | -1081% | 0.52% | 0.32 | 0.29 |
| high | 567% | -0.27% | -0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.180% | -373.1% | 671 |
| MRO@2004-01-02 | MRO | -0.144% | 297.7% | 2245 |
| SGMS@2004-01-02 | SGMS | -0.143% | 296.0% | 2308 |
| INSP@2004-01-02 | BCOR | -0.129% | 267.4% | 2308 |
| FMI@2013-09-25 |  | -0.124% | 256.1% | 862 |
| UNXLD@2010-12-10 | UNXL | 0.120% | -248.3% | 382 |
| CREE@2004-01-02 | WOLF | -0.120% | 247.9% | 2308 |
| SYNA@2004-01-02 | SYNA | -0.117% | 241.9% | 2308 |
| GOOG@2004-08-19 | GOOG | -0.110% | 228.4% | 774 |
| CBT@2004-01-02 | CBT | -0.107% | 220.7% | 2308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01540 | -87.3% | 1.3451% | -278.7% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01536 | 45.6% | -0.7007% | 145.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00693 | 98.0% | -0.6788% | 140.6% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.01578 | 41.7% | -0.6583% | 136.4% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.02364 | -26.0% | 0.6146% | -127.3% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.02370 | -23.1% | 0.5475% | -113.4% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01396 | 37.7% | -0.5258% | 108.9% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.01548 | 33.0% | -0.5114% | 105.9% |  |
| 2017-11-07 | KIND@2004-01-02 | KND | -0.01201 | 40.0% | -0.4803% | 99.5% |  |
| 2014-02-06 | AKAM@2004-01-02 | AKAM | -0.02313 | 20.6% | -0.4761% | 98.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.23 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **48,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
