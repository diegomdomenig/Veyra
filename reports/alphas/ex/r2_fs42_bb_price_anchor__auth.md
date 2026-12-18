# r2_fs42_bb_price_anchor__auth

The main score only where the remaining authorisation exceeds two quarters of pace (buyback_auth_left > buyback_ttm / 2); other names at 0.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.18 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 170% / 13% / 69% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.62 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 8.2% |
| cost-model cost a year | 3.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.30% / -1.07% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.25 |
| residual Sharpe after momentum and reversal | 0.18 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.22 |
| rank IC x 100 | -0.07 | -0.07 |
| IC t-stat | -1.62 | -1.46 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.85 |
| Sharpe, gross, best-net half-life | 0.25 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.20 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.18** | -0.40 | 0.43 | 0.21 |
| unsmoothed (h0) | 0.26 | 0.18 | -0.40 | 0.43 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.15 | -0.01 | -0.11 | 0.05 | 0.02 | -0.33 | -0.23 | -0.08 | -0.14 | 0.16 | 0.16 | 0.15 | 0.08 | -0.09 | 0.20 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.26 | -0.91% | 2.05% | 16.3% |
| 2 | -0.01 | 0.25 | -0.03% | 1.04% | 8.2% |
| 5 | -0.01 | 0.20 | -0.07% | 0.77% | 6.1% |
| 10 | -0.04 | 0.15 | -0.19% | 0.63% | 5.0% |
| 20 | -0.06 | 0.11 | -0.27% | 0.52% | 4.1% |
| 40 | -0.07 | 0.09 | -0.31% | 0.44% | 3.5% |
| 60 | -0.10 | 0.06 | -0.42% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.06 | -0.07 | -0.08 | -0.10 | -0.11 | -0.09 | -0.11 | -0.11 | -0.09 | -0.07 | -0.08 | -0.10 | -0.09 | -0.07 | -0.08 | -0.06 | -0.07 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 2.44 | 1.88 | 2.44 | 1.88 | 2.90 | 2.59 |
| 2013 | -0.06 | 0.31 | -0.29 | 0.31 | -0.29 | 0.07 | -0.29 |
| 2014 | -0.13 | -2.14 | -2.66 | -2.14 | -2.66 | -2.35 | -2.66 |
| 2015 | -0.09 | -0.23 | -0.71 | -0.23 | -0.71 | -0.33 | -0.60 |
| 2016 | -0.10 | -0.36 | -0.88 | -0.36 | -0.88 | -0.38 | -0.67 |
| 2017 | 0.02 | -1.01 | -1.53 | -1.01 | -1.53 | -0.85 | -1.16 |
| 2018 | -0.29 | -0.37 | -0.73 | -0.37 | -0.73 | -0.35 | -0.55 |
| 2019 | 0.03 | 2.00 | 1.43 | 2.00 | 1.43 | 1.84 | 1.53 |
| 2020 | -0.08 | 1.25 | 0.97 | 1.25 | 0.97 | 1.19 | 1.02 |
| 2021 | -0.11 | -0.25 | -0.68 | -0.25 | -0.68 | -0.15 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 170% of the gross P&L (13% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 1.28% against 1.40%).
- Against the market: long side 2.20% a year (Sharpe 0.52), short side -0.83% (Sharpe -0.19; positive = its names lagged the market); long share 161%. Raw: long 10.09%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.01 | 0.15 |
| mid | 40% | 0.56% | 0.16 | 0.30 |
| high | 58% | 0.80% | 0.22 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLEX@2004-01-02 | FLEX | 0.572% | 41.0% | 1111 |
| KMRT@2004-01-02 | SHLD | 0.521% | 37.3% | 104 |
| AMAT@2004-01-02 | AMAT | -0.365% | -26.1% | 1387 |
| ADS@2004-01-02 | ADS | -0.319% | -22.9% | 898 |
| AEIS@2004-01-02 | AEIS | 0.307% | 22.0% | 294 |
| SWKS@2004-01-02 | SWKS | -0.288% | -20.6% | 1246 |
| CDN@2004-01-02 | CDNS | -0.286% | -20.5% | 1114 |
| WLP@2004-01-02 | ANTM | 0.279% | 20.0% | 1860 |
| ETSY@2015-04-16 | ETSY | 0.277% | 19.8% | 249 |
| MDRX@2004-01-02 | MDRX | 0.264% | 18.9% | 313 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.04352 | 51.9% | 2.2575% | 16.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.02397 | 55.7% | 1.3347% | 9.6% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.05518 | -24.2% | -1.3328% | -9.6% |  |
| 2020-03-19 | FLEX@2004-01-02 | FLEX | 0.05465 | 23.3% | 1.2733% | 9.1% |  |
| 2015-08-07 | CENX@2004-01-02 | CENX | 0.03156 | -37.0% | -1.1671% | -8.4% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.03289 | -35.2% | -1.1570% | -8.3% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.04207 | 27.0% | 1.1368% | 8.2% |  |
| 2020-03-24 | GPN@2004-01-02 | GPN | -0.05120 | 21.7% | -1.1098% | -8.0% |  |
| 2021-01-19 | AEIS@2004-01-02 | AEIS | 0.14852 | 7.4% | 1.1036% | 7.9% |  |
| 2020-03-16 | NUAN@2004-01-02 | NUAN | -0.06432 | -16.8% | 1.0809% | 7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.02 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **20,624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
