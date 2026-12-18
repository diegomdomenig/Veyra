# r2_ea71_runup_reversal_into_release__lb1_1530_small

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), regular reporters, JR weight, less liquid half (63-session dollar volume rank through t-1); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.01 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.05 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -122% / 21% / -417% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0102 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.99 |
| Sharpe, net of the cost model ($100M) | -5.03 |
| annual return, net of 5 bps | -2.79% |
| daily turnover | 22.6% |
| cost-model cost a year | 31.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / -0.99% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 31% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.16 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.02 | 0.03 |
| residual Sharpe after momentum and reversal | -0.01 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.18 |
| rank IC x 100 | 0.21 | 0.17 |
| IC t-stat | 2.24 | 1.75 |
| P&L t-stat, gross, unsmoothed | -0.07 | 0.09 |
| Sharpe, gross, best-net half-life | 0.03 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.44 |
| best-net half-life | 2 | 10 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.05 | **-0.01** | -0.08 | 0.11 | 0.03 |
| unsmoothed (h0) | -0.02 | -0.02 | -0.04 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.04 | 0.04 | -0.01 | -0.03 | 0.04 | -0.01 | -0.14 | 0.00 | -0.02 | 0.08 | 0.00 | -0.01 | 0.01 | 0.01 | 0.04 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.02 | -5.56% | 5.35% | 42.5% |
| 2 | -0.57 | 0.03 | -2.79% | 2.85% | 22.6% |
| 5 | -0.63 | -0.02 | -2.34% | 2.15% | 17.0% |
| 10 | -0.58 | 0.05 | -1.90% | 1.91% | 15.2% |
| 20 | -0.75 | -0.31 | -1.97% | 0.98% | 7.8% |
| 40 | -0.80 | -0.45 | -1.74% | 0.56% | 4.4% |
| 60 | -0.82 | -0.50 | -1.79% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.05 | -0.12 | 0.06 | -0.16 | 0.02 | -0.03 | -0.00 | -0.08 | 0.06 | -0.09 | 0.04 | 0.11 | 0.03 | -0.06 | -0.03 | 0.03 | -0.07 | 0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.38 | 0.80 | 0.13 | 0.23 | -0.77 | 0.59 | -0.11 |
| 2015 | 0.37 | -0.38 | -1.06 | -0.10 | -0.93 | -0.64 | -1.42 |
| 2016 | 0.25 | -0.92 | -1.82 | 0.86 | -0.07 | 0.17 | -0.76 |
| 2017 | 0.18 | 0.17 | -0.69 | -0.61 | -1.40 | -0.52 | -1.47 |
| 2018 | 0.25 | -0.09 | -0.74 | -0.52 | -1.50 | 0.51 | -0.05 |
| 2019 | 0.01 | -1.55 | -2.18 | -1.71 | -2.45 | -1.74 | -2.42 |
| 2020 | 0.12 | 1.19 | 0.59 | 1.64 | 0.87 | 0.77 | 0.23 |
| 2021 | 0.20 | 1.08 | 0.31 | 0.15 | -0.81 | 0.63 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.05

- Top 1% of name-days: -122% of the gross P&L (21% of the absolute contributions); top 10 names: -417%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.15% against 0.16%).
- Against the market: long side 1.18% a year (Sharpe 0.34), short side -1.03% (Sharpe -0.32; positive = its names lagged the market); long share 788%. Raw: long 5.37%, short -5.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -282% | -0.44% | -0.15 | 0.39 |
| mid | 390% | 0.61% | 0.30 | 0.21 |
| high | -8% | -0.01% | -0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EGBN@2004-01-02 | EGBN | -0.418% | -267.3% | 1068 |
| WAL@2005-06-30 | WAL | -0.286% | -183.0% | 484 |
| IIIN@2004-09-28 | IIIN | 0.180% | 115.0% | 339 |
| RCII@2004-01-02 | RCII | 0.132% | 84.3% | 783 |
| LXU@2004-01-02 | LXU | -0.130% | -82.9% | 367 |
| SMCI@2007-03-29 | SMCI | -0.128% | -81.8% | 338 |
| SWIR@2004-01-02 | SWIR | 0.127% | 81.2% | 936 |
| SFBS@2014-05-14 | SFBS | -0.126% | -80.8% | 999 |
| CTCT@2007-10-03 | CTCT | -0.115% | -73.5% | 268 |
| GBCI@2004-01-02 | GBCI | 0.113% | 72.1% | 1280 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-18 | EGBN@2004-01-02 | EGBN | 0.09523 | -26.8% | -2.5477% | -163.0% |  |
| 2018-07-19 | IIIN@2004-09-28 | IIIN | 0.08305 | 18.1% | 1.5009% | 96.0% |  |
| 2018-07-19 | RECN@2004-01-02 | RECN | -0.07291 | -17.2% | 1.2542% | 80.2% |  |
| 2020-07-15 | EGBN@2004-01-02 | EGBN | -0.13176 | 9.0% | -1.1856% | -75.8% |  |
| 2015-10-16 | WAL@2005-06-30 | WAL | -0.31674 | 3.7% | -1.1653% | -74.5% |  |
| 2015-10-15 | WAL@2005-06-30 | WAL | -0.35759 | 3.2% | -1.1349% | -72.6% |  |
| 2015-01-22 | WBS@2004-01-02 | WBS | 0.11645 | 7.8% | 0.9081% | 58.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.01583 | -54.0% | -0.8547% | -54.7% |  |
| 2021-04-20 | WTFC@2004-01-02 | WTFC | -0.12953 | -6.4% | 0.8344% | 53.4% |  |
| 2019-07-16 | WTFC@2004-01-02 | WTFC | 0.11725 | -7.1% | -0.8336% | -53.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 1290% of the gross P&L (19% of the absolute contributions); top 10 names: 133%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.64% against -0.14%).
- Against the market: long side 1.37% a year (Sharpe 0.26), short side -1.52% (Sharpe -0.26; positive = its names lagged the market); long share -951%. Raw: long 3.47%, short -3.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 775% | -1.12% | -0.18 | 0.18 |
| mid | -675% | 0.97% | 0.26 | 0.09 |
| high | -0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NMBL@2013-12-13 | NMBL | -0.580% | 402.3% | 7 |
| LXU@2004-01-02 | LXU | -0.510% | 353.3% | 38 |
| ECPG@2004-01-02 | ECPG | 0.465% | -322.7% | 65 |
| ENV@2010-07-29 | ENV | 0.439% | -304.4% | 51 |
| OMER@2009-10-08 | OMER | 0.404% | -279.8% | 46 |
| VRAY@2016-03-31 | VRAY | -0.398% | 275.9% | 7 |
| EGBN@2004-01-02 | EGBN | -0.349% | 241.9% | 73 |
| FLDM@2011-02-10 | FLDM | 0.340% | -235.6% | 48 |
| NEWR@2014-12-12 | NEWR | -0.274% | 190.0% | 28 |
| FGEN@2014-11-14 | FGEN | 0.271% | -188.2% | 58 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-07 | NMBL@2013-12-13 | NMBL | -0.12924 | 46.3% | -5.9813% | 415.3% |  |
| 2020-08-11 | OMER@2009-10-08 | OMER | -0.23066 | -25.5% | 5.8746% | -407.9% |  |
| 2015-11-09 | LXU@2004-01-02 | LXU | 0.21004 | -19.2% | -4.0250% | 279.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.07213 | -54.0% | -3.8952% | 270.4% |  |
| 2016-11-10 | ECPG@2004-01-02 | ECPG | 0.09571 | 34.6% | 3.3139% | -230.1% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.08471 | -35.0% | 2.9662% | -205.9% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | -0.07633 | 38.5% | -2.9403% | 204.1% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.03671 | -71.8% | -2.6375% | 183.1% |  |
| 2017-03-02 | TSAI@2004-01-02 | ACIW | 0.14069 | 15.7% | 2.2127% | -153.6% |  |
| 2017-03-02 | BPA@2004-01-02 | ANIP | 0.18056 | -12.1% | -2.1891% | 152.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.11 | nan |

## Trials

Trials in this window, every evaluation counted: **69,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
