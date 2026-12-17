# r2_pr2_lowrisk_short_leg_kink__xsty_k90

As __xsty with the kink at 0.9 (plateau check).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.47 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.78 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -119% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.49.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.08 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.08 |
| residual Sharpe after momentum and reversal | 0.47 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.20 |
| rank IC x 100 | 0.31 | 0.56 |
| IC t-stat | 3.74 | 5.51 |
| P&L t-stat, gross, unsmoothed | 2.12 | 0.25 |
| Sharpe, gross, best-net half-life | 0.37 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.71 | **0.47** | -0.00 | 0.17 | 0.14 |
| unsmoothed (h0) | 0.69 | 0.37 | 0.01 | 0.22 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.02 | -0.29 | 0.11 | -0.04 | -0.21 | -0.21 | -0.11 | 0.10 | -0.02 | 0.01 | 0.07 | 0.24 | 0.07 | -0.03 | 0.25 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.69 | -1.32% | 2.20% | 17.5% |
| 2 | -0.23 | 0.71 | -0.37% | 1.25% | 10.0% |
| 5 | -0.10 | 0.64 | -0.16% | 0.93% | 7.4% |
| 10 | -0.06 | 0.55 | -0.10% | 0.73% | 5.8% |
| 20 | -0.05 | 0.45 | -0.09% | 0.57% | 4.5% |
| 40 | -0.05 | 0.37 | -0.08% | 0.46% | 3.6% |
| 60 | -0.02 | 0.37 | -0.03% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.28 | 0.30 | 0.29 | 0.30 | 0.27 | 0.28 | 0.26 | 0.24 | 0.23 | 0.24 | 0.21 | 0.21 | 0.18 | 0.20 | 0.21 | 0.18 | 0.19 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.00 | 0.72 | 2.01 | -0.15 | 2.22 | 1.72 |
| 2013 | 0.05 | -0.18 | -1.50 | -0.42 | -2.68 | 1.19 | 0.72 |
| 2014 | 0.15 | 0.56 | -0.70 | 0.72 | -1.34 | 0.36 | -0.08 |
| 2015 | 0.10 | 0.50 | -0.68 | 0.48 | -1.40 | 1.02 | 0.56 |
| 2016 | 0.10 | 0.21 | -0.76 | -0.18 | -1.76 | -0.18 | -0.60 |
| 2017 | 0.81 | 1.13 | 0.04 | 1.23 | -0.59 | 0.82 | 0.41 |
| 2018 | 0.12 | -0.20 | -1.31 | 0.03 | -1.78 | -0.77 | -1.18 |
| 2019 | 0.41 | 0.71 | -0.37 | 0.67 | -1.15 | 0.07 | -0.36 |
| 2020 | 0.55 | 1.20 | 0.61 | 1.35 | 0.46 | -0.22 | -0.53 |
| 2021 | 0.43 | 0.94 | 0.23 | 0.76 | -0.38 | 0.32 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.71

- Top 1% of name-days: -119% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.24% against 1.14%).
- Against the market: long side 0.53% a year (Sharpe 0.46), short side 0.59% (Sharpe 0.42; positive = its names lagged the market); long share 48%. Raw: long 8.37%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.07% | 0.08 | 0.32 |
| mid | 94% | 1.07% | 1.04 | 0.34 |
| high | -0% | -0.00% | -0.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | -0.049% | -4.4% | 1024 |
| TSLA@2010-06-29 | TSLA | -0.049% | -4.3% | 2517 |
| NBIX@2004-01-02 | NBIX | 0.045% | 3.9% | 2454 |
| WLL@2004-01-02 | WLL | 0.041% | 3.6% | 2098 |
| AMD@2004-01-02 | AMD | -0.041% | -3.6% | 1532 |
| TTD@2016-09-21 | TTD | -0.037% | -3.3% | 1024 |
| TGI@2004-01-02 | TGI | -0.034% | -3.0% | 2517 |
| STRP@2013-08-01 |  | -0.034% | -2.9% | 519 |
| PI@2016-07-21 | PI | 0.032% | 2.9% | 1067 |
| HUBS@2014-10-09 | HUBS | 0.032% | 2.8% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00119 | 188.8% | 0.2241% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2040% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1954% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1930% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00148 | 130.0% | 0.1930% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00123 | 151.2% | -0.1864% | -1.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00081 | 229.0% | -0.1846% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00102 | 168.1% | -0.1722% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00100 | 146.0% | -0.1466% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00122 | 112.2% | 0.1373% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: -115% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.25% against 1.13%).
- Against the market: long side 0.42% a year (Sharpe 0.37), short side 0.69% (Sharpe 0.47; positive = its names lagged the market); long share 38%. Raw: long 8.26%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.07% | 0.08 | 0.32 |
| mid | 95% | 1.07% | 1.03 | 0.34 |
| high | -1% | -0.01% | -0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | -0.048% | -4.2% | 1024 |
| TSLA@2010-06-29 | TSLA | -0.043% | -3.8% | 2517 |
| TGI@2004-01-02 | TGI | -0.041% | -3.6% | 2517 |
| WLL@2004-01-02 | WLL | 0.039% | 3.4% | 2098 |
| AMD@2004-01-02 | AMD | -0.039% | -3.4% | 1532 |
| NBIX@2004-01-02 | NBIX | 0.036% | 3.2% | 2454 |
| TTD@2016-09-21 | TTD | -0.034% | -3.0% | 1024 |
| STRP@2013-08-01 |  | -0.032% | -2.8% | 519 |
| PI@2016-07-21 | PI | 0.031% | 2.7% | 1067 |
| RNG@2013-09-27 | RNG | 0.031% | 2.7% | 1570 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00118 | 188.8% | 0.2227% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2057% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1800% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1793% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00137 | 130.0% | 0.1779% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00103 | 168.1% | -0.1738% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00057 | 295.4% | -0.1674% | -1.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00073 | 229.0% | -0.1673% | -1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00111 | 119.6% | 0.1327% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1299% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.42 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **2,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
