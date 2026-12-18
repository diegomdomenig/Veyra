# r2_ea71_runup_reversal_into_release__small

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(2), regular reporters, JR weight, less liquid half (63-session dollar volume rank through t-1); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.17 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.09 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 111% / 24% / -416% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.02 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -3.27 |
| annual return, net of 5 bps | -2.13% |
| daily turnover | 13.8% |
| cost-model cost a year | 15.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / -1.70% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.26 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | -0.35 | 0.10 |
| residual Sharpe after momentum and reversal | -0.17 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | 0.24 |
| rank IC x 100 | 0.04 | 0.08 |
| IC t-stat | 0.48 | 1.03 |
| P&L t-stat, gross, unsmoothed | -1.02 | 0.29 |
| Sharpe, gross, best-net half-life | -0.06 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.07 |
| best-net half-life | 5 | 2 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.06 | **-0.17** | -0.03 | 0.17 | 0.02 |
| unsmoothed (h0) | -0.35 | -0.40 | 0.01 | 0.16 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.08 | 0.02 | -0.04 | -0.01 | 0.03 | -0.01 | -0.13 | -0.00 | -0.07 | 0.04 | 0.00 | 0.04 | 0.02 | -0.02 | 0.03 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.35 | -7.44% | 4.35% | 34.5% |
| 2 | -0.61 | -0.23 | -3.89% | 2.35% | 18.6% |
| 5 | -0.50 | -0.06 | -2.13% | 1.74% | 13.8% |
| 10 | -0.97 | -0.46 | -3.21% | 1.53% | 12.1% |
| 20 | -0.90 | -0.53 | -2.17% | 0.70% | 5.6% |
| 40 | -0.94 | -0.63 | -2.05% | 0.48% | 3.8% |
| 60 | -0.99 | -0.69 | -2.10% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.06 | -0.05 | -0.00 | 0.16 | -0.04 | 0.04 | 0.00 | 0.04 | -0.03 | 0.12 | 0.05 | 0.10 | 0.08 | -0.00 | 0.02 | -0.24 | -0.15 | -0.11 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.01 | 0.62 | 0.04 | 0.49 | -0.23 | 0.62 | 0.04 |
| 2015 | 0.10 | -0.44 | -0.96 | -1.57 | -2.31 | -0.44 | -0.96 |
| 2016 | -0.01 | -1.79 | -2.38 | -0.66 | -1.30 | -1.79 | -2.38 |
| 2017 | 0.17 | 0.60 | 0.17 | 1.03 | 0.48 | 0.60 | 0.17 |
| 2018 | -0.16 | -0.05 | -0.43 | -0.94 | -1.66 | -0.05 | -0.43 |
| 2019 | -0.02 | -1.12 | -1.68 | -1.46 | -1.82 | -1.12 | -1.68 |
| 2020 | 0.16 | -0.19 | -0.71 | -0.25 | -0.77 | -0.19 | -0.71 |
| 2021 | 0.06 | 2.01 | 1.34 | 1.37 | 0.47 | 2.01 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.06

- Top 1% of name-days: 111% of the gross P&L (24% of the absolute contributions); top 10 names: -416%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.36% against -0.26%).
- Against the market: long side 1.45% a year (Sharpe 0.38), short side -1.70% (Sharpe -0.48; positive = its names lagged the market); long share -583%. Raw: long 4.07%, short -4.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 239% | -0.63% | -0.18 | 0.33 |
| mid | -139% | 0.37% | 0.18 | 0.17 |
| high | 0% | -0.00% | -0.20 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.436% | -164.7% | 155 |
| METH@2004-01-09 | MEI | 0.432% | -163.1% | 62 |
| EGBN@2004-01-02 | EGBN | 0.272% | -102.8% | 875 |
| GIII@2004-01-02 | GIII | 0.238% | -89.8% | 82 |
| MGNX@2013-10-10 | MGNX | 0.186% | -70.5% | 491 |
| ADTN@2004-01-02 | ADTN | -0.184% | 69.6% | 480 |
| RMBS@2004-01-02 | RMBS | 0.176% | -66.6% | 658 |
| AMKR@2004-01-02 | AMKR | -0.165% | 62.4% | 837 |
| SPSC@2010-04-22 | SPSC | -0.148% | 56.0% | 813 |
| TBK@2014-11-07 | TBK | -0.142% | 53.8% | 473 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-06 | METH@2004-01-09 | MEI | -0.13317 | -19.8% | 2.6387% | -99.8% |  |
| 2017-09-08 | ZUMZ@2005-05-06 | ZUMZ | 0.10767 | 23.5% | 2.5286% | -95.7% |  |
| 2019-07-18 | EGBN@2004-01-02 | EGBN | -0.05904 | -26.8% | 1.5797% | -59.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00681 | 230.9% | 1.5729% | -59.5% |  |
| 2018-12-07 | CMTL@2004-01-02 | CMTL | 0.13135 | 12.0% | 1.5721% | -59.5% |  |
| 2020-07-15 | EGBN@2004-01-02 | EGBN | 0.16936 | 9.0% | 1.5240% | -57.7% |  |
| 2018-12-10 | CMTL@2004-01-02 | CMTL | 0.15343 | -9.6% | -1.4728% | 55.7% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.03862 | -29.8% | 1.1526% | -43.6% |  |
| 2015-10-20 | RMBS@2004-01-02 | RMBS | -0.03747 | -28.0% | 1.0494% | -39.7% |  |
| 2018-12-06 | GIII@2004-01-02 | GIII | -0.07204 | -14.4% | 1.0340% | -39.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 124% of the gross P&L (20% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -2.32% against -3.03%).
- Against the market: long side 0.62% a year (Sharpe 0.10), short side -3.62% (Sharpe -0.54; positive = its names lagged the market); long share -21%. Raw: long 2.56%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -3.17% | -0.42 | 0.19 |
| mid | -5% | 0.14% | 0.04 | 0.09 |
| high | -0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NMBL@2013-12-13 | NMBL | 0.699% | -23.1% | 8 |
| PBYI@2012-10-19 | PBYI | -0.632% | 20.9% | 33 |
| RRGB@2004-01-02 | RRGB | -0.435% | 14.4% | 32 |
| VRAY@2016-03-31 | VRAY | -0.370% | 12.2% | 8 |
| EGBN@2004-01-02 | EGBN | 0.335% | -11.1% | 73 |
| GB@2004-01-02 | ITGR | -0.319% | 10.5% | 94 |
| LPSN@2004-01-02 | LPSN | -0.315% | 10.4% | 49 |
| ZGNX@2010-11-23 | ZGNX | 0.303% | -10.0% | 56 |
| SGMS@2004-01-02 | SGMS | -0.286% | 9.4% | 21 |
| ECPG@2004-01-02 | ECPG | 0.277% | -9.2% | 65 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.15219 | 50.9% | -7.7439% | 25.6% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.19235 | 40.0% | -7.6910% | 25.4% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.15286 | 46.3% | 7.0743% | -23.4% |  |
| 2020-08-11 | OMER@2009-10-08 | OMER | -0.18344 | -25.5% | 4.6721% | -15.4% |  |
| 2018-05-23 | RRGB@2004-01-02 | RRGB | 0.22535 | -18.2% | -4.1026% | 13.6% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.06321 | -54.0% | -3.4138% | 11.3% |  |
| 2017-05-11 | LPSN@2004-01-02 | LPSN | -0.14509 | 22.6% | -3.2852% | 10.9% |  |
| 2019-03-13 | VRA@2010-10-21 | VRA | -0.11801 | 21.8% | -2.5755% | 8.5% |  |
| 2018-08-09 | MHLD@2008-05-06 | MHLD | 0.06130 | -41.3% | -2.5335% | 8.4% |  |
| 2016-11-10 | ECPG@2004-01-02 | ECPG | 0.07279 | 34.6% | 2.5204% | -8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.01 | nan |

## Trials

Trials in this window, every evaluation counted: **68,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
