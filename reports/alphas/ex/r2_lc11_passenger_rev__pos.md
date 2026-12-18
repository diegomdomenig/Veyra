# r2_lc11_passenger_rev__pos

[D], positive sympathy only (mover and passenger both up).

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.02 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.17 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -546% / 43% / -96% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0073 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.97 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / -0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.12 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.12 |
| residual Sharpe after momentum and reversal | 0.02 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.12 |
| rank IC x 100 | 0.14 | 0.13 |
| IC t-stat | 0.54 | 0.77 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.36 |
| Sharpe, gross, best-net half-life | -0.04 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.13 | **0.02** | 0.06 | 0.15 | 0.02 |
| unsmoothed (h0) | 0.03 | -0.04 | 0.01 | 0.18 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.04 | -0.10 | 0.13 | -0.13 | -0.08 | 0.01 | -0.11 | 0.14 | 0.02 | -0.05 | -0.01 | 0.06 | 0.06 | 0.06 | 0.09 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | 0.03 | -16.61% | 16.64% | 132.1% |
| 2 | -0.97 | 0.13 | -4.60% | 4.99% | 39.6% |
| 5 | -0.74 | 0.03 | -2.55% | 2.41% | 19.2% |
| 10 | -0.58 | -0.00 | -1.67% | 1.40% | 11.1% |
| 20 | -0.44 | -0.01 | -1.15% | 0.87% | 6.9% |
| 40 | -0.38 | -0.05 | -0.96% | 0.60% | 4.7% |
| 60 | -0.35 | -0.04 | -0.88% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | -0.00 | 0.19 | 0.03 | 0.05 | -0.18 | 0.35 | -0.03 | 0.48 | 0.56 | 0.10 | 0.29 | 0.24 | 0.71 | 0.19 | 0.38 | 0.19 | 0.44 | 0.11 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | 0.09 | -1.12 | -1.23 | -3.37 | 0.70 | 0.22 |
| 2013 | -1.22 | 0.70 | -0.94 | -0.56 | -3.50 | -0.04 | -0.56 |
| 2014 | 0.32 | -1.29 | -3.28 | -0.85 | -3.68 | -0.12 | -0.71 |
| 2015 | 0.83 | 0.00 | -1.47 | -0.86 | -3.71 | 1.25 | 0.79 |
| 2016 | 0.00 | -0.28 | -2.05 | 0.27 | -2.64 | 1.15 | 0.66 |
| 2017 | 2.26 | 2.40 | 1.05 | 2.03 | -0.08 | 0.85 | 0.37 |
| 2018 | 0.57 | 0.52 | -0.76 | 1.15 | -1.60 | 1.68 | 1.21 |
| 2019 | 0.28 | 0.23 | -0.88 | -0.78 | -2.80 | 0.93 | 0.53 |
| 2020 | -2.13 | -1.53 | -2.35 | -0.39 | -1.87 | -0.94 | -1.23 |
| 2021 | 0.64 | 0.58 | 0.05 | 1.04 | -0.39 | -1.39 | -1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.13

- Top 1% of name-days: -546% of the gross P&L (43% of the absolute contributions); top 10 names: -96%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.75% against 0.64%).
- Against the market: long side -0.79% a year (Sharpe -0.37), short side 1.33% (Sharpe 0.26; positive = its names lagged the market); long share -146%. Raw: long 7.01%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.03% | 0.01 | 0.21 |
| mid | -4% | -0.03% | -0.01 | 0.25 |
| high | 100% | 0.64% | 0.19 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.530% | 82.7% | 686 |
| KOSS@2004-01-02 | KOSS | -0.340% | -53.1% | 167 |
| MLNX@2007-02-08 |  | -0.251% | -39.1% | 2091 |
| TERP@2014-07-18 |  | -0.243% | -37.9% | 1275 |
| CRON@2018-02-27 | CRON | 0.233% | 36.3% | 689 |
| NVDA@2004-01-02 | NVDA | -0.211% | -32.9% | 2510 |
| PLT@2004-01-02 | POLY | -0.188% | -29.3% | 2510 |
| CRSP@2016-10-19 | CRSP | 0.182% | 28.4% | 959 |
| MRNA@2018-12-07 | MRNA | -0.166% | -25.9% | 518 |
| ISIS@2004-01-02 | IONS | -0.162% | -25.3% | 2510 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.10056 | -46.5% | 4.6763% | 73.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.06311 | 68.6% | -4.3304% | -67.6% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.05528 | 52.1% | -2.8809% | -45.0% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | -0.06069 | 32.6% | -1.9791% | -30.9% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.04116 | -35.8% | 1.4744% | 23.0% |  |
| 2019-12-16 | PLT@2004-01-02 | PLT | -0.17805 | 8.2% | -1.4541% | -22.7% |  |
| 2017-05-09 | QPSA@2011-01-21 | MEET | -0.07786 | -17.9% | 1.3944% | 21.8% |  |
| 2020-10-09 | NTLA@2016-05-06 | NTLA | -0.08957 | 14.7% | -1.3158% | -20.5% |  |
| 2014-11-18 | WFR@2004-01-02 | SUNE | -0.04340 | 29.3% | -1.2725% | -19.9% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.02755 | -44.4% | 1.2244% | 19.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -810% of the gross P&L (52% of the absolute contributions); top 10 names: -795%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.25% against 0.22%).
- Against the market: long side 0.58% a year (Sharpe 0.18), short side -0.32% (Sharpe -0.04; positive = its names lagged the market); long share 226%. Raw: long 5.84%, short -5.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -500% | -1.11% | -0.32 | 0.20 |
| mid | 46% | 0.10% | 0.02 | 0.21 |
| high | 555% | 1.24% | 0.22 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MLNX@2007-02-08 |  | -0.766% | -344.1% | 1658 |
| AA@2016-11-01 | AA | 0.499% | 223.9% | 705 |
| R@2004-01-02 | R | 0.476% | 213.9% | 1952 |
| FL@2004-01-02 | FL | -0.461% | -206.9% | 1952 |
| HTZ@2006-11-16 | HTZ | -0.446% | -200.2% | 1658 |
| GMHI@2019-03-25 | LAZR | -0.383% | -172.0% | 137 |
| CRON@2018-02-27 | CRON | 0.355% | 159.5% | 469 |
| AMC@2013-12-18 | AMC | -0.353% | -158.3% | 1128 |
| KBH@2004-01-02 | KBH | -0.352% | -158.2% | 1952 |
| ISIS@2004-01-02 | IONS | -0.340% | -152.8% | 1952 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.10100 | 52.1% | -5.2632% | -236.6% |  |
| 2020-03-16 | R@2004-01-02 | R | -0.43135 | -12.0% | 5.1807% | 232.9% |  |
| 2020-01-16 | AA@2016-11-01 | AA | -0.34914 | -11.9% | 4.1523% | 186.7% |  |
| 2021-11-15 | GMHI@2019-03-25 | LAZR | -0.31965 | 12.0% | -3.8429% | -172.8% |  |
| 2017-11-17 | FL@2004-01-02 | FL | -0.12767 | 28.2% | -3.5955% | -161.6% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.09310 | -35.8% | 3.3347% | 149.9% |  |
| 2013-06-06 | MKTG@2011-04-21 | MKTG | -0.25686 | 12.3% | -3.1684% | -142.4% |  |
| 2017-05-09 | QPSA@2011-01-21 | MEET | -0.17683 | -17.9% | 3.1668% | 142.4% |  |
| 2018-10-25 | KBH@2004-01-02 | KBH | -0.47028 | 6.6% | -3.1166% | -140.1% |  |
| 2014-11-18 | WFR@2004-01-02 | SUNE | -0.10582 | 29.3% | -3.1025% | -139.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.02 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **14,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
