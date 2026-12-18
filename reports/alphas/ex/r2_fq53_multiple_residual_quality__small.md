# r2_fq53_multiple_residual_quality__small

The main score outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.58 |
| residual Sharpe after momentum and reversal | 0.84 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.54 |
| rank IC x 100 | 0.05 | -0.00 |
| IC t-stat | 0.54 | -0.02 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.66 |
| Sharpe, gross, best-net half-life | 0.50 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.32 |
| best-net half-life | 2 | 0 |
| style R² | 0.48 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.84** | -0.39 | 0.05 | 0.27 |
| unsmoothed (h0) | 0.56 | 0.84 | -0.39 | 0.05 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.05 | -0.33 | -0.01 | 0.03 | -0.07 | -0.52 | -0.03 | -0.38 | 0.01 | 0.26 | 0.37 | 0.44 | 0.41 | -0.21 | 0.48 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.56 | 0.91% | 0.76% | 6.0% |
| 2 | 0.29 | 0.50 | 0.97% | 0.48% | 3.8% |
| 5 | 0.24 | 0.43 | 0.81% | 0.41% | 3.2% |
| 10 | 0.20 | 0.38 | 0.68% | 0.37% | 3.0% |
| 20 | 0.17 | 0.34 | 0.57% | 0.35% | 2.8% |
| 40 | 0.15 | 0.32 | 0.50% | 0.33% | 2.6% |
| 60 | 0.13 | 0.30 | 0.43% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.02 | 0.01 | 0.01 | 0.00 | 0.01 | 0.01 | 0.02 | -0.00 | -0.02 | -0.02 | -0.03 | -0.04 | -0.05 | -0.04 | -0.07 | -0.07 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.68 | 1.23 | 1.68 | 1.23 | 1.61 | 1.31 |
| 2013 | 0.31 | 0.69 | 0.26 | 0.69 | 0.26 | 0.65 | 0.35 |
| 2014 | 0.41 | 2.50 | 2.15 | 2.50 | 2.15 | 2.50 | 2.24 |
| 2015 | -0.10 | 0.66 | 0.29 | 0.66 | 0.29 | 0.56 | 0.30 |
| 2016 | 0.44 | 1.56 | 1.23 | 1.56 | 1.23 | 1.47 | 1.23 |
| 2017 | -0.11 | -0.40 | -0.72 | -0.40 | -0.72 | -0.60 | -0.83 |
| 2018 | -0.19 | -0.26 | -0.56 | -0.26 | -0.56 | -0.37 | -0.58 |
| 2019 | -0.39 | -0.35 | -0.58 | -0.35 | -0.58 | -0.40 | -0.58 |
| 2020 | -0.25 | -0.43 | -0.68 | -0.43 | -0.68 | -0.50 | -0.67 |
| 2021 | 0.30 | 1.32 | 1.08 | 1.32 | 1.08 | 1.33 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.91% against 1.92%).
- Against the market: long side 1.81% a year (Sharpe 0.56), short side 0.11% (Sharpe 0.03; positive = its names lagged the market); long share 94%. Raw: long 9.70%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.17% | 0.08 | 0.62 |
| mid | 66% | 1.27% | 0.60 | 0.34 |
| high | 25% | 0.49% | 0.53 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.155% | -8.0% | 562 |
| KBH@2004-01-02 | KBH | 0.107% | 5.5% | 2274 |
| CWEI@2004-01-02 |  | -0.100% | -5.2% | 1293 |
| NUVA@2004-05-13 | NUVA | 0.094% | 4.9% | 1580 |
| BOOT@2014-10-30 | BOOT | -0.092% | -4.8% | 1471 |
| ITMN@2004-01-02 | ITMN | 0.091% | 4.7% | 481 |
| BLNK@2018-02-14 | BLNK | -0.089% | -4.6% | 333 |
| MGNX@2013-10-10 | MGNX | 0.087% | 4.5% | 1742 |
| ZOLT@2004-01-02 |  | -0.085% | -4.4% | 543 |
| REGI@2012-01-19 | REGI | 0.083% | 4.3% | 2094 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00373 | 172.2% | -0.6417% | -3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00367 | 170.8% | 0.6259% | 3.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00348 | 151.2% | -0.5267% | -2.7% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01275 | 38.4% | -0.4900% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00188 | 230.9% | 0.4331% | 2.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00485 | 76.3% | -0.3703% | -1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00278 | 130.4% | 0.3624% | 1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00210 | 168.1% | 0.3533% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00241 | 130.0% | 0.3140% | 1.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00355 | 86.9% | -0.3083% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.03 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **67,391**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
