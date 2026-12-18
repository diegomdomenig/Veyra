# r2_pm10_jump_mom__sign

Count of up minus down jumps (size ignored).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 14% / 69% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.89 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 41% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.36 |
| residual Sharpe after momentum and reversal | -0.02 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.02 |
| rank IC x 100 | -0.08 | -0.04 |
| IC t-stat | -0.89 | -0.38 |
| P&L t-stat, gross, unsmoothed | -0.81 | -1.10 |
| Sharpe, gross, best-net half-life | 0.20 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **-0.02** | 0.37 | -0.05 | 0.59 |
| unsmoothed (h0) | -0.28 | -0.10 | 0.18 | -0.25 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | 0.17 | -0.00 | -0.02 | -0.03 | 0.72 | 0.06 | 0.18 | 0.20 | -0.27 | -0.30 | -0.31 | -0.27 | 0.13 | 0.61 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | -0.28 | -1.87% | 1.01% | 8.0% |
| 2 | -0.77 | -0.29 | -1.59% | 0.73% | 5.8% |
| 5 | -0.71 | -0.28 | -1.43% | 0.62% | 4.9% |
| 10 | -0.58 | -0.19 | -1.16% | 0.54% | 4.3% |
| 20 | -0.38 | -0.03 | -0.78% | 0.47% | 3.7% |
| 40 | -0.17 | 0.14 | -0.36% | 0.41% | 3.2% |
| 60 | -0.08 | 0.20 | -0.17% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.07 | -0.08 | -0.08 | -0.09 | -0.08 | -0.07 | -0.04 | -0.06 | -0.04 | -0.02 | -0.02 | -0.02 | -0.04 | -0.05 | -0.04 | -0.03 | -0.01 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.11 | -0.44 | -0.77 | -1.54 | -0.11 | -0.44 |
| 2013 | 0.27 | 1.59 | 1.22 | 1.33 | 0.45 | 1.59 | 1.22 |
| 2014 | 0.03 | 0.39 | 0.06 | 0.66 | 0.08 | 0.39 | 0.06 |
| 2015 | 0.11 | 0.16 | -0.07 | 0.38 | -0.25 | 0.16 | -0.07 |
| 2016 | -0.40 | -1.88 | -2.24 | -0.96 | -1.74 | -1.88 | -2.24 |
| 2017 | -0.08 | 0.76 | 0.47 | 0.51 | -0.25 | 0.76 | 0.47 |
| 2018 | 0.06 | 0.63 | 0.34 | -0.23 | -1.04 | 0.63 | 0.34 |
| 2019 | -0.55 | -0.58 | -0.90 | -1.53 | -2.29 | -0.58 | -0.90 |
| 2020 | -0.33 | -0.38 | -0.60 | -0.98 | -1.35 | -0.38 | -0.60 |
| 2021 | 0.13 | 1.68 | 1.40 | -0.28 | -0.86 | 1.68 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: -5% of the gross P&L (14% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.27% against 0.45%).
- Against the market: long side 0.09% a year (Sharpe 0.07), short side 0.39% (Sharpe 0.34; positive = its names lagged the market); long share 19%. Raw: long 7.94%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.31% | 0.37 | 0.33 |
| mid | 27% | 0.12% | 0.11 | 0.34 |
| high | 3% | 0.01% | 0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.091% | 20.1% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.055% | 12.1% | 1911 |
| INHX@2004-06-04 |  | 0.047% | 10.5% | 40 |
| MARA@2014-07-28 | MARA | 0.044% | 9.6% | 251 |
| MSTR@2004-01-02 | MSTR | 0.039% | 8.5% | 2517 |
| DFNS@2020-03-23 | IRNT | -0.038% | -8.4% | 42 |
| NVAX@2004-01-02 | NVAX | 0.038% | 8.3% | 985 |
| GTLS@2006-07-26 | GTLS | 0.038% | 8.3% | 2517 |
| SOLR@2008-07-24 |  | 0.036% | 7.9% | 506 |
| PBYI@2012-10-19 | PBYI | -0.035% | -7.7% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00322 | 140.1% | 0.4506% | 10.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00108 | 295.4% | -0.3176% | -7.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00363 | 85.8% | 0.3113% | 6.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00155 | 199.7% | 0.3092% | 6.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00325 | 86.9% | 0.2820% | 6.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00196 | 103.9% | 0.2036% | 4.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00284 | 61.9% | 0.1760% | 3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00108 | 151.2% | 0.1629% | 3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00115 | 134.8% | 0.1547% | 3.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00147 | 101.1% | 0.1487% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 35% of the gross P&L (14% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.73% against -0.60%).
- Against the market: long side -0.35% a year (Sharpe -0.30), short side -0.27% (Sharpe -0.20; positive = its names lagged the market); long share 57%. Raw: long 7.52%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | 0.17% | 0.19 | 0.33 |
| mid | 41% | -0.25% | -0.25 | 0.34 |
| high | 87% | -0.52% | -0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.068% | -11.3% | 2285 |
| SOLR@2008-07-24 |  | 0.035% | -5.8% | 506 |
| AXSM@2015-11-19 | AXSM | -0.033% | 5.5% | 695 |
| FLGT@2016-09-29 | FLGT | -0.033% | 5.4% | 442 |
| PTCT@2013-06-20 | PTCT | -0.032% | 5.3% | 1826 |
| APA@2004-01-02 | APA | -0.031% | 5.1% | 2496 |
| CD@2004-01-02 | CAR | -0.030% | 5.1% | 2517 |
| INHX@2004-06-04 |  | 0.029% | -4.8% | 40 |
| SYNA@2004-01-02 | SYNA | 0.029% | -4.8% | 2517 |
| TASR@2004-01-02 | AXON | 0.029% | -4.8% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00198 | 140.1% | 0.2775% | -4.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00260 | 103.9% | 0.2701% | -4.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00068 | 295.4% | -0.2015% | 3.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00215 | -92.8% | 0.1999% | -3.3% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00227 | 85.8% | 0.1946% | -3.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00084 | 199.7% | 0.1674% | -2.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00173 | 86.9% | 0.1504% | -2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00083 | 170.8% | -0.1419% | 2.4% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00263 | 52.7% | 0.1387% | -2.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00223 | -60.0% | -0.1336% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.01 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **6,876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
