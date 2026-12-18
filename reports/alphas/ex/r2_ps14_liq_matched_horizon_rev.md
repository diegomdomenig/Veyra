# r2_ps14_liq_matched_horizon_rev

Minus the blend (1 - slow) * Z_2 + slow * Z_10 to t-1, slow = U(R(-turnover) - R(sigma)): short lookback for volatile, high-turnover names, long for quiet, low-turnover ones.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.49 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.87 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.05 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 15.6% |
| cost-model cost a year | 4.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.15% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.59 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.66 | 0.48 |
| residual Sharpe after momentum and reversal | 0.49 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.62 |
| rank IC x 100 | 0.01 | 0.07 |
| IC t-stat | 0.05 | 0.39 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.35 |
| Sharpe, gross, best-net half-life | 0.78 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.08 |
| best-net half-life | 10 | 20 |
| style R² | 0.58 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.49** | -0.15 | 0.71 | 0.66 |
| unsmoothed (h0) | 0.66 | 0.01 | -0.04 | 0.81 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.03 | -0.12 | 0.07 | 0.26 | -0.31 | -0.59 | -0.07 | -0.30 | 0.17 | 0.28 | 0.20 | 0.20 | -0.04 | 0.58 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | 0.66 | -6.40% | 8.46% | 67.1% |
| 2 | -0.43 | 0.81 | -1.49% | 4.03% | 32.0% |
| 5 | -0.04 | 0.82 | -0.12% | 2.67% | 21.2% |
| 10 | 0.14 | 0.78 | 0.48% | 1.97% | 15.6% |
| 20 | 0.11 | 0.58 | 0.40% | 1.46% | 11.6% |
| 40 | -0.04 | 0.30 | -0.16% | 1.11% | 8.8% |
| 60 | -0.14 | 0.15 | -0.59% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.09 | 0.04 | -0.10 | -0.01 | 0.02 | 0.03 | -0.02 | -0.07 | 0.07 | 0.18 | 0.13 | -0.05 | -0.14 | -0.04 | 0.01 | 0.00 | 0.01 | 0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.49 | -0.07 | 2.08 | -3.37 | 1.78 | 0.75 |
| 2013 | -0.04 | 0.68 | -1.21 | 1.03 | -5.03 | 0.39 | -0.91 |
| 2014 | -0.24 | -0.09 | -1.28 | -1.06 | -4.98 | -0.35 | -1.19 |
| 2015 | -0.11 | -0.60 | -1.71 | -0.27 | -3.96 | -0.88 | -1.63 |
| 2016 | -0.23 | 1.08 | -0.18 | 0.05 | -3.79 | 1.45 | 0.53 |
| 2017 | 0.25 | 1.12 | -0.37 | 0.98 | -3.80 | 0.95 | -0.11 |
| 2018 | 0.22 | 0.58 | -0.84 | 1.63 | -2.78 | 0.23 | -0.73 |
| 2019 | -0.41 | 1.76 | 0.49 | -0.45 | -4.36 | 2.25 | 1.32 |
| 2020 | 0.89 | 1.46 | 1.08 | 2.24 | 1.16 | 1.21 | 0.92 |
| 2021 | -0.46 | 1.13 | 0.37 | -0.38 | -2.49 | 1.32 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.91% against 2.80%).
- Against the market: long side 1.59% a year (Sharpe 0.93), short side 1.22% (Sharpe 0.65; positive = its names lagged the market); long share 57%. Raw: long 9.46%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.51% | 0.42 | 0.35 |
| mid | 39% | 1.09% | 0.86 | 0.33 |
| high | 43% | 1.20% | 0.78 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.035% | -1.2% | 2014 |
| AMC@2013-12-18 | AMC | -0.031% | -1.1% | 1491 |
| INSM@2004-01-02 | INSM | 0.031% | 1.1% | 2055 |
| PPC@2009-12-29 | PPC | -0.025% | -0.9% | 2493 |
| PCG@2004-01-02 | PCG | 0.023% | 0.8% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.023% | -0.8% | 2181 |
| SDRL@2010-04-15 | SDRL | -0.022% | -0.8% | 1151 |
| WOR@2004-01-02 | WOR | -0.022% | -0.8% | 2517 |
| INCR@2014-11-07 | SYNH | 0.022% | 0.8% | 1552 |
| AVII@2004-01-02 | SRPT | -0.022% | -0.8% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00112 | 281.1% | -0.3151% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00104 | 199.7% | -0.2070% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1663% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00116 | 140.1% | 0.1619% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1561% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1507% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00097 | 134.8% | -0.1314% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00073 | 168.1% | -0.1222% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00124 | 95.2% | -0.1177% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00104 | 112.4% | -0.1164% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.38% against 2.31%).
- Against the market: long side 1.10% a year (Sharpe 0.59), short side 1.22% (Sharpe 0.71; positive = its names lagged the market); long share 47%. Raw: long 8.98%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.53% | 0.45 | 0.34 |
| mid | 41% | 0.94% | 0.66 | 0.34 |
| high | 37% | 0.85% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | -3.3% | 2285 |
| AVII@2004-01-02 | SRPT | -0.038% | -1.6% | 2327 |
| OSTK@2004-01-02 | OSTK | -0.031% | -1.3% | 2180 |
| SLCA@2012-02-01 | SLCA | 0.029% | 1.2% | 1740 |
| CSTM@2013-05-23 | CSTM | 0.028% | 1.2% | 1702 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.2% | 1491 |
| PBYI@2012-10-19 | PBYI | 0.028% | 1.2% | 1951 |
| AMC@2013-12-18 | AMC | -0.027% | -1.2% | 1491 |
| ICPT@2012-10-11 | ICPT | -0.027% | -1.2% | 2013 |
| CAKE@2004-01-02 | CAKE | 0.027% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2098% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1778% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1599% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00116 | 134.8% | -0.1564% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1561% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00067 | 199.7% | -0.1342% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1229% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1178% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00111 | 103.9% | -0.1152% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00112 | 95.2% | -0.1071% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.00 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **4,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
