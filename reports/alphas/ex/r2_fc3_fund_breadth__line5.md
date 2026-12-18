# r2_fc3_fund_breadth__line5

Diagnostic: signal 5 alone as a magnitude (CFO change / assets[4]), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -73% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 3.27 |
| IC t-stat (Newey-West, 10 lags) | 9.38 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 9.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.75 |
| residual Sharpe after momentum and reversal | 0.84 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.86 |
| rank IC x 100 | 0.74 | 0.77 |
| IC t-stat | 9.38 | 8.84 |
| P&L t-stat, gross, unsmoothed | 2.93 | 2.25 |
| Sharpe, gross, best-net half-life | 0.85 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.33 |
| best-net half-life | 40 | 40 |
| style R² | 0.40 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.84** | 0.19 | 0.01 | 0.27 |
| unsmoothed (h0) | 0.93 | 0.84 | 0.19 | 0.01 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | -0.07 | 0.04 | 0.00 | -0.16 | 0.48 | -0.01 | 0.15 | 0.19 | -0.22 | -0.20 | 0.06 | -0.06 | 0.29 | 0.40 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 0.93 | 0.69% | 0.59% | 4.7% |
| 2 | 0.24 | 0.69 | 0.41% | 0.51% | 4.1% |
| 5 | 0.22 | 0.64 | 0.37% | 0.48% | 3.8% |
| 10 | 0.28 | 0.68 | 0.48% | 0.46% | 3.6% |
| 20 | 0.41 | 0.79 | 0.73% | 0.43% | 3.4% |
| 40 | 0.52 | 0.85 | 0.97% | 0.38% | 3.1% |
| 60 | 0.50 | 0.82 | 0.97% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.66 | 0.63 | 0.63 | 0.62 | 0.60 | 0.58 | 0.58 | 0.58 | 0.57 | 0.57 | 0.57 | 0.60 | 0.59 | 0.59 | 0.59 | 0.58 | 0.58 | 0.56 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 1.58 | 0.85 | 1.58 | 0.85 | 1.78 | 1.32 |
| 2013 | 0.46 | 0.79 | 0.02 | 0.79 | 0.02 | -0.16 | -0.65 |
| 2014 | 0.69 | 0.72 | -0.01 | 0.72 | -0.01 | 0.28 | -0.18 |
| 2015 | 0.97 | 1.92 | 1.32 | 1.92 | 1.32 | 1.43 | 1.04 |
| 2016 | 0.60 | -0.16 | -0.76 | -0.16 | -0.76 | -0.28 | -0.67 |
| 2017 | 1.35 | 2.67 | 2.12 | 2.67 | 2.12 | 2.55 | 2.22 |
| 2018 | 1.10 | 3.11 | 2.51 | 3.11 | 2.51 | 2.28 | 1.92 |
| 2019 | 0.05 | -0.12 | -0.76 | -0.12 | -0.76 | -0.34 | -0.72 |
| 2020 | 0.19 | -1.03 | -1.33 | -1.03 | -1.33 | -0.75 | -0.99 |
| 2021 | 1.17 | 2.46 | 2.01 | 2.46 | 2.01 | 2.44 | 2.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: -73% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.66% against 1.53%).
- Against the market: long side 1.03% a year (Sharpe 0.72), short side 0.49% (Sharpe 0.39; positive = its names lagged the market); long share 68%. Raw: long 8.90%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.53% | 0.61 | 0.34 |
| mid | 33% | 0.50% | 0.58 | 0.34 |
| high | 33% | 0.50% | 0.55 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.070% | -4.5% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.061% | 4.0% | 985 |
| STRP@2013-08-01 |  | -0.041% | -2.7% | 565 |
| IMGN@2004-01-02 | IMGN | 0.041% | 2.7% | 1340 |
| ITCI@2014-01-31 | ITCI | -0.041% | -2.6% | 1348 |
| PRTA@2012-12-21 | PRTA | -0.038% | -2.5% | 1911 |
| MGNX@2013-10-10 | MGNX | -0.036% | -2.4% | 1742 |
| ENPH@2012-03-30 | ENPH | 0.036% | 2.3% | 989 |
| IMMU@2004-01-02 |  | -0.036% | -2.3% | 926 |
| AAOI@2013-09-26 | AAOI | 0.034% | 2.2% | 1553 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00124 | 171.6% | -0.2135% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00129 | 151.2% | -0.1947% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00111 | 170.8% | -0.1901% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00141 | 134.8% | -0.1897% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00075 | 230.9% | -0.1733% | -1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00162 | 103.9% | -0.1684% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00083 | 168.1% | 0.1391% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00140 | 92.7% | -0.1295% | -0.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00133 | 92.5% | 0.1233% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00101 | 120.1% | 0.1214% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.61 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **21,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
