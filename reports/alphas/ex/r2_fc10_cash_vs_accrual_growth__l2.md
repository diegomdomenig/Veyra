# r2_fc10_cash_vs_accrual_growth__l2

SUR of y = cfo_q + 2 x (cfo_q - net_income_q), over assets[1]: more weight on the accrual part (plateau check); held 60 sessions.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 12% / -23% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 5.48 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 5.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.65 |
| residual Sharpe after momentum and reversal | 0.73 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.77 |
| rank IC x 100 | 0.32 | 0.31 |
| IC t-stat | 5.48 | 5.02 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.12 |
| Sharpe, gross, best-net half-life | 0.58 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.15 |
| best-net half-life | 40 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.73** | 0.03 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.76 | 0.73 | 0.03 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.02 | -0.02 | 0.00 | -0.12 | 0.12 | -0.01 | -0.02 | 0.02 | 0.02 | 0.00 | -0.01 | -0.02 | 0.05 | 0.04 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.76 | -0.41% | 1.03% | 8.1% |
| 2 | -0.41 | 0.49 | -0.46% | 0.76% | 6.0% |
| 5 | -0.31 | 0.49 | -0.34% | 0.64% | 5.1% |
| 10 | -0.25 | 0.40 | -0.29% | 0.49% | 3.9% |
| 20 | -0.09 | 0.51 | -0.10% | 0.43% | 3.4% |
| 40 | 0.03 | 0.58 | 0.04% | 0.39% | 3.1% |
| 60 | 0.03 | 0.54 | 0.04% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.22 | 0.18 | 0.17 | 0.17 | 0.17 | 0.16 | 0.16 | 0.18 | 0.19 | 0.18 | 0.16 | 0.18 | 0.18 | 0.18 | 0.20 | 0.19 | 0.17 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.90 | -0.04 | 0.90 | -0.04 | 2.10 | 1.55 |
| 2013 | 0.22 | 0.65 | -0.79 | 0.65 | -0.79 | 0.87 | 0.17 |
| 2014 | 0.32 | 1.17 | -0.11 | 1.17 | -0.11 | -0.13 | -0.79 |
| 2015 | 0.30 | 1.03 | -0.30 | 1.03 | -0.30 | 0.22 | -0.41 |
| 2016 | 0.61 | 2.47 | 1.30 | 2.47 | 1.30 | 1.48 | 0.84 |
| 2017 | 0.37 | 1.12 | -0.15 | 1.12 | -0.15 | 1.45 | 0.92 |
| 2018 | 0.53 | 2.24 | 0.99 | 2.24 | 0.99 | 2.06 | 1.45 |
| 2019 | 0.12 | 0.42 | -0.95 | 0.42 | -0.95 | 0.10 | -0.49 |
| 2020 | -0.17 | -2.18 | -2.99 | -2.18 | -2.99 | -2.98 | -3.38 |
| 2021 | 0.54 | 1.65 | 0.62 | 1.65 | 0.62 | 2.60 | 2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -13% of the gross P&L (12% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 0.97% against 0.87%).
- Against the market: long side 0.67% a year (Sharpe 0.66), short side 0.20% (Sharpe 0.21; positive = its names lagged the market); long share 77%. Raw: long 8.54%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.39% | 0.60 | 0.29 |
| mid | 25% | 0.21% | 0.31 | 0.32 |
| high | 31% | 0.27% | 0.36 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -6.9% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.060% | 6.8% | 878 |
| EDMC@2009-10-02 | EDMC | -0.043% | -4.9% | 106 |
| EBAY@2004-01-02 | EBAY | -0.036% | -4.2% | 2344 |
| FLGT@2016-09-29 | FLGT | -0.035% | -4.1% | 403 |
| CD@2004-01-02 | CAR | -0.031% | -3.6% | 2172 |
| CONN@2004-01-02 | CONN | 0.030% | 3.4% | 1466 |
| MGNX@2013-10-10 | MGNX | -0.029% | -3.3% | 1397 |
| CLF@2004-01-02 | CLF | -0.029% | -3.3% | 1978 |
| ITCI@2014-01-31 | ITCI | -0.028% | -3.3% | 1441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01415 | 18.5% | 0.2623% | 3.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00247 | 103.9% | -0.2570% | -3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1870% | -2.2% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00352 | -49.1% | -0.1730% | -2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00096 | 168.1% | 0.1613% | 1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00104 | 151.2% | 0.1571% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1556% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1534% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1512% | -1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00132 | 114.4% | 0.1509% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.33 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **48,736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
