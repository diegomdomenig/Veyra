# r2_sh14_rally_shorted_divergence__vw

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (21, 126), T with the volume-weighted Q_21 in place of the mean of daily q* (SH3, SH12: volume weighting helped).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.73 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.90 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 13% / 12% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.70 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.46 | 0.45 |
| residual Sharpe after momentum and reversal | 0.73 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.78 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 1.54 | 1.02 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.49 |
| Sharpe, gross, best-net half-life | 0.72 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.78 | **0.73** | -0.00 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.46 | 0.32 | 0.01 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.12 | -0.12 | 0.02 | -0.00 | -0.08 | -0.12 | -0.09 | -0.15 | 0.14 | 0.03 | 0.06 | 0.07 | 0.07 | -0.03 | 0.09 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.30 | 0.46 | -3.64% | 3.89% | 30.9% |
| 2 | -1.42 | 0.64 | -1.56% | 2.01% | 16.0% |
| 5 | -0.78 | 0.76 | -0.85% | 1.42% | 11.3% |
| 10 | -0.45 | 0.78 | -0.48% | 1.08% | 8.5% |
| 20 | -0.22 | 0.76 | -0.23% | 0.81% | 6.4% |
| 40 | -0.04 | 0.75 | -0.04% | 0.63% | 5.0% |
| 60 | 0.03 | 0.72 | 0.04% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.10 | 0.11 | 0.09 | 0.10 | 0.10 | 0.09 | 0.11 | 0.13 | 0.15 | 0.14 | 0.15 | 0.14 | 0.13 | 0.10 | 0.08 | 0.08 | 0.06 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.30 | -0.02 | 0.91 | -3.49 | 2.30 | 1.55 |
| 2013 | 0.38 | 1.68 | 0.20 | 2.33 | -2.39 | -0.13 | -0.93 |
| 2014 | 0.30 | 1.44 | -0.09 | 1.21 | -3.23 | 0.48 | -0.37 |
| 2015 | 0.09 | 0.59 | -0.65 | 1.69 | -2.64 | -0.24 | -0.89 |
| 2016 | -0.06 | 0.02 | -1.22 | -0.68 | -4.68 | 1.13 | 0.42 |
| 2017 | 0.09 | 0.51 | -0.87 | 1.66 | -2.73 | 1.44 | 0.64 |
| 2018 | -0.03 | 2.34 | 1.04 | 0.73 | -3.15 | 2.20 | 1.46 |
| 2019 | 0.00 | -0.45 | -1.71 | -1.33 | -4.99 | 0.18 | -0.60 |
| 2020 | -0.09 | 0.00 | -0.92 | 0.07 | -2.63 | -0.63 | -1.16 |
| 2021 | 0.00 | 1.09 | 0.02 | -0.64 | -3.69 | 1.32 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.78

- Top 1% of name-days: 29% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 0.93% against 0.84%).
- Against the market: long side 0.05% a year (Sharpe 0.04), short side 0.81% (Sharpe 0.65; positive = its names lagged the market); long share 6%. Raw: long 7.90%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.15% | 0.22 | 0.32 |
| mid | 39% | 0.32% | 0.47 | 0.34 |
| high | 43% | 0.36% | 0.57 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.041% | -4.9% | 2517 |
| APA@2004-01-02 | APA | -0.036% | -4.3% | 2482 |
| ANGI@2011-11-17 | ANGI | 0.033% | 3.9% | 2006 |
| PLT@2004-01-02 | POLY | 0.033% | 3.9% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.032% | 3.8% | 1812 |
| MNTA@2004-06-22 |  | 0.029% | 3.5% | 2224 |
| NVAX@2004-01-02 | NVAX | 0.029% | 3.4% | 929 |
| PBYI@2012-10-19 | PBYI | -0.028% | -3.3% | 1937 |
| AGIO@2013-07-24 | AGIO | 0.028% | 3.3% | 1854 |
| CIT@2009-12-10 | CIT | 0.027% | 3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00126 | 193.5% | -0.2433% | -2.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00125 | 120.1% | -0.1504% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00119 | 112.4% | 0.1341% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00088 | 145.0% | -0.1280% | -1.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00152 | 82.2% | 0.1253% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00041 | 295.4% | -0.1203% | -1.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00162 | 74.1% | -0.1203% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00063 | 168.1% | -0.1058% | -1.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00116 | 87.3% | 0.1016% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00106 | 95.1% | -0.1009% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: 1% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.59% against 0.50%).
- Against the market: long side -0.43% a year (Sharpe -0.28), short side 0.95% (Sharpe 0.56; positive = its names lagged the market); long share -85%. Raw: long 7.43%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.15% | -0.22 | 0.32 |
| mid | 75% | 0.38% | 0.55 | 0.34 |
| high | 55% | 0.28% | 0.43 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | 0.036% | 7.0% | 2517 |
| STRP@2013-08-01 |  | 0.030% | 5.8% | 551 |
| PBYI@2012-10-19 | PBYI | -0.028% | -5.5% | 1937 |
| OMI@2004-01-02 | OMI | 0.027% | 5.4% | 2353 |
| AMC@2013-12-18 | AMC | -0.027% | -5.4% | 1463 |
| ANGI@2011-11-17 | ANGI | 0.026% | 5.1% | 2006 |
| GEVA@2011-11-04 |  | 0.026% | 5.1% | 655 |
| FANG@2012-10-12 | FANG | -0.026% | -5.1% | 2064 |
| BLNK@2018-02-14 | BLNK | -0.025% | -4.9% | 322 |
| PTCT@2013-06-20 | PTCT | 0.025% | 4.9% | 1812 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00148 | 193.5% | -0.2863% | -5.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00075 | 295.4% | -0.2222% | -4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2074% | -4.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00122 | 134.8% | 0.1645% | 3.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00120 | 120.1% | -0.1442% | -2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00092 | 151.2% | 0.1384% | 2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00073 | 172.2% | 0.1254% | 2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00111 | 112.4% | 0.1248% | 2.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00121 | 95.1% | -0.1146% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00067 | 168.1% | -0.1122% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.09 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **52,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
