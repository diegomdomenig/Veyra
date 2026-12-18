# r2_fs88_line_item_withdrawal__newneg_insw

As __newneg, switch-ins only (diagnostic: re-tagged lines).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.88 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 42% / 1% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0083 / -1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 1.95% |
| daily turnover | 2.3% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / 2.78% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.73 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.15 |
| residual Sharpe after momentum and reversal | 0.75 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.90 |
| rank IC x 100 | -0.31 | -0.28 |
| IC t-stat | -1.33 | -1.36 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.48 |
| Sharpe, gross, best-net half-life | 0.71 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.75** | -0.05 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.18 | 0.23 | -0.05 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | -0.07 | 0.06 | 0.01 | -0.07 | -0.06 | 0.01 | -0.05 | 0.05 | 0.05 | 0.10 | 0.18 | 0.07 | -0.16 | 0.06 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.18 | 0.05% | 0.57% | 4.5% |
| 2 | 0.02 | 0.17 | 0.11% | 0.46% | 3.7% |
| 5 | 0.17 | 0.30 | 0.75% | 0.39% | 3.1% |
| 10 | 0.25 | 0.38 | 1.12% | 0.35% | 2.8% |
| 20 | 0.37 | 0.49 | 1.52% | 0.32% | 2.5% |
| 40 | 0.50 | 0.64 | 1.84% | 0.30% | 2.4% |
| 60 | 0.57 | 0.71 | 1.95% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.36 | -0.37 | -0.32 | -0.31 | -0.35 | -0.33 | -0.34 | -0.32 | -0.29 | -0.32 | -0.30 | -0.28 | -0.28 | -0.24 | -0.24 | -0.29 | -0.32 | -0.30 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.27 | 1.56 | 1.38 | 0.76 | 0.54 | 1.56 | 1.38 |
| 2015 | -0.61 | -0.07 | -0.24 | -0.11 | -0.35 | -0.07 | -0.24 |
| 2016 | -0.42 | 1.86 | 1.69 | 0.44 | 0.26 | 1.86 | 1.69 |
| 2017 | 0.52 | 1.13 | 0.96 | -0.47 | -0.68 | 1.13 | 0.96 |
| 2018 | 0.68 | 0.64 | 0.48 | 0.47 | 0.28 | 0.64 | 0.48 |
| 2019 | -0.74 | -0.31 | -0.46 | -0.55 | -0.73 | -0.31 | -0.46 |
| 2020 | -1.06 | 0.43 | 0.27 | 0.07 | -0.13 | 0.43 | 0.27 |
| 2021 | -1.02 | 1.38 | 1.25 | 0.99 | 0.83 | 1.38 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: -10% of the gross P&L (42% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.74% against 2.43%).
- Against the market: long side -0.35% a year (Sharpe -0.21), short side 2.78% (Sharpe 0.70; positive = its names lagged the market); long share -15%. Raw: long 4.93%, short -2.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.96% | 0.86 | 0.25 |
| mid | 8% | 0.19% | 0.08 | 0.25 |
| high | 12% | 0.29% | 0.16 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KERX@2004-01-02 | KERX | 0.352% | 14.5% | 739 |
| ANAC@2010-11-24 |  | -0.272% | -11.2% | 568 |
| ENPH@2012-03-30 | ENPH | -0.266% | -10.9% | 989 |
| MYOK@2015-10-29 |  | -0.251% | -10.3% | 797 |
| AEGR@2010-10-22 | AEGR | 0.225% | 9.3% | 525 |
| PBYI@2012-10-19 | PBYI | 0.212% | 8.7% | 1911 |
| ESPR@2013-06-26 | ESPR | 0.209% | 8.6% | 1762 |
| DERM@2014-10-03 |  | -0.196% | -8.1% | 755 |
| ADMS@2014-04-10 | ADMS | 0.190% | 7.8% | 819 |
| TSRO@2012-06-28 |  | -0.172% | -7.1% | 1239 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.02515 | 84.4% | -2.1215% | -8.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00797 | 171.6% | -1.3670% | -5.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.01853 | -72.0% | 1.3337% | 5.5% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.02672 | -49.4% | 1.3213% | 5.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01437 | 88.3% | -1.2690% | -5.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.01243 | 92.5% | -1.1491% | -4.7% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.01956 | 58.6% | -1.1468% | -4.7% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.02049 | 55.9% | -1.1458% | -4.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.01631 | 69.6% | -1.1361% | -4.7% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.01750 | -60.5% | 1.0595% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -157% of the gross P&L (49% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.07% against 0.80%).
- Against the market: long side -0.22% a year (Sharpe -0.12), short side 0.98% (Sharpe 0.20; positive = its names lagged the market); long share -29%. Raw: long 3.82%, short -3.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 148% | 1.19% | 0.44 | 0.24 |
| mid | -79% | -0.63% | -0.18 | 0.25 |
| high | 31% | 0.25% | 0.12 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.425% | -53.0% | 1765 |
| ANAC@2010-11-24 |  | -0.368% | -45.9% | 551 |
| TSRO@2012-06-28 |  | -0.323% | -40.2% | 1198 |
| DATA@2013-05-17 |  | 0.246% | 30.6% | 1298 |
| BBIO@2019-06-27 | BBIO | 0.239% | 29.7% | 286 |
| KERX@2004-01-02 | KERX | 0.223% | 27.8% | 725 |
| AIMT@2015-08-06 |  | -0.218% | -27.2% | 917 |
| SIG@2004-11-16 | SIG | 0.212% | 26.4% | 1913 |
| RLYP@2013-11-15 |  | -0.198% | -24.7% | 404 |
| PBYI@2012-10-19 | PBYI | 0.197% | 24.6% | 1850 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.04569 | -72.0% | 3.2892% | 41.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.03715 | 88.3% | -3.2819% | -40.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.01456 | 171.6% | -2.4984% | -31.2% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.03720 | -59.7% | 2.2198% | 27.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.02437 | 84.4% | -2.0554% | -25.6% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.03858 | -49.4% | 1.9075% | 23.8% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | -0.02831 | -65.9% | 1.8646% | 23.3% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.02519 | -67.2% | 1.6931% | 21.1% |  |
| 2016-10-17 | PTCT@2013-06-20 | PTCT | -0.03678 | -39.9% | 1.4691% | 18.3% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.02444 | 58.5% | -1.4288% | -17.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.36 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **50,486**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
