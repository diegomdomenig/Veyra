# r2_ps18_lowvol_move_rev__top_k2

PS18 main with k = 2 within the more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.81 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.07 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 14% / -0% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 28.4% |
| cost-model cost a year | 5.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 1.75% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.78 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.65 | 0.41 |
| residual Sharpe after momentum and reversal | 0.81 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.80 |
| rank IC x 100 | 0.13 | 0.20 |
| IC t-stat | 1.21 | 1.42 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.30 |
| Sharpe, gross, best-net half-life | 0.86 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.11 |
| best-net half-life | 10 | 20 |
| style R² | 0.58 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **0.81** | -0.05 | 0.85 | 0.77 |
| unsmoothed (h0) | 0.65 | 0.18 | -0.03 | 0.61 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | 0.06 | -0.09 | 0.08 | 0.24 | -0.28 | -0.64 | -0.10 | -0.24 | 0.15 | 0.25 | 0.17 | 0.16 | -0.05 | 0.58 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.06 | 0.65 | -10.14% | 12.05% | 95.6% |
| 2 | -1.01 | 1.05 | -3.67% | 7.21% | 57.2% |
| 5 | -0.36 | 1.02 | -1.36% | 4.94% | 39.2% |
| 10 | -0.15 | 0.86 | -0.55% | 3.58% | 28.4% |
| 20 | -0.16 | 0.55 | -0.64% | 2.53% | 20.1% |
| 40 | -0.27 | 0.22 | -1.10% | 1.78% | 14.1% |
| 60 | -0.34 | 0.06 | -1.45% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.09 | -0.01 | 0.09 | 0.02 | 0.02 | -0.05 | -0.11 | 0.03 | 0.09 | 0.02 | -0.07 | -0.18 | -0.07 | -0.00 | 0.04 | -0.03 | -0.09 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 1.98 | -1.86 | 1.90 | -5.14 | 1.76 | 0.18 |
| 2013 | 0.27 | 2.73 | -1.73 | 1.42 | -6.56 | 1.87 | 0.00 |
| 2014 | 0.00 | -0.49 | -3.53 | -1.18 | -6.71 | -0.88 | -2.14 |
| 2015 | 0.23 | 0.67 | -2.06 | 0.44 | -4.56 | -0.50 | -1.62 |
| 2016 | -0.00 | 0.52 | -2.35 | 0.60 | -4.26 | 1.39 | -0.03 |
| 2017 | 0.19 | 2.24 | -1.46 | 1.52 | -5.18 | 1.76 | -0.06 |
| 2018 | 0.01 | 0.47 | -2.60 | 0.52 | -5.04 | 0.34 | -1.08 |
| 2019 | -0.33 | 0.36 | -2.39 | -0.91 | -5.75 | 2.34 | 0.90 |
| 2020 | 0.89 | 2.40 | 1.44 | 2.52 | 0.77 | 1.21 | 0.73 |
| 2021 | -0.48 | 0.39 | -1.10 | -0.71 | -3.37 | 0.93 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 68% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 3.82% against 3.79%).
- Against the market: long side 1.95% a year (Sharpe 0.75), short side 1.86% (Sharpe 0.78; positive = its names lagged the market); long share 51%. Raw: long 9.81%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.34 | 0.00 |
| mid | 36% | 1.38% | 0.94 | 0.34 |
| high | 64% | 2.41% | 0.92 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.062% | -1.6% | 2327 |
| NBL@2004-01-02 |  | 0.048% | 1.3% | 2224 |
| SLCA@2012-02-01 | SLCA | 0.048% | 1.3% | 1663 |
| CAKE@2004-01-02 | CAKE | 0.047% | 1.2% | 2517 |
| PTEN@2004-01-02 | PTEN | 0.046% | 1.2% | 2075 |
| SCTY@2012-12-13 |  | -0.046% | -1.2% | 755 |
| RH@2012-11-02 | RH | -0.045% | -1.2% | 2054 |
| CLF@2004-01-02 | CLF | -0.044% | -1.1% | 2219 |
| WLL@2004-01-02 | WLL | 0.044% | 1.1% | 1968 |
| MPCw@2011-06-23 | MPC | -0.043% | -1.1% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00172 | 295.4% | 0.5077% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00174 | 199.7% | -0.3476% | -0.9% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00366 | 65.5% | -0.2400% | -0.6% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00277 | 73.1% | 0.2022% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00182 | 108.0% | -0.1970% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00192 | 95.2% | -0.1832% | -0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00205 | -84.5% | 0.1733% | 0.5% | yes |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00266 | -64.9% | -0.1729% | -0.5% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00355 | -48.7% | -0.1728% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1701% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.28% against 2.16%).
- Against the market: long side 0.85% a year (Sharpe 0.35), short side 1.32% (Sharpe 0.57; positive = its names lagged the market); long share 39%. Raw: long 8.73%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 28% | 0.60% | 0.43 | 0.34 |
| high | 72% | 1.56% | 0.66 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.088% | -4.1% | 2249 |
| AVII@2004-01-02 | SRPT | -0.050% | -2.3% | 2224 |
| CAKE@2004-01-02 | CAKE | 0.049% | 2.2% | 2445 |
| AEOS@2004-01-02 | AEO | 0.046% | 2.1% | 2517 |
| HP@2004-01-02 | HP | 0.043% | 2.0% | 2216 |
| IMMU@2004-01-02 |  | -0.042% | -2.0% | 732 |
| FB@2012-05-18 | FB | 0.041% | 1.9% | 2161 |
| IRTC@2016-10-20 | IRTC | 0.041% | 1.9% | 400 |
| CAVM@2007-05-02 |  | 0.041% | 1.9% | 1564 |
| MUR@2004-01-02 | MUR | 0.040% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00166 | 295.4% | 0.4919% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00147 | 199.7% | -0.2927% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00249 | 103.9% | -0.2585% | -1.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00298 | 74.6% | -0.2221% | -1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00194 | 112.2% | -0.2172% | -1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00221 | 98.0% | -0.2162% | -1.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00317 | 67.6% | -0.2142% | -1.0% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00279 | 65.5% | -0.1827% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00191 | 95.2% | -0.1818% | -0.8% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00228 | 73.1% | 0.1668% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.08 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **18,944**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
