# r2_nw19_news_day_momentum__small

Main, small half only (market-cap rank > 1,000), gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.34** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.26 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.54 / -0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -132% / 27% / -54% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -1.73 |
| IC t-stat (Newey-West, 10 lags) | -5.83 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0075 / -6.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -2.25% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / -1.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.34 | -0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.43 | -0.45 |
| residual Sharpe after momentum and reversal | -0.26 | -0.37 |
| Sharpe, gross, returns clipped at ±30% | -0.54 | -0.58 |
| rank IC x 100 | -0.31 | -0.39 |
| IC t-stat | -5.83 | -6.85 |
| P&L t-stat, gross, unsmoothed | -1.28 | -1.30 |
| Sharpe, gross, best-net half-life | -0.34 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.34 | **-0.26** | -0.33 | 0.04 | 0.11 |
| unsmoothed (h0) | -0.43 | -0.35 | -0.35 | 0.04 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | 0.07 | -0.02 | -0.02 | 0.21 | -0.28 | -0.02 | -0.14 | -0.16 | 0.12 | 0.10 | -0.01 | 0.09 | -0.07 | 0.16 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.43 | -3.87% | 1.53% | 12.1% |
| 2 | -0.63 | -0.40 | -3.06% | 0.86% | 6.8% |
| 5 | -0.59 | -0.39 | -2.82% | 0.69% | 5.5% |
| 10 | -0.56 | -0.38 | -2.65% | 0.60% | 4.7% |
| 20 | -0.54 | -0.38 | -2.54% | 0.53% | 4.2% |
| 40 | -0.51 | -0.35 | -2.33% | 0.48% | 3.8% |
| 60 | -0.50 | -0.34 | -2.25% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.26 | -0.28 | -0.28 | -0.26 | -0.27 | -0.30 | -0.30 | -0.30 | -0.28 | -0.28 | -0.28 | -0.27 | -0.28 | -0.24 | -0.28 | -0.25 | -0.26 | -0.23 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.65 | -0.84 | -0.54 | -1.01 | -0.65 | -0.84 |
| 2013 | -0.21 | -0.28 | -0.48 | 0.75 | 0.27 | -0.28 | -0.48 |
| 2014 | -0.35 | -0.26 | -0.47 | -0.79 | -1.31 | -0.26 | -0.47 |
| 2015 | -0.49 | -2.15 | -2.34 | -2.43 | -2.85 | -2.15 | -2.34 |
| 2016 | -0.52 | -0.08 | -0.25 | -0.67 | -1.01 | -0.08 | -0.25 |
| 2017 | -0.13 | -0.69 | -0.86 | -0.95 | -1.32 | -0.69 | -0.86 |
| 2018 | -0.44 | -1.28 | -1.44 | -1.00 | -1.32 | -1.28 | -1.44 |
| 2019 | -0.16 | 0.51 | 0.36 | 0.26 | -0.07 | 0.51 | 0.36 |
| 2020 | -0.37 | 1.16 | 1.03 | 1.18 | 0.87 | 1.16 | 1.03 |
| 2021 | -0.25 | -0.70 | -0.82 | -0.77 | -1.06 | -0.70 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.34

- Top 1% of name-days: -132% of the gross P&L (27% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -2.21% against -1.53%).
- Against the market: long side -0.16% a year (Sharpe -0.03), short side -1.35% (Sharpe -0.24; positive = its names lagged the market); long share 11%. Raw: long 7.68%, short -9.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | -1.00% | -0.35 | 0.42 |
| mid | 68% | -1.04% | -0.35 | 0.49 |
| high | -33% | 0.51% | 0.24 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.431% | -28.2% | 985 |
| CLVS@2011-11-16 | CLVS | -0.373% | 24.4% | 1904 |
| AVII@2004-01-02 | SRPT | 0.311% | -20.3% | 2328 |
| AXSM@2015-11-19 | AXSM | 0.274% | -17.9% | 695 |
| GME@2004-01-02 | GME | 0.266% | -17.4% | 2285 |
| MNK@2013-07-01 | MNK | 0.250% | -16.3% | 471 |
| BLNK@2018-02-14 | BLNK | 0.188% | -12.3% | 336 |
| ONCE@2015-01-30 |  | -0.183% | 12.0% | 987 |
| AEGR@2010-10-22 | AEGR | -0.167% | 10.9% | 817 |
| PCRX@2011-02-03 | PCRX | -0.164% | 10.7% | 2347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01020 | 230.9% | 2.3543% | -15.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01118 | 120.1% | -1.3428% | 8.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00671 | 199.7% | 1.3394% | -8.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.01372 | 87.3% | 1.1973% | -7.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01107 | 95.9% | 1.0616% | -6.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.01299 | -81.2% | 1.0540% | -6.9% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00642 | 145.0% | 0.9302% | -6.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.01410 | 62.5% | 0.8817% | -5.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01339 | 61.9% | 0.8291% | -5.4% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.01095 | 72.9% | 0.7980% | -5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: -149% of the gross P&L (16% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -2.26% against -2.10%).
- Against the market: long side -0.59% a year (Sharpe -0.09), short side -1.51% (Sharpe -0.25; positive = its names lagged the market); long share 28%. Raw: long 7.29%, short -9.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | -0.99% | -0.33 | 0.40 |
| mid | 83% | -1.74% | -0.52 | 0.51 |
| high | -30% | 0.63% | 0.27 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.379% | 18.0% | 1678 |
| CLVS@2011-11-16 | CLVS | -0.315% | 15.0% | 1721 |
| NVAX@2004-01-02 | NVAX | 0.303% | -14.4% | 554 |
| MNK@2013-07-01 | MNK | 0.253% | -12.1% | 471 |
| GME@2004-01-02 | GME | 0.211% | -10.1% | 854 |
| AXSM@2015-11-19 | AXSM | 0.204% | -9.7% | 668 |
| ARNA@2004-01-02 | ARNA | 0.202% | -9.6% | 1411 |
| MVIS@2004-01-02 | MVIS | -0.187% | 8.9% | 232 |
| CHRS@2014-11-06 | CHRS | 0.187% | -8.9% | 1182 |
| ONCE@2015-01-30 | ONCE | -0.185% | 8.8% | 771 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00676 | 199.7% | 1.3508% | -6.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.01397 | 87.3% | 1.2194% | -5.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00994 | 120.1% | -1.1935% | 5.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00810 | 145.0% | 1.1743% | -5.6% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01480 | 74.6% | -1.1038% | 5.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01070 | 95.9% | 1.0268% | -4.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00997 | 92.8% | -0.9251% | 4.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.01132 | -81.2% | 0.9186% | -4.4% | yes |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01332 | 68.6% | -0.9142% | 4.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00798 | 112.4% | -0.8968% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.47 | -0.38 |

## Trials

Trials in this window, every evaluation counted: **70,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
