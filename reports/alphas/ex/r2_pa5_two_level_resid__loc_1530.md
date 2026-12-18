# r2_pa5_two_level_resid__loc_1530

The local leg alone over the last 4 full sessions plus the partial day t to 15:30.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.22 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.34 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 18% / -15% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.84 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -2.56 |
| annual return, net of 5 bps | -1.80% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.45 | -0.54 |
| residual Sharpe after momentum and reversal | -0.22 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | -0.34 | -0.33 |
| rank IC x 100 | -0.14 | -0.17 |
| IC t-stat | -1.84 | -2.06 |
| P&L t-stat, gross, unsmoothed | -1.23 | -1.48 |
| Sharpe, gross, best-net half-life | -0.21 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.07 | -0.97 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.21 | **-0.22** | 0.10 | -0.06 | 0.09 |
| unsmoothed (h0) | -0.45 | -0.11 | -0.01 | -0.18 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.08 | 0.00 | -0.04 | -0.12 | 0.25 | 0.09 | 0.12 | 0.09 | -0.11 | -0.14 | -0.11 | -0.13 | 0.09 | 0.11 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.58 | -0.45 | -8.66% | 7.72% | 61.3% |
| 2 | -3.21 | -0.38 | -5.17% | 4.30% | 34.1% |
| 5 | -2.33 | -0.25 | -3.75% | 3.10% | 24.6% |
| 10 | -1.98 | -0.34 | -3.14% | 2.35% | 18.7% |
| 20 | -1.60 | -0.36 | -2.61% | 1.78% | 14.1% |
| 40 | -1.22 | -0.26 | -2.06% | 1.38% | 10.9% |
| 60 | -1.07 | -0.21 | -1.80% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.19 | -0.21 | -0.19 | -0.08 | -0.05 | -0.08 | -0.03 | -0.04 | -0.03 | 0.03 | 0.09 | 0.12 | 0.14 | 0.12 | 0.01 | 0.00 | -0.07 | -0.09 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.68 | 0.52 | 0.36 | -6.13 | 1.68 | 0.52 |
| 2013 | 0.20 | 0.30 | -0.90 | -0.44 | -7.72 | 0.30 | -0.90 |
| 2014 | 0.13 | 0.46 | -0.38 | 0.37 | -5.96 | 0.46 | -0.38 |
| 2015 | -0.17 | 0.12 | -0.78 | 0.46 | -5.26 | 0.12 | -0.78 |
| 2016 | -0.25 | 0.03 | -0.95 | -1.01 | -6.30 | 0.03 | -0.95 |
| 2017 | -0.32 | -0.82 | -1.84 | -0.28 | -6.33 | -0.82 | -1.84 |
| 2018 | -0.34 | -0.06 | -0.93 | -1.28 | -7.22 | -0.06 | -0.93 |
| 2019 | -0.13 | -0.72 | -1.58 | -0.50 | -6.79 | -0.72 | -1.58 |
| 2020 | -0.52 | -0.51 | -1.11 | -1.93 | -5.01 | -0.51 | -1.11 |
| 2021 | -0.23 | -1.67 | -2.37 | 0.84 | -3.65 | -1.67 | -2.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.21

- Top 1% of name-days: 71% of the gross P&L (18% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.53% against -0.36%).
- Against the market: long side -0.23% a year (Sharpe -0.19), short side -0.15% (Sharpe -0.14; positive = its names lagged the market); long share 61%. Raw: long 7.64%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -149% | 0.54% | 0.52 | 0.35 |
| mid | 83% | -0.30% | -0.29 | 0.34 |
| high | 166% | -0.60% | -0.72 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.117% | -32.4% | 1848 |
| XLRN@2013-09-19 |  | -0.070% | 19.5% | 1563 |
| TWOU@2014-03-28 | TWOU | 0.062% | -17.2% | 1386 |
| AVII@2004-01-02 | SRPT | 0.062% | -17.2% | 1672 |
| SIG@2004-11-16 | SIG | -0.059% | 16.4% | 2495 |
| GTT@2013-06-17 | GTT | -0.054% | 15.0% | 316 |
| CRC@2014-12-01 | CRC | -0.052% | 14.6% | 608 |
| ARRS@2004-01-02 |  | 0.049% | -13.5% | 1457 |
| UBNT@2011-10-14 | UI | -0.047% | 13.1% | 2018 |
| MIDD@2004-01-02 | MIDD | 0.047% | -13.0% | 2105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00399 | 295.4% | 1.1791% | -32.8% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00695 | 60.2% | 0.4182% | -11.6% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00562 | 69.6% | 0.3913% | -10.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00386 | -82.8% | -0.3198% | 8.9% | yes |
| 2020-01-28 | XLRN@2013-09-19 | XLRN | -0.00628 | 50.2% | -0.3151% | 8.8% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00456 | 67.1% | -0.3062% | 8.5% |  |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | -0.00619 | -49.3% | 0.3047% | -8.5% |  |
| 2016-06-28 | RGLS@2012-10-04 | RGLS | -0.00566 | -49.3% | 0.2792% | -7.8% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00407 | -67.2% | 0.2737% | -7.6% |  |
| 2015-10-29 | LOCK@2012-10-03 | LOCK | -0.00623 | 43.9% | -0.2732% | 7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.45

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.66% against -0.69%).
- Against the market: long side -0.48% a year (Sharpe -0.47), short side -0.22% (Sharpe -0.22; positive = its names lagged the market); long share 69%. Raw: long 7.41%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.01% | 0.02 | 0.30 |
| mid | 69% | -0.48% | -0.54 | 0.33 |
| high | 33% | -0.23% | -0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GBX@2004-01-02 | GBX | 0.043% | -6.2% | 2345 |
| GTLS@2006-07-26 | GTLS | -0.036% | 5.2% | 1144 |
| PCR@2004-01-02 | TPC | -0.035% | 5.1% | 2100 |
| EXPE@2005-08-09 | EXPE | -0.034% | 4.9% | 2225 |
| PBYI@2012-10-19 | PBYI | 0.033% | -4.8% | 1246 |
| USCR@2011-02-01 | USCR | -0.033% | 4.7% | 1338 |
| CD@2004-01-02 | CAR | -0.032% | 4.7% | 2366 |
| CWH@2016-10-07 | CWH | -0.032% | 4.6% | 952 |
| CLR@2007-05-15 | CLR | 0.032% | -4.6% | 2370 |
| GLNG@2004-01-02 | GLNG | 0.031% | -4.5% | 2065 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00132 | 230.9% | 0.3046% | -4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00143 | 168.1% | 0.2407% | -3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00124 | 146.0% | -0.1808% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00101 | 170.8% | 0.1732% | -2.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00153 | 108.3% | -0.1658% | 2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00124 | 130.4% | -0.1612% | 2.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00164 | 95.1% | -0.1554% | 2.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00163 | 87.0% | -0.1418% | 2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00111 | 112.2% | -0.1243% | 1.8% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00181 | 65.0% | -0.1176% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.07 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **6,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
