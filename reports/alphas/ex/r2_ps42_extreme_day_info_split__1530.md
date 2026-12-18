# r2_ps42_extreme_day_info_split__1530

Main at 15:30 (d = t): day t's close t-1 -> 15:30 move, overnight share and 09:30-15:30 volume, then full days t-1 .. t-4 (09:30-15:30 volume), carried 5 sessions.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.10 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 14% / -6% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | -0.08 |
| residual Sharpe after momentum and reversal | -0.10 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.55 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 1.34 | 1.15 |
| P&L t-stat, gross, unsmoothed | -0.17 | -0.25 |
| Sharpe, gross, best-net half-life | 0.37 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **-0.10** | 0.11 | 0.26 | 0.27 |
| unsmoothed (h0) | -0.05 | -0.32 | 0.15 | 0.48 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.12 | 0.07 | -0.10 | 0.05 | 0.18 | 0.24 | -0.47 | 0.15 | 0.02 | -0.07 | 0.04 | 0.10 | 0.03 | 0.12 | 0.35 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | -0.05 | -10.00% | 9.41% | 74.7% |
| 2 | -1.11 | -0.03 | -4.91% | 4.51% | 35.8% |
| 5 | -0.85 | -0.01 | -2.81% | 2.54% | 20.1% |
| 10 | -0.58 | 0.07 | -1.56% | 1.51% | 12.0% |
| 20 | -0.27 | 0.22 | -0.65% | 0.93% | 7.4% |
| 40 | -0.07 | 0.33 | -0.15% | 0.62% | 4.9% |
| 60 | 0.00 | 0.37 | 0.01% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.06 | 0.09 | 0.06 | 0.10 | 0.07 | 0.10 | 0.13 | 0.02 | 0.03 | 0.05 | 0.01 | 0.06 | 0.05 | 0.02 | -0.05 | -0.05 | -0.05 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.44 | -0.21 | -0.43 | -2.46 | 0.44 | -0.21 |
| 2013 | 0.32 | 0.00 | -0.73 | 3.63 | 1.08 | 0.00 | -0.73 |
| 2014 | 0.08 | -0.97 | -1.52 | 0.40 | -1.66 | -0.97 | -1.52 |
| 2015 | 0.10 | 0.63 | 0.08 | -1.56 | -3.32 | 0.63 | 0.08 |
| 2016 | -0.03 | -0.19 | -0.73 | -0.03 | -1.56 | -0.19 | -0.73 |
| 2017 | 0.11 | 1.39 | 0.88 | -0.03 | -1.52 | 1.39 | 0.88 |
| 2018 | 0.02 | 0.69 | 0.12 | -1.15 | -2.92 | 0.69 | 0.12 |
| 2019 | -0.11 | -0.34 | -0.84 | -1.26 | -2.95 | -0.34 | -0.84 |
| 2020 | 0.19 | 0.58 | 0.41 | 0.80 | -0.05 | 0.58 | 0.41 |
| 2021 | 0.27 | 1.34 | 0.94 | -0.32 | -1.45 | 1.34 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -56% of the gross P&L (14% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.87% against 0.78%).
- Against the market: long side 0.78% a year (Sharpe 0.61), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 8.63%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.33 |
| mid | 48% | 0.37% | 0.35 | 0.34 |
| high | 50% | 0.39% | 0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BNFT@2013-09-18 | BNFT | 0.048% | 6.1% | 1424 |
| HUBS@2014-10-09 | HUBS | 0.044% | 5.6% | 1495 |
| HIBB@2004-01-02 | HIBB | 0.039% | 5.0% | 2517 |
| GME@2004-01-02 | GME | -0.037% | -4.8% | 2236 |
| WFR@2004-01-02 | SUNE | -0.037% | -4.7% | 619 |
| ITMN@2004-01-02 |  | -0.036% | -4.6% | 691 |
| PBYI@2012-10-19 | PBYI | -0.034% | -4.4% | 1886 |
| AVII@2004-01-02 | SRPT | -0.034% | -4.3% | 2250 |
| TDSC@2004-01-02 | DDD | 0.033% | 4.3% | 2434 |
| TROX@2012-06-18 | TROX | -0.032% | -4.1% | 1468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00180 | 170.8% | -0.3076% | -4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00215 | 134.8% | -0.2894% | -3.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00285 | 78.6% | -0.2240% | -2.9% |  |
| 2016-02-24 | BNFT@2013-09-18 | BNFT | 0.00935 | 20.5% | 0.1915% | 2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1879% | -2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00191 | 92.7% | -0.1772% | -2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00124 | 120.1% | -0.1494% | -1.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00196 | 74.6% | -0.1464% | -1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00114 | 124.5% | 0.1414% | 1.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00161 | 87.0% | -0.1400% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 462% of the gross P&L (17% of the absolute contributions); top 10 names: 364%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.14% against -0.35%).
- Against the market: long side -2.92% a year (Sharpe -0.59), short side 2.56% (Sharpe 0.52; positive = its names lagged the market); long share 821%. Raw: long 4.48%, short -4.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -102% | 0.36% | 0.09 | 0.33 |
| mid | 311% | -1.08% | -0.27 | 0.34 |
| high | -109% | 0.38% | 0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.477% | 137.2% | 144 |
| ESPR@2013-06-26 | ESPR | -0.310% | 89.3% | 172 |
| PRVB@2018-07-24 | PRVB | -0.276% | 79.5% | 25 |
| AVII@2004-01-02 | SRPT | 0.213% | -61.3% | 199 |
| SAGE@2014-07-18 | SAGE | -0.210% | 60.3% | 133 |
| PBYI@2012-10-19 | PBYI | -0.205% | 58.9% | 183 |
| HRTX@2014-01-23 | HRTX | -0.196% | 56.5% | 132 |
| GLNG@2004-01-02 | GLNG | 0.191% | -55.0% | 225 |
| NTLA@2016-05-06 | NTLA | 0.188% | -54.0% | 94 |
| THRX@2004-10-05 | INVA | -0.183% | 52.6% | 205 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03521 | 73.9% | 2.6008% | -74.9% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.08417 | -28.7% | -2.4194% | 69.7% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.05908 | -38.4% | -2.2680% | 65.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.02798 | 74.1% | -2.0749% | 59.8% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | -0.08188 | 22.0% | -1.8021% | 51.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01716 | 99.8% | -1.7125% | 49.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01264 | 134.8% | -1.7049% | 49.1% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.04710 | 33.2% | 1.5640% | -45.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01579 | 92.7% | -1.4636% | 42.2% |  |
| 2020-07-23 | AUPH@2014-09-02 | AUPH | 0.08616 | -16.3% | -1.4015% | 40.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.04 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **36,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
