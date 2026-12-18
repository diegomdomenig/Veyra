# r2_sh14_rally_shorted_divergence__s63_xa

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), the pure interaction: raw residual (cross-sectional OLS among members, inputs winsorised) on T, up, RR_63 / sigma, RR_21 / sigma and RR_5 / sigma.

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.18 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.00 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 431% / 12% / -25% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.06 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.01 | -0.05 |
| residual Sharpe after momentum and reversal | 0.18 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | -0.08 |
| rank IC x 100 | -0.01 | -0.07 |
| IC t-stat | -0.32 | -1.49 |
| P&L t-stat, gross, unsmoothed | 0.03 | -0.15 |
| Sharpe, gross, best-net half-life | 0.08 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 | -0.71 |
| best-net half-life | 10 | 60 |
| style R² | 0.03 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.13 | **0.18** | -0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.01 | 0.03 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.04 | -0.01 | 0.04 | -0.06 | 0.06 | -0.07 | 0.08 | 0.00 | -0.05 | 0.06 | 0.04 | 0.03 | 0.06 | 0.01 | 0.03 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.52 | 0.01 | -2.49% | 2.25% | 17.9% |
| 2 | -1.27 | 0.09 | -1.29% | 1.13% | 8.9% |
| 5 | -0.91 | 0.13 | -0.94% | 0.83% | 6.6% |
| 10 | -0.78 | 0.08 | -0.84% | 0.68% | 5.4% |
| 20 | -0.80 | -0.07 | -0.89% | 0.56% | 4.4% |
| 40 | -0.85 | -0.23 | -0.97% | 0.46% | 3.7% |
| 60 | -0.78 | -0.21 | -0.91% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.00 | -0.00 | 0.00 | 0.00 | 0.00 | -0.00 | -0.02 | -0.01 | 0.02 | 0.04 | 0.01 | 0.01 | 0.02 | 0.01 | 0.01 | 0.02 | 0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.29 | -1.48 | -0.27 | -3.23 | -0.35 | -1.34 |
| 2013 | -0.28 | -1.33 | -2.63 | -1.15 | -4.49 | -1.32 | -2.40 |
| 2014 | 0.06 | 0.10 | -1.02 | 0.12 | -2.67 | 0.33 | -0.61 |
| 2015 | 0.13 | 0.88 | -0.30 | 1.52 | -1.28 | 0.46 | -0.53 |
| 2016 | 0.06 | 0.11 | -1.01 | -0.23 | -2.87 | -0.08 | -1.01 |
| 2017 | 0.17 | 1.76 | 0.55 | 0.54 | -2.38 | 1.80 | 0.81 |
| 2018 | 0.20 | 2.32 | 1.22 | 2.19 | -0.42 | 2.37 | 1.43 |
| 2019 | -0.19 | -0.22 | -1.18 | -0.17 | -2.37 | -0.46 | -1.29 |
| 2020 | -0.22 | -0.94 | -1.70 | -1.45 | -3.32 | -0.90 | -1.51 |
| 2021 | -0.09 | -0.21 | -1.13 | -0.15 | -2.46 | -0.17 | -0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.13

- Top 1% of name-days: 431% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.14%).
- Against the market: long side 0.16% a year (Sharpe 0.25), short side -0.01% (Sharpe -0.02; positive = its names lagged the market); long share 108%. Raw: long 8.02%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.05% | -0.08 | 0.32 |
| mid | 267% | 0.37% | 0.55 | 0.34 |
| high | -131% | -0.18% | -0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.044% | 32.2% | 2201 |
| CLVS@2011-11-16 | CLVS | -0.028% | -20.6% | 1787 |
| PENN@2004-01-02 | PENN | 0.028% | 20.5% | 2517 |
| APA@2004-01-02 | APA | -0.028% | -20.4% | 2482 |
| COHR@2004-01-02 | COHR | -0.026% | -18.6% | 2517 |
| LNG@2004-01-02 | LNG | -0.025% | -18.0% | 2517 |
| NLNK@2011-11-11 | NLNK | -0.024% | -17.7% | 1007 |
| BKS@2004-01-02 | BKS | 0.024% | 17.3% | 1612 |
| AAOI@2013-09-26 | AAOI | 0.024% | 17.2% | 1511 |
| SSYS@2004-01-02 | SSYS | -0.023% | -17.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2333% | 17.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 230.9% | -0.2096% | -15.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00122 | 134.8% | 0.1647% | 12.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1462% | 10.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00128 | 98.0% | 0.1254% | 9.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00073 | 170.8% | -0.1247% | -9.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1244% | 9.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00095 | 130.0% | -0.1234% | -9.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00077 | 145.0% | 0.1117% | 8.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00119 | 92.7% | 0.1106% | 8.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 4509% of the gross P&L (11% of the absolute contributions); top 10 names: -325%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.10% against 0.01%).
- Against the market: long side 0.01% a year (Sharpe 0.02), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 7.89%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1113% | -0.11% | -0.17 | 0.32 |
| mid | 3689% | 0.36% | 0.58 | 0.34 |
| high | -2476% | -0.24% | -0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.039% | 391.8% | 2201 |
| AMC@2013-12-18 | AMC | 0.027% | 270.3% | 1407 |
| CLVS@2011-11-16 | CLVS | -0.026% | -268.5% | 1787 |
| NLNK@2011-11-11 | NLNK | -0.026% | -267.4% | 1007 |
| WRLD@2004-01-02 | WRLD | -0.026% | -262.9% | 2362 |
| BKS@2004-01-02 | BKS | 0.025% | 253.8% | 1612 |
| Z@2011-07-20 | Z | 0.024% | 241.8% | 2349 |
| COHR@2004-01-02 | COHR | -0.023% | -236.1% | 2517 |
| LNG@2004-01-02 | LNG | -0.023% | -230.2% | 2517 |
| EGHT@2004-01-02 | EGHT | -0.021% | -217.9% | 2265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2245% | -228.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00062 | 295.4% | 0.1842% | 187.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1796% | -182.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00117 | 134.8% | 0.1578% | 160.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1318% | 133.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00095 | 121.7% | 0.1160% | 117.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00116 | 98.0% | 0.1139% | 115.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1112% | -113.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00117 | 92.7% | 0.1086% | 110.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00059 | 170.8% | -0.0999% | -101.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.01 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **53,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
