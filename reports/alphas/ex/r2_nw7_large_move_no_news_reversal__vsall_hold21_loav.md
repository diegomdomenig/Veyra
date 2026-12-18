# r2_nw7_large_move_no_news_reversal__vsall_hold21_loav

__vsall_hold21 where dollar volume of k is below 1.5x its 63-session mean.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 15% / -15% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.76% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.01 |
| residual Sharpe after momentum and reversal | 0.73 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.46 |
| rank IC x 100 | -0.04 | 0.02 |
| IC t-stat | -0.31 | 0.12 |
| P&L t-stat, gross, unsmoothed | 0.52 | 0.03 |
| Sharpe, gross, best-net half-life | 0.74 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **0.73** | -0.08 | 0.07 | 0.10 |
| unsmoothed (h0) | 0.16 | -0.24 | 0.02 | 0.30 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.17 | -0.03 | -0.06 | 0.01 | 0.13 | -0.23 | -0.19 | -0.04 | -0.11 | 0.14 | 0.19 | 0.22 | 0.18 | -0.02 | 0.18 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.16 | -2.00% | 2.15% | 17.1% |
| 2 | -0.44 | 0.31 | -1.03% | 1.49% | 11.9% |
| 5 | -0.33 | 0.37 | -0.68% | 1.22% | 9.7% |
| 10 | -0.25 | 0.41 | -0.46% | 0.97% | 7.7% |
| 20 | -0.02 | 0.57 | -0.03% | 0.70% | 5.6% |
| 40 | 0.15 | 0.68 | 0.21% | 0.52% | 4.1% |
| 60 | 0.23 | 0.74 | 0.32% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.02 | -0.02 | 0.02 | -0.01 | 0.06 | 0.11 | 0.20 | 0.20 | 0.11 | 0.12 | 0.15 | 0.21 | 0.24 | 0.20 | 0.16 | 0.09 | 0.16 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.13 | 0.52 | 0.72 | -0.79 | 1.13 | 0.52 |
| 2013 | -0.13 | 0.05 | -0.61 | -0.95 | -2.39 | 0.05 | -0.61 |
| 2014 | -0.25 | 1.18 | 0.65 | 1.39 | 0.32 | 1.18 | 0.65 |
| 2015 | 0.11 | -0.26 | -0.68 | -0.11 | -1.21 | -0.26 | -0.68 |
| 2016 | -0.48 | 0.74 | 0.17 | -0.73 | -1.79 | 0.74 | 0.17 |
| 2017 | 0.64 | 0.11 | -0.48 | -0.89 | -2.13 | 0.11 | -0.48 |
| 2018 | -0.33 | 0.15 | -0.44 | -0.40 | -1.68 | 0.15 | -0.44 |
| 2019 | -0.23 | 0.48 | -0.01 | 2.03 | 0.85 | 0.48 | -0.01 |
| 2020 | -0.17 | 0.95 | 0.56 | -0.52 | -1.08 | 0.95 | 0.56 |
| 2021 | 0.44 | 3.05 | 2.51 | 1.62 | 0.61 | 3.05 | 2.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: 7% of the gross P&L (15% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.01% against 1.01%).
- Against the market: long side 0.24% a year (Sharpe 0.21), short side 0.76% (Sharpe 0.83; positive = its names lagged the market); long share 24%. Raw: long 8.10%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.18% | 0.19 | 0.38 |
| mid | 60% | 0.61% | 0.67 | 0.33 |
| high | 22% | 0.23% | 0.37 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.062% | -6.1% | 984 |
| DPHC@2019-04-17 | RIDE | 0.039% | 3.9% | 128 |
| SGRY@2015-10-01 | SGRY | -0.039% | -3.8% | 464 |
| TROX@2012-06-18 | TROX | -0.037% | -3.7% | 1658 |
| RPD@2015-07-17 | RPD | 0.037% | 3.7% | 861 |
| SM@2004-01-02 | SM | 0.036% | 3.5% | 2307 |
| LXU@2004-01-02 | LXU | -0.032% | -3.1% | 1592 |
| GPAC@2015-10-29 | PRPL | -0.031% | -3.1% | 442 |
| RCPT@2013-05-09 |  | -0.031% | -3.1% | 337 |
| ONCE@2015-01-30 |  | -0.031% | -3.1% | 987 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00150 | 172.2% | -0.2577% | -2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00212 | 114.4% | -0.2419% | -2.4% |  |
| 2014-02-26 | ANIK@2004-01-02 | ANIK | 0.00692 | 33.2% | 0.2294% | 2.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00206 | 95.9% | 0.1979% | 2.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00256 | 75.0% | -0.1922% | -1.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00176 | 106.0% | -0.1870% | -1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00139 | 120.1% | -0.1669% | -1.7% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00234 | -69.3% | -0.1623% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00106 | 146.0% | 0.1550% | 1.5% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00179 | 79.9% | -0.1431% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -117% of the gross P&L (27% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.46% against 0.40%).
- Against the market: long side 0.61% a year (Sharpe 0.32), short side -0.23% (Sharpe -0.12; positive = its names lagged the market); long share 158%. Raw: long 8.50%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.12% | 0.08 | 0.38 |
| mid | 80% | 0.32% | 0.24 | 0.32 |
| high | -11% | -0.04% | -0.04 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | 0.093% | 23.4% | 1490 |
| ASPS@2009-08-10 | ASPS | -0.091% | -22.9% | 2195 |
| ITCI@2014-01-31 | ITCI | 0.076% | 19.2% | 1567 |
| MGNX@2013-10-10 | MGNX | -0.070% | -17.6% | 1714 |
| CVT@2013-08-09 |  | 0.065% | 16.3% | 295 |
| OZM@2007-11-14 | SCU | 0.065% | 16.3% | 78 |
| ANF@2004-01-02 | ANF | -0.061% | -15.4% | 2489 |
| ELF@2016-09-22 | ELF | -0.058% | -14.7% | 1042 |
| ARVN@2018-09-27 | ARVN | -0.058% | -14.7% | 497 |
| IBTX@2013-04-03 | IBTX | -0.057% | -14.5% | 854 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00358 | 230.9% | -0.8274% | -20.8% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.01129 | 65.4% | 0.7384% | 18.6% |  |
| 2016-05-10 | CROX@2006-02-08 | CROX | -0.01547 | 32.7% | -0.5064% | -12.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00462 | 106.0% | -0.4896% | -12.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00394 | 119.6% | -0.4710% | -11.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00535 | -84.5% | 0.4522% | 11.4% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00460 | 95.1% | -0.4375% | -11.0% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00621 | -69.2% | -0.4295% | -10.8% |  |
| 2020-05-26 | ASPS@2009-08-10 | ASPS | -0.01573 | 24.1% | -0.3788% | -9.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00407 | 92.6% | -0.3770% | -9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.11 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **55,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
