# r2_sh3_svr_band_decomposition__dsv_mid

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; mid band on dsv.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.86 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 13% / -7% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.31 |
| residual Sharpe after momentum and reversal | 0.63 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.59 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.29 | 0.17 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.01 |
| Sharpe, gross, best-net half-life | 0.79 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.63** | 0.07 | 0.04 | 0.07 |
| unsmoothed (h0) | 0.51 | 0.44 | 0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.17 | 0.07 | -0.00 | 0.00 | 0.08 | 0.19 | -0.15 | 0.04 | 0.07 | -0.14 | -0.11 | -0.13 | -0.08 | 0.12 | 0.13 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.79 | 0.51 | -1.90% | 2.19% | 17.4% |
| 2 | -0.97 | 0.40 | -1.06% | 1.25% | 9.9% |
| 5 | -0.60 | 0.47 | -0.67% | 0.94% | 7.5% |
| 10 | -0.37 | 0.51 | -0.42% | 0.76% | 6.0% |
| 20 | -0.17 | 0.57 | -0.20% | 0.62% | 5.0% |
| 40 | 0.08 | 0.70 | 0.10% | 0.53% | 4.2% |
| 60 | 0.22 | 0.79 | 0.29% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | -0.01 | 0.01 | 0.02 | 0.04 | 0.05 | 0.04 | 0.06 | 0.07 | 0.07 | 0.08 | 0.08 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.84 | 0.09 | 1.13 | -1.76 | 0.84 | 0.09 |
| 2013 | 0.33 | 0.14 | -0.64 | 1.59 | -1.83 | 0.14 | -0.64 |
| 2014 | 0.61 | 2.07 | 1.39 | 3.06 | 0.37 | 2.07 | 1.39 |
| 2015 | 0.20 | -0.20 | -0.94 | 0.61 | -1.93 | -0.20 | -0.94 |
| 2016 | -0.18 | 0.05 | -0.56 | -0.13 | -2.48 | 0.05 | -0.56 |
| 2017 | 0.04 | 1.86 | 1.16 | 1.41 | -1.33 | 1.86 | 1.16 |
| 2018 | -0.27 | 0.64 | -0.03 | -0.34 | -2.63 | 0.64 | -0.03 |
| 2019 | -0.12 | 1.24 | 0.63 | -1.31 | -3.52 | 1.24 | 0.63 |
| 2020 | 0.04 | 0.64 | 0.31 | 0.80 | -0.60 | 0.64 | 0.31 |
| 2021 | -0.28 | 1.23 | 0.68 | -1.06 | -3.14 | 1.23 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: 3% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.09% against 1.02%).
- Against the market: long side 0.84% a year (Sharpe 1.08), short side 0.20% (Sharpe 0.24; positive = its names lagged the market); long share 81%. Raw: long 8.69%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.01 | 0.34 |
| mid | 53% | 0.55% | 0.70 | 0.34 |
| high | 47% | 0.48% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRTX@2013-07-15 | MRTX | -0.049% | -4.8% | 1028 |
| GME@2004-01-02 | GME | 0.042% | 4.1% | 2275 |
| CLR@2007-05-15 | CLR | -0.038% | -3.7% | 2517 |
| X@2004-01-02 | X | 0.033% | 3.2% | 2517 |
| TWST@2018-10-31 | TWST | 0.032% | 3.1% | 422 |
| ACAD@2004-05-27 | ACAD | -0.032% | -3.1% | 2203 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -3.0% | 1532 |
| RETA@2016-05-26 | RETA | 0.028% | 2.7% | 796 |
| PRTA@2012-12-21 | PRTA | -0.028% | -2.7% | 1869 |
| PARR@2014-07-22 | PARR | -0.028% | -2.7% | 546 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 230.9% | 0.2400% | 2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2138% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2084% | -2.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00274 | 64.4% | -0.1763% | -1.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00182 | 92.4% | -0.1683% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00123 | 130.0% | 0.1602% | 1.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00182 | 86.9% | -0.1581% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00087 | 171.6% | -0.1491% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00117 | 121.7% | -0.1421% | -1.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00189 | 71.6% | 0.1352% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -26% of the gross P&L (11% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 0.77% against 0.54%).
- Against the market: long side 0.67% a year (Sharpe 0.97), short side -0.14% (Sharpe -0.19; positive = its names lagged the market); long share 127%. Raw: long 8.54%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.13% | -0.17 | 0.35 |
| mid | 47% | 0.25% | 0.37 | 0.33 |
| high | 77% | 0.41% | 0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.047% | -8.6% | 1532 |
| HEES@2006-01-31 | HEES | 0.035% | 6.5% | 2370 |
| GME@2004-01-02 | GME | 0.033% | 6.1% | 2275 |
| TCBI@2004-01-02 | TCBI | -0.031% | -5.8% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.030% | -5.6% | 1700 |
| CLR@2007-05-15 | CLR | -0.027% | -5.1% | 2517 |
| CTMX@2015-10-08 | CTMX | -0.027% | -5.0% | 904 |
| ESPR@2013-06-26 | ESPR | -0.027% | -5.0% | 1720 |
| INSM@2004-01-02 | INSM | -0.027% | -5.0% | 2013 |
| HP@2004-01-02 | HP | 0.027% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2203% | -4.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00114 | 193.5% | -0.2196% | -4.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00057 | 295.4% | -0.1688% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1631% | -3.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 130.4% | -0.1412% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00092 | 146.0% | -0.1339% | -2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00117 | 114.4% | 0.1339% | 2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00107 | 121.7% | -0.1307% | -2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00070 | 172.2% | -0.1208% | -2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00093 | 120.1% | -0.1122% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.08 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **24,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
