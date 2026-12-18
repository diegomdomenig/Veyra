# r2_in32_plan_stop__qtr

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); quarterly cadence (variant c): calendar quarters in place of months, flagged sales in each of the 4 quarters before quarter m, none with a trade date in m known by the 8th session after it; the price test over the 2 quarters before m.

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 297% / 27% / 91% |
| rank IC (1 session ahead), mean | -0.0055 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.54 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0102 / -2.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.71% / -0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.41 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.38 |
| residual Sharpe after momentum and reversal | 0.34 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.40 |
| rank IC x 100 | -0.55 | -0.46 |
| IC t-stat | -2.54 | -2.57 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.26 |
| Sharpe, gross, best-net half-life | 0.51 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.22 |
| best-net half-life | 60 | 5 |
| style R² | 0.35 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.34** | 0.23 | 0.03 | 0.19 |
| unsmoothed (h0) | 0.48 | 0.35 | 0.22 | 0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.19 | -0.02 | 0.02 | 0.09 | 0.39 | -0.06 | 0.41 | -0.02 | -0.36 | -0.29 | -0.30 | -0.28 | 0.32 | 0.35 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.48 | 0.49% | 0.65% | 5.2% |
| 2 | 0.23 | 0.49 | 0.68% | 0.49% | 3.9% |
| 5 | 0.24 | 0.49 | 0.69% | 0.46% | 3.6% |
| 10 | 0.18 | 0.42 | 0.49% | 0.43% | 3.4% |
| 20 | 0.13 | 0.37 | 0.33% | 0.40% | 3.2% |
| 40 | 0.23 | 0.46 | 0.55% | 0.33% | 2.6% |
| 60 | 0.27 | 0.51 | 0.64% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.55 | -0.51 | -0.43 | -0.45 | -0.39 | -0.40 | -0.46 | -0.44 | -0.57 | -0.56 | -0.53 | -0.49 | -0.47 | -0.41 | -0.42 | -0.42 | -0.44 | -0.45 | -0.53 | -0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 2.13 | 1.86 | 0.12 | -0.15 | 2.13 | 1.86 |
| 2013 | -0.60 | 0.71 | 0.41 | -0.59 | -0.92 | 0.71 | 0.41 |
| 2014 | -0.71 | 0.07 | -0.23 | 1.15 | 0.80 | 0.07 | -0.23 |
| 2015 | -0.09 | 0.41 | 0.12 | 0.53 | 0.18 | 0.41 | 0.12 |
| 2016 | -0.27 | -2.49 | -2.73 | -1.70 | -1.99 | -2.49 | -2.73 |
| 2017 | -1.12 | 1.80 | 1.52 | 1.05 | 0.67 | 1.80 | 1.52 |
| 2018 | -0.85 | 0.76 | 0.54 | 1.05 | 0.73 | 0.76 | 0.54 |
| 2019 | -0.95 | 0.05 | -0.18 | 0.15 | -0.16 | 0.05 | -0.18 |
| 2020 | -1.46 | 1.43 | 1.25 | 0.95 | 0.69 | 1.43 | 1.25 |
| 2021 | 0.58 | 0.36 | 0.14 | 2.11 | 1.82 | 0.36 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 297% of the gross P&L (27% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.19% against 1.20%).
- Against the market: long side 1.71% a year (Sharpe 0.50), short side -0.47% (Sharpe -0.26; positive = its names lagged the market); long share 138%. Raw: long 9.53%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.66% | 0.60 | 0.23 |
| mid | -36% | -0.43% | -0.36 | 0.30 |
| high | 81% | 0.97% | 0.61 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.152% | 12.7% | 2517 |
| TDSC@2004-01-02 | DDD | 0.129% | 10.8% | 2434 |
| ACN@2004-01-02 | ACN | 0.115% | 9.6% | 2517 |
| ICE@2005-11-16 | ICE | 0.108% | 9.0% | 2517 |
| QTWO@2014-03-20 | QTWO | 0.104% | 8.7% | 1300 |
| AMZN@2004-01-02 | AMZN | 0.101% | 8.4% | 2517 |
| ILMN@2004-01-02 | ILMN | 0.099% | 8.3% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.094% | 7.9% | 2517 |
| ABMD@2004-01-02 | ABMD | 0.092% | 7.7% | 2509 |
| PANW@2012-07-20 | PANW | 0.092% | 7.7% | 2120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-23 | MAPP@2007-10-05 | MAPP | 0.01058 | 58.6% | 0.6202% | 5.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00619 | 92.4% | 0.5725% | 4.8% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00864 | 59.1% | 0.5108% | 4.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00478 | 106.0% | 0.5070% | 4.2% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00813 | -61.9% | -0.5036% | -4.2% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00565 | -65.9% | -0.3721% | -3.1% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00566 | 65.0% | 0.3675% | 3.1% |  |
| 2020-03-16 | PFGC@2015-10-01 | PFGC | 0.00857 | -42.6% | -0.3649% | -3.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00417 | -86.4% | -0.3600% | -3.0% | yes |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.00820 | 43.1% | 0.3532% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 468% of the gross P&L (39% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.27% against 1.37%).
- Against the market: long side 2.24% a year (Sharpe 0.59), short side -0.81% (Sharpe -0.42; positive = its names lagged the market); long share 157%. Raw: long 8.93%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.03% | 0.72 | 0.21 |
| mid | -20% | -0.27% | -0.17 | 0.28 |
| high | 45% | 0.61% | 0.31 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRTX@2004-01-02 | VRTX | 0.168% | 12.3% | 2303 |
| RAX@2008-08-08 |  | 0.156% | 11.4% | 1128 |
| FTNT@2009-11-18 | FTNT | 0.144% | 10.5% | 2303 |
| ENSG@2007-11-09 | ENSG | 0.130% | 9.5% | 2303 |
| SAVE@2011-05-26 | SAVE | 0.117% | 8.6% | 2255 |
| AVAV@2007-01-23 | AVAV | 0.113% | 8.3% | 2303 |
| ONNN@2004-01-02 | ON | -0.113% | -8.3% | 2303 |
| SAIL@2017-11-17 | SAIL | 0.110% | 8.1% | 714 |
| STX@2004-01-02 | STX | 0.110% | 8.0% | 2303 |
| SNCR@2006-06-15 | SNCR | 0.104% | 7.6% | 1489 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01203 | 92.4% | 1.1116% | 8.1% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01378 | 61.9% | 0.8533% | 6.2% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.01933 | 43.1% | 0.8325% | 6.1% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.01577 | -44.2% | -0.6977% | -5.1% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.01568 | -43.6% | -0.6841% | -5.0% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.01037 | 65.0% | 0.6739% | 4.9% |  |
| 2012-05-03 | KNSY@2004-01-02 | KNSY | 0.01863 | 32.1% | 0.5986% | 4.4% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.01115 | 52.6% | 0.5865% | 4.3% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.01029 | 56.9% | 0.5859% | 4.3% |  |
| 2012-11-05 | BMRN@2004-01-02 | BMRN | 0.01785 | 31.2% | 0.5564% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.43 | -0.82 |

## Trials

Trials in this window, every evaluation counted: **69,918**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
