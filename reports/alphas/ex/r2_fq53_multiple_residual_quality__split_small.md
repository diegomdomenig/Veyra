# r2_fq53_multiple_residual_quality__split_small

__split outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 13% / -8% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.60 |
| residual Sharpe after momentum and reversal | 0.79 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.55 |
| rank IC x 100 | 0.10 | -0.05 |
| IC t-stat | 1.30 | -0.65 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.76 |
| Sharpe, gross, best-net half-life | 0.53 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.31 |
| best-net half-life | 2 | 0 |
| style R² | 0.40 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.79** | -0.27 | 0.02 | 0.15 |
| unsmoothed (h0) | 0.60 | 0.79 | -0.27 | 0.02 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.00 | -0.37 | 0.00 | 0.06 | -0.10 | -0.42 | -0.01 | -0.34 | 0.07 | 0.20 | 0.29 | 0.42 | 0.41 | -0.17 | 0.40 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.60 | 0.88% | 0.78% | 6.2% |
| 2 | 0.30 | 0.53 | 0.95% | 0.49% | 3.9% |
| 5 | 0.26 | 0.47 | 0.83% | 0.41% | 3.3% |
| 10 | 0.22 | 0.42 | 0.70% | 0.37% | 3.0% |
| 20 | 0.18 | 0.37 | 0.58% | 0.35% | 2.8% |
| 40 | 0.14 | 0.33 | 0.46% | 0.33% | 2.6% |
| 60 | 0.10 | 0.29 | 0.33% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.05 | 0.02 | 0.03 | 0.04 | 0.03 | 0.02 | 0.02 | 0.02 | 0.01 | -0.00 | 0.00 | 0.01 | 0.00 | 0.00 | -0.00 | -0.01 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.65 | 1.19 | 1.65 | 1.19 | 1.43 | 1.11 |
| 2013 | 0.23 | 0.71 | 0.27 | 0.71 | 0.27 | 0.66 | 0.35 |
| 2014 | 0.25 | 2.08 | 1.71 | 2.08 | 1.71 | 2.10 | 1.84 |
| 2015 | -0.06 | 1.42 | 1.04 | 1.42 | 1.04 | 1.32 | 1.04 |
| 2016 | 0.46 | 2.21 | 1.85 | 2.21 | 1.85 | 2.29 | 2.03 |
| 2017 | -0.23 | -0.72 | -1.03 | -0.72 | -1.03 | -0.85 | -1.07 |
| 2018 | 0.13 | 0.48 | 0.15 | 0.48 | 0.15 | 0.37 | 0.14 |
| 2019 | -0.20 | -0.29 | -0.58 | -0.29 | -0.58 | -0.42 | -0.63 |
| 2020 | -0.21 | -1.29 | -1.57 | -1.29 | -1.57 | -1.37 | -1.57 |
| 2021 | 0.23 | 1.12 | 0.88 | 1.12 | 0.88 | 1.12 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -27% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 2.03% against 1.92%).
- Against the market: long side 1.64% a year (Sharpe 0.54), short side 0.28% (Sharpe 0.08; positive = its names lagged the market); long share 85%. Raw: long 9.52%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.43% | 0.21 | 0.63 |
| mid | 58% | 1.11% | 0.56 | 0.34 |
| high | 19% | 0.37% | 0.41 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.217% | -11.4% | 562 |
| ASF@2004-01-02 | NSP | 0.111% | 5.8% | 2021 |
| BLNK@2018-02-14 | BLNK | -0.107% | -5.6% | 333 |
| FLGT@2016-09-29 | FLGT | -0.106% | -5.6% | 441 |
| BOOT@2014-10-30 | BOOT | -0.105% | -5.5% | 1471 |
| ZOLT@2004-01-02 |  | -0.100% | -5.2% | 543 |
| KPTI@2013-11-06 | KPTI | 0.099% | 5.2% | 1688 |
| KBH@2004-01-02 | KBH | 0.095% | 4.9% | 2274 |
| USNA@2004-01-02 | USNA | 0.089% | 4.7% | 2431 |
| NUVA@2004-05-13 | NUVA | 0.083% | 4.3% | 1580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00660 | 168.1% | -1.1092% | -5.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00499 | 151.2% | -0.7540% | -3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00406 | 170.8% | 0.6930% | 3.6% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01483 | 38.4% | -0.5701% | -3.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00706 | 76.3% | -0.5386% | -2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00177 | 230.9% | 0.4090% | 2.1% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00692 | 52.5% | -0.3634% | -1.9% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.00650 | -55.7% | 0.3624% | 1.9% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00634 | -55.6% | 0.3525% | 1.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00432 | -81.4% | -0.3518% | -1.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.04 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **68,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
