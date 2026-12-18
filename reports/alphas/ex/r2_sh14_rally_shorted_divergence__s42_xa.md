# r2_sh14_rally_shorted_divergence__s42_xa

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), the pure interaction: raw residual (cross-sectional OLS among members, inputs winsorised) on T, up, RR_42 / sigma, RR_21 / sigma and RR_5 / sigma.

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.03 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.10 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1717% / 12% / 25% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.69 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.06 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.05 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.18 | -0.17 |
| residual Sharpe after momentum and reversal | 0.03 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.15 |
| rank IC x 100 | -0.07 | -0.11 |
| IC t-stat | -1.69 | -2.32 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.55 |
| Sharpe, gross, best-net half-life | -0.18 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 | -0.75 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.02 | **0.03** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.18 | -0.15 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.04 | -0.01 | 0.05 | -0.09 | 0.07 | -0.06 | 0.08 | 0.00 | -0.03 | 0.06 | 0.04 | 0.07 | 0.07 | -0.00 | 0.05 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.35 | -0.18 | -3.23% | 2.81% | 22.3% |
| 2 | -1.83 | -0.12 | -1.80% | 1.43% | 11.4% |
| 5 | -1.36 | -0.07 | -1.38% | 1.06% | 8.4% |
| 10 | -1.06 | -0.02 | -1.12% | 0.85% | 6.7% |
| 20 | -0.87 | -0.03 | -0.96% | 0.68% | 5.4% |
| 40 | -0.83 | -0.13 | -0.95% | 0.55% | 4.3% |
| 60 | -0.81 | -0.18 | -0.95% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.05 | -0.04 | -0.05 | -0.01 | -0.01 | -0.03 | -0.03 | -0.01 | -0.01 | -0.01 | -0.02 | -0.03 | -0.02 | -0.04 | -0.03 | -0.04 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.45 | -0.86 | 0.03 | -4.34 | -0.17 | -0.89 |
| 2013 | -0.19 | 0.02 | -1.31 | -0.05 | -3.80 | 0.67 | -0.12 |
| 2014 | -0.04 | 0.31 | -0.88 | -0.48 | -4.03 | 0.01 | -0.70 |
| 2015 | -0.20 | 0.22 | -0.90 | 0.97 | -2.45 | -0.18 | -0.87 |
| 2016 | -0.21 | -0.60 | -1.68 | -1.82 | -5.08 | -0.23 | -0.95 |
| 2017 | 0.00 | 0.03 | -1.13 | -1.38 | -4.73 | 0.97 | 0.30 |
| 2018 | 0.37 | 2.93 | 1.76 | 4.38 | 0.96 | 2.28 | 1.55 |
| 2019 | -0.15 | -0.65 | -1.59 | 0.17 | -2.68 | -1.74 | -2.37 |
| 2020 | -0.17 | -0.63 | -1.34 | -1.11 | -3.48 | -0.82 | -1.26 |
| 2021 | -0.19 | -1.27 | -2.26 | -1.48 | -4.28 | -1.42 | -2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.02

- Top 1% of name-days: -1717% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.10% against -0.02%).
- Against the market: long side 0.19% a year (Sharpe 0.29), short side -0.21% (Sharpe -0.32; positive = its names lagged the market); long share -1153%. Raw: long 8.05%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -319% | 0.07% | 0.11 | 0.32 |
| mid | -226% | 0.05% | 0.08 | 0.34 |
| high | 645% | -0.14% | -0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | -0.029% | 129.3% | 1829 |
| EVH@2015-06-05 | EVH | -0.025% | 113.5% | 1272 |
| TDSC@2004-01-02 | DDD | 0.024% | -107.6% | 2406 |
| PENN@2004-01-02 | PENN | 0.024% | -106.9% | 2517 |
| TREE@2008-08-21 | TREE | 0.024% | -105.7% | 1714 |
| APA@2004-01-02 | APA | -0.023% | 102.0% | 2468 |
| GLOG@2012-03-30 | GLOG | -0.023% | 101.4% | 1483 |
| INGN@2014-02-14 | INGN | 0.023% | -101.1% | 1588 |
| PCYC@2004-01-02 |  | 0.022% | -97.0% | 857 |
| COHR@2004-01-02 | COHR | -0.022% | 96.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2282% | -102.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2003% | 89.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00117 | 171.6% | 0.2003% | -89.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00122 | 121.7% | 0.1481% | -66.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00114 | 130.0% | -0.1478% | 66.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1414% | 63.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00118 | 114.4% | -0.1344% | 60.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00067 | 168.1% | 0.1133% | -50.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00087 | 119.6% | -0.1037% | 46.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00112 | 89.7% | 0.1001% | -44.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: -269% of the gross P&L (11% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.25% against -0.17%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side -0.17% (Sharpe -0.27; positive = its names lagged the market); long share 4%. Raw: long 7.87%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -98% | 0.17% | 0.27 | 0.32 |
| mid | 74% | -0.13% | -0.20 | 0.34 |
| high | 124% | -0.21% | -0.37 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.026% | -15.3% | 868 |
| EAT@2004-01-02 | EAT | 0.023% | -13.5% | 2517 |
| GBX@2004-01-02 | GBX | 0.023% | -13.3% | 2517 |
| NPTN@2011-02-02 | NPTN | -0.021% | 12.5% | 1205 |
| EPZM@2013-05-31 | EPZM | -0.021% | 12.1% | 1756 |
| RCL@2004-01-02 | RCL | -0.021% | 12.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.021% | 12.0% | 1504 |
| UCO@2004-01-02 | AROC | 0.021% | -12.0% | 1983 |
| ALV@2004-01-02 | ALV | 0.020% | -11.8% | 2517 |
| WLK@2004-08-11 | WLK | 0.020% | -11.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2126% | 12.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1546% | -9.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00107 | 114.4% | -0.1226% | 7.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00083 | 145.0% | 0.1204% | -7.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1159% | -6.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00088 | 130.0% | -0.1147% | 6.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00094 | 121.7% | 0.1146% | -6.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00037 | 295.4% | 0.1085% | -6.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00096 | 112.4% | 0.1074% | -6.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00078 | 134.8% | 0.1051% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.21 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **54,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
