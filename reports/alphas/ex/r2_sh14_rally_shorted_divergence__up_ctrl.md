# r2_sh14_rally_shorted_divergence__up_ctrl

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: -up alone ((21, 126) names: the month's rally reversal with no short flow, 0 where RR_21 <= 0).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / -0% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.89 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 1.20% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.54 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.54 |
| residual Sharpe after momentum and reversal | 0.64 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.56 |
| rank IC x 100 | 0.13 | 0.10 |
| IC t-stat | 0.89 | 0.54 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.80 |
| Sharpe, gross, best-net half-life | 0.79 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.18 |
| best-net half-life | 5 | 5 |
| style R² | 0.48 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.84 | **0.64** | -0.19 | 0.49 | 0.44 |
| unsmoothed (h0) | 0.83 | 0.49 | -0.13 | 0.62 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | -0.01 | -0.12 | 0.07 | 0.23 | -0.34 | -0.42 | -0.07 | -0.35 | 0.19 | 0.28 | 0.20 | 0.21 | -0.08 | 0.48 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.83 | -1.23% | 3.59% | 28.5% |
| 2 | 0.19 | 0.84 | 0.57% | 1.77% | 14.1% |
| 5 | 0.29 | 0.79 | 0.90% | 1.32% | 10.4% |
| 10 | 0.24 | 0.64 | 0.78% | 1.07% | 8.5% |
| 20 | 0.09 | 0.39 | 0.32% | 0.86% | 6.8% |
| 40 | -0.08 | 0.15 | -0.32% | 0.69% | 5.5% |
| 60 | -0.17 | 0.03 | -0.75% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.09 | 0.10 | 0.05 | 0.07 | 0.05 | 0.01 | 0.04 | 0.09 | 0.05 | 0.04 | -0.04 | -0.07 | -0.11 | -0.11 | -0.12 | -0.17 | -0.22 | -0.27 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.01 | 0.85 | 2.26 | -0.09 | 2.05 | 1.24 |
| 2013 | 0.06 | -0.17 | -1.54 | 0.16 | -2.62 | -0.26 | -1.23 |
| 2014 | -0.10 | -0.50 | -1.39 | -0.61 | -2.40 | -0.54 | -1.19 |
| 2015 | -0.46 | -0.04 | -0.80 | 0.08 | -1.46 | -0.24 | -0.79 |
| 2016 | 0.54 | 2.21 | 1.31 | 1.99 | 0.21 | 2.00 | 1.35 |
| 2017 | 0.60 | 1.08 | 0.02 | 1.16 | -0.97 | 0.83 | 0.06 |
| 2018 | -0.22 | -0.11 | -1.12 | 0.14 | -1.91 | -0.11 | -0.83 |
| 2019 | 0.55 | 2.14 | 1.32 | 1.52 | -0.11 | 2.08 | 1.47 |
| 2020 | 0.07 | 1.11 | 0.79 | 1.35 | 0.78 | 0.99 | 0.74 |
| 2021 | 0.03 | 1.16 | 0.59 | 0.86 | -0.22 | 1.35 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.84

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.72% against 2.60%).
- Against the market: long side 1.30% a year (Sharpe 0.96), short side 1.30% (Sharpe 0.71; positive = its names lagged the market); long share 50%. Raw: long 9.17%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.59% | 0.57 | 0.33 |
| mid | 39% | 1.02% | 0.85 | 0.34 |
| high | 38% | 0.99% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.030% | -1.2% | 1457 |
| LL@2007-11-09 | LL | 0.029% | 1.1% | 2075 |
| AMC@2013-12-18 | AMC | -0.029% | -1.1% | 1463 |
| INGN@2014-02-14 | INGN | -0.026% | -1.0% | 1602 |
| INSM@2004-01-02 | INSM | 0.026% | 1.0% | 2041 |
| TGI@2004-01-02 | TGI | 0.025% | 1.0% | 2517 |
| X@2004-01-02 | X | -0.025% | -1.0% | 2517 |
| ASF@2004-01-02 | NSP | -0.025% | -0.9% | 2517 |
| GBX@2004-01-02 | GBX | 0.024% | 0.9% | 2517 |
| FARO@2004-01-02 | FARO | 0.024% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00122 | 193.5% | -0.2356% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00187 | 95.2% | -0.1785% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1615% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1554% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00123 | 112.4% | -0.1379% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1207% | 0.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.00225 | 52.7% | -0.1185% | -0.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00150 | 74.1% | -0.1112% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1111% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00084 | 130.0% | 0.1099% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 45% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.72% against 2.60%).
- Against the market: long side 1.23% a year (Sharpe 0.92), short side 1.37% (Sharpe 0.73; positive = its names lagged the market); long share 47%. Raw: long 9.10%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.64% | 0.62 | 0.33 |
| mid | 40% | 1.03% | 0.84 | 0.34 |
| high | 36% | 0.93% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.034% | -1.3% | 1463 |
| GME@2004-01-02 | GME | -0.032% | -1.2% | 2257 |
| BOOT@2014-10-30 | BOOT | -0.030% | -1.1% | 1457 |
| PCR@2004-01-02 | TPC | 0.029% | 1.1% | 2517 |
| TGI@2004-01-02 | TGI | 0.029% | 1.1% | 2517 |
| LL@2007-11-09 | LL | 0.026% | 1.0% | 2075 |
| ASF@2004-01-02 | NSP | -0.025% | -1.0% | 2516 |
| GBX@2004-01-02 | GBX | 0.025% | 1.0% | 2517 |
| MUR@2004-01-02 | MUR | 0.024% | 0.9% | 2517 |
| PPC@2009-12-29 | PPC | -0.024% | -0.9% | 2465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00109 | 193.5% | -0.2112% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00173 | 95.2% | -0.1650% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1379% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00100 | 134.8% | -0.1355% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00108 | 112.4% | -0.1217% | -0.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00195 | 55.7% | -0.1085% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1068% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00108 | 92.7% | -0.1001% | -0.4% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.00188 | 52.7% | -0.0989% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 130.4% | 0.0958% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.17 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **52,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
