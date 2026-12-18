# r2_lc11_passenger_rev

Minus the passenger's same-sign standardised residual move of t-1, when an article known on t-1 (2-5 tickers) names it with a bigger |z|>2 mover and it has no own single-ticker article on t-1 or t-2; 0 elsewhere [D].

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.20 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.10 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 116% / 49% / 111% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0206 / -1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.76 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.63 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / -0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.25 | -0.28 |
| residual Sharpe after momentum and reversal | -0.20 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | 0.00 |
| rank IC x 100 | -0.03 | 0.01 |
| IC t-stat | -0.11 | 0.07 |
| P&L t-stat, gross, unsmoothed | -0.76 | -0.86 |
| Sharpe, gross, best-net half-life | -0.16 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.44 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.09 | **-0.20** | 0.03 | 0.15 | 0.02 |
| unsmoothed (h0) | -0.25 | -0.29 | 0.00 | 0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | -0.05 | 0.05 | -0.02 | -0.01 | -0.12 | -0.11 | 0.04 | -0.08 | 0.00 | 0.05 | 0.09 | 0.07 | 0.01 | 0.05 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.88 | -0.25 | -22.17% | 20.00% | 158.8% |
| 2 | -1.63 | -0.09 | -7.55% | 6.87% | 54.5% |
| 5 | -1.17 | -0.13 | -4.25% | 3.51% | 27.9% |
| 10 | -0.87 | -0.12 | -2.73% | 2.09% | 16.6% |
| 20 | -0.69 | -0.12 | -1.86% | 1.30% | 10.3% |
| 40 | -0.61 | -0.16 | -1.52% | 0.88% | 7.0% |
| 60 | -0.61 | -0.21 | -1.52% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.25 | -0.27 | -0.16 | 0.12 | -0.20 | 0.13 | 0.08 | 0.45 | 0.19 | -0.22 | 0.07 | -0.10 | 0.22 | -0.06 | 0.19 | 0.13 | -0.01 | 0.30 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.02 | -1.69 | -1.27 | -3.91 | 0.78 | 0.16 |
| 2013 | -0.45 | -0.64 | -2.64 | -1.78 | -5.42 | 0.06 | -0.51 |
| 2014 | -0.39 | 0.26 | -2.23 | 0.45 | -3.15 | 1.21 | 0.44 |
| 2015 | 0.28 | -0.54 | -2.28 | -1.02 | -3.71 | -0.88 | -1.39 |
| 2016 | 0.95 | -0.30 | -2.59 | -0.07 | -3.48 | 0.53 | -0.09 |
| 2017 | 1.67 | 2.19 | 0.16 | 1.84 | -0.98 | 2.09 | 1.46 |
| 2018 | -0.18 | 0.94 | -0.87 | 1.16 | -2.08 | 0.52 | -0.13 |
| 2019 | -0.76 | -1.26 | -2.82 | -1.42 | -4.07 | 0.24 | -0.32 |
| 2020 | -1.60 | -1.26 | -2.37 | -0.49 | -2.18 | -0.60 | -0.96 |
| 2021 | -0.50 | 0.18 | -0.64 | 0.08 | -1.80 | -1.88 | -2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.09

- Top 1% of name-days: 116% of the gross P&L (49% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.42% against -0.43%).
- Against the market: long side -1.65% a year (Sharpe -0.49), short side 1.24% (Sharpe 0.29; positive = its names lagged the market); long share 395%. Raw: long 6.17%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | -0.22% | -0.09 | 0.21 |
| mid | 63% | -0.28% | -0.10 | 0.25 |
| high | -15% | 0.07% | 0.02 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.529% | -122.1% | 693 |
| GPRO@2014-06-26 | GPRO | -0.249% | 57.6% | 1243 |
| KOSS@2004-01-02 | KOSS | -0.248% | 57.2% | 169 |
| SAVE@2011-05-26 | SAVE | 0.200% | -46.3% | 2411 |
| NVDA@2004-01-02 | NVDA | -0.196% | 45.2% | 2516 |
| IHP@2004-01-02 | DIN | -0.181% | 41.7% | 2516 |
| MLNX@2007-02-08 |  | -0.178% | 41.0% | 2096 |
| APHA@2018-11-02 |  | -0.166% | 38.3% | 141 |
| IMAX@2004-01-02 | IMAX | 0.164% | -37.9% | 2516 |
| CZR@2012-02-08 |  | -0.157% | 36.2% | 1825 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.10148 | -46.5% | 4.7190% | -109.0% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.04447 | 52.1% | -2.3173% | 53.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.03306 | 68.6% | -2.2686% | 52.4% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.03827 | -35.8% | 1.3709% | -31.7% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.02665 | -44.4% | 1.1842% | -27.4% |  |
| 2021-02-11 | ACB@2018-10-23 | ACB | -0.04798 | -23.5% | 1.1286% | -26.1% |  |
| 2020-05-07 | LYFT@2019-03-29 | LYFT | 0.05175 | 21.7% | 1.1215% | -25.9% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.09334 | 11.9% | -1.1076% | 25.6% |  |
| 2016-12-28 | LIZ@2004-01-02 | KATE | 0.04641 | 23.1% | 1.0716% | -24.8% |  |
| 2020-10-19 | CGC@2018-05-24 | CGC | 0.09233 | 11.5% | 1.0658% | -24.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 111% of the gross P&L (54% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -1.73% against -1.94%).
- Against the market: long side -0.58% a year (Sharpe -0.10), short side -1.28% (Sharpe -0.19; positive = its names lagged the market); long share 31%. Raw: long 6.23%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | -0.90% | -0.23 | 0.22 |
| mid | 41% | -0.80% | -0.17 | 0.24 |
| high | 13% | -0.25% | -0.04 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAS@2004-01-02 | CAS | -0.477% | 24.6% | 744 |
| AA@2016-11-01 | AA | 0.467% | -24.1% | 870 |
| MLNX@2007-02-08 |  | -0.429% | 22.1% | 1923 |
| FL@2004-01-02 | FL | -0.406% | 21.0% | 2266 |
| FCEL@2004-01-02 | FCEL | 0.392% | -20.2% | 229 |
| IHP@2004-01-02 | DIN | -0.370% | 19.1% | 2266 |
| CRON@2018-02-27 | CRON | 0.358% | -18.5% | 569 |
| NVAX@2004-01-02 | NVAX | -0.352% | 18.1% | 892 |
| AMC@2013-12-18 | AMC | -0.345% | 17.8% | 1333 |
| QPSA@2011-01-21 |  | 0.317% | -16.4% | 200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.13149 | -36.0% | -4.7317% | 24.4% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.08449 | 52.1% | -4.4031% | 22.7% |  |
| 2020-01-16 | AA@2016-11-01 | AA | -0.34914 | -11.9% | 4.1523% | -21.4% |  |
| 2017-05-09 | QPSA@2011-01-21 | MEET | -0.17683 | -17.9% | 3.1668% | -16.4% |  |
| 2017-11-17 | FL@2004-01-02 | FL | -0.10966 | 28.2% | -3.0885% | 16.0% |  |
| 2020-11-30 | NVAX@2004-01-02 | NVAX | -0.26527 | 11.0% | -2.9146% | 15.1% |  |
| 2021-04-26 | AMC@2013-12-18 | AMC | -0.21356 | 13.2% | -2.8166% | 14.5% |  |
| 2020-04-27 | WYNN@2004-01-02 | WYNN | -0.34913 | 8.0% | -2.8072% | 14.5% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.07766 | -35.8% | 2.7817% | -14.4% |  |
| 2020-10-09 | NTLA@2016-05-06 | NTLA | -0.18224 | 14.7% | -2.6772% | 13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.05 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **13,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
