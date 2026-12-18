# r2_fc6_sue_streak__h20

The main score held 20 sessions from the release.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.53 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.61 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 15% / 5% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 4.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0072 / 4.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.43 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.31 | 0.38 |
| residual Sharpe after momentum and reversal | 0.53 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.46 |
| rank IC x 100 | 0.75 | 0.95 |
| IC t-stat | 4.82 | 5.59 |
| P&L t-stat, gross, unsmoothed | 0.98 | 1.21 |
| Sharpe, gross, best-net half-life | 0.24 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.61 | **0.53** | 0.28 | -0.03 | 0.38 |
| unsmoothed (h0) | 0.31 | 0.18 | 0.27 | -0.00 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.01 | 0.04 | -0.01 | -0.03 | 0.55 | -0.03 | 0.31 | 0.16 | -0.25 | -0.28 | 0.04 | -0.18 | 0.34 | 0.47 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.31 | -2.86% | 3.59% | 28.5% |
| 2 | -0.72 | 0.42 | -2.04% | 2.99% | 23.8% |
| 5 | -0.58 | 0.58 | -1.43% | 2.60% | 20.6% |
| 10 | -0.48 | 0.61 | -0.98% | 1.98% | 15.7% |
| 20 | -0.30 | 0.33 | -0.53% | 0.85% | 6.7% |
| 40 | -0.15 | 0.16 | -0.27% | 0.32% | 2.5% |
| 60 | -0.07 | 0.24 | -0.12% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.61 | 0.58 | 0.54 | 0.44 | 0.62 | 0.60 | 0.62 | 0.53 | 0.52 | 0.63 | 0.60 | 0.62 | 0.66 | 0.60 | 0.60 | 0.57 | 0.66 | 0.62 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.04 | 1.05 | -0.38 | 0.77 | -0.77 | 0.28 | -0.11 |
| 2013 | 0.79 | -0.20 | -1.87 | 0.68 | -1.06 | -0.69 | -1.14 |
| 2014 | 0.55 | 1.75 | -0.04 | 0.26 | -1.59 | 0.83 | 0.35 |
| 2015 | 1.95 | 2.05 | 0.86 | 2.39 | 0.98 | 1.63 | 1.31 |
| 2016 | 0.65 | -0.28 | -1.54 | -0.37 | -1.80 | -0.99 | -1.27 |
| 2017 | 1.37 | 1.86 | 0.48 | 1.75 | 0.49 | 0.47 | 0.14 |
| 2018 | 0.26 | 0.30 | -1.09 | -0.83 | -2.23 | 0.12 | -0.23 |
| 2019 | 0.36 | 0.50 | -0.77 | 0.37 | -0.84 | -0.56 | -0.88 |
| 2020 | -0.20 | -0.93 | -1.51 | -1.23 | -1.97 | -0.51 | -0.74 |
| 2021 | 0.72 | 2.11 | 1.19 | 0.77 | -0.28 | 1.97 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.61

- Top 1% of name-days: -43% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.23% against 1.25%).
- Against the market: long side 1.25% a year (Sharpe 0.72), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 9.13%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.63% | 0.61 | 0.31 |
| mid | 2% | 0.02% | 0.02 | 0.33 |
| high | 48% | 0.60% | 0.50 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.109% | 8.7% | 1324 |
| AVAV@2007-01-23 | AVAV | -0.084% | -6.7% | 1497 |
| SIG@2004-11-16 | SIG | 0.069% | 5.5% | 1592 |
| AA@2016-11-01 | AA | 0.058% | 4.6% | 600 |
| VEEV@2013-10-16 | VEEV | 0.057% | 4.6% | 1140 |
| SAFM@2004-01-02 | SAFM | -0.055% | -4.4% | 1566 |
| RHAT@2004-01-02 |  | 0.053% | 4.2% | 1221 |
| ZS@2018-03-16 | ZS | -0.050% | -4.0% | 421 |
| FIZ@2004-01-02 | FIZZ | -0.048% | -3.8% | 654 |
| W@2014-10-02 | W | -0.046% | -3.6% | 999 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00297 | 134.8% | 0.4002% | 3.2% |  |
| 2012-01-11 | URBN@2004-01-02 | URBN | -0.01753 | -18.6% | 0.3267% | 2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00348 | 92.7% | 0.3224% | 2.6% |  |
| 2020-07-08 | XENT@2014-07-24 | XENT | -0.00817 | 29.4% | -0.2403% | -1.9% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.00586 | 40.2% | -0.2352% | -1.9% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.01197 | -19.2% | -0.2304% | -1.8% |  |
| 2021-10-18 | FCEL@2004-01-02 | FCEL | -0.01259 | 18.3% | -0.2300% | -1.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00339 | 66.3% | 0.2250% | 1.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00208 | 108.0% | -0.2249% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00185 | 112.2% | -0.2078% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -62% of the gross P&L (23% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.01% against 0.97%).
- Against the market: long side 0.20% a year (Sharpe 0.07), short side 0.76% (Sharpe 0.27; positive = its names lagged the market); long share 21%. Raw: long 8.09%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 0.85% | 0.43 | 0.30 |
| mid | -2% | -0.02% | -0.01 | 0.33 |
| high | 14% | 0.14% | 0.07 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFIX@2017-11-17 | SFIX | -0.279% | -28.7% | 254 |
| RHAT@2004-01-02 |  | 0.213% | 21.9% | 613 |
| MU@2004-01-02 | MU | -0.168% | -17.3% | 798 |
| URBN@2004-01-02 | URBN | -0.163% | -16.8% | 750 |
| ADXS@2013-10-17 | ADXS | 0.161% | 16.5% | 214 |
| LAKE@2004-01-02 | LAKE | 0.144% | 14.8% | 147 |
| MDB@2017-10-19 | MDB | -0.139% | -14.3% | 257 |
| PI@2016-07-21 | PI | 0.112% | 11.6% | 360 |
| TPNL@2018-08-10 | PAYS | 0.110% | 11.4% | 100 |
| ADTN@2004-01-02 | ADTN | -0.098% | -10.1% | 800 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.06609 | -19.2% | -1.2722% | -13.1% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.05261 | 20.1% | 1.0550% | 10.9% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.02902 | 31.5% | 0.9127% | 9.4% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.03903 | -22.8% | 0.8903% | 9.2% |  |
| 2017-06-26 | FRED@2004-01-02 | FRED | -0.03467 | 23.0% | -0.7983% | -8.2% |  |
| 2018-10-10 | PI@2016-07-21 | PI | -0.08009 | -8.8% | 0.7023% | 7.2% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | -0.02276 | 28.1% | -0.6405% | -6.6% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.02064 | 27.1% | 0.5602% | 5.8% |  |
| 2018-10-11 | PI@2016-07-21 | PI | -0.08017 | -6.9% | 0.5525% | 5.7% |  |
| 2020-07-08 | NNVC@2013-09-25 | NNVC | -0.02060 | 25.9% | -0.5328% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.54 | 1.11 |

## Trials

Trials in this window, every evaluation counted: **30,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
