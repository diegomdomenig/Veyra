# r2_fq53_multiple_residual_quality__split_plag21

Doubt test on __split: separate size fits with the price input lagged 21 more sessions.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.08 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 226% / 12% / 279% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.39 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | 0.03 |
| residual Sharpe after momentum and reversal | 0.37 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.01 |
| rank IC x 100 | -0.18 | -0.32 |
| IC t-stat | -1.39 | -2.12 |
| P&L t-stat, gross, unsmoothed | -0.13 | 0.09 |
| Sharpe, gross, best-net half-life | -0.08 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.21 |
| best-net half-life | 60 | 10 |
| style R² | 0.63 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **0.37** | -0.33 | -0.09 | 0.39 |
| unsmoothed (h0) | -0.05 | 0.37 | -0.33 | -0.09 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.38 | 0.03 | -0.05 | -0.07 | -0.56 | 0.07 | -0.51 | 0.05 | 0.37 | 0.38 | 0.48 | 0.46 | -0.32 | 0.63 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.05 | -1.04% | 0.67% | 5.4% |
| 2 | -0.36 | -0.09 | -0.87% | 0.41% | 3.3% |
| 5 | -0.34 | -0.09 | -0.82% | 0.35% | 2.7% |
| 10 | -0.31 | -0.08 | -0.76% | 0.31% | 2.5% |
| 20 | -0.30 | -0.08 | -0.72% | 0.29% | 2.3% |
| 40 | -0.29 | -0.08 | -0.72% | 0.27% | 2.1% |
| 60 | -0.29 | -0.08 | -0.71% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.19 | -0.20 | -0.22 | -0.23 | -0.22 | -0.23 | -0.23 | -0.22 | -0.22 | -0.23 | -0.23 | -0.23 | -0.23 | -0.24 | -0.24 | -0.24 | -0.24 | -0.24 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.00 | -0.51 | -0.00 | -0.51 | -0.44 | -0.72 |
| 2013 | 0.45 | 1.18 | 0.60 | 1.18 | 0.60 | 1.13 | 0.81 |
| 2014 | 0.53 | 1.62 | 1.12 | 1.62 | 1.12 | 2.03 | 1.75 |
| 2015 | -0.32 | -0.01 | -0.44 | -0.01 | -0.44 | -0.08 | -0.34 |
| 2016 | 0.41 | 2.16 | 1.71 | 2.16 | 1.71 | 1.95 | 1.72 |
| 2017 | -0.38 | -0.89 | -1.37 | -0.89 | -1.37 | -1.20 | -1.46 |
| 2018 | -0.56 | -1.02 | -1.42 | -1.02 | -1.42 | -1.23 | -1.46 |
| 2019 | -0.68 | -0.51 | -0.84 | -0.51 | -0.84 | -0.60 | -0.79 |
| 2020 | -1.19 | -2.22 | -2.55 | -2.22 | -2.55 | -2.02 | -2.19 |
| 2021 | 0.19 | 0.84 | 0.58 | 0.84 | 0.58 | 0.99 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: 226% of the gross P&L (12% of the absolute contributions); top 10 names: 279%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.19% against -0.11%).
- Against the market: long side 0.39% a year (Sharpe 0.31), short side -0.52% (Sharpe -0.27; positive = its names lagged the market); long share -280%. Raw: long 8.26%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 304% | -0.34% | -0.35 | 0.32 |
| mid | 45% | -0.05% | -0.04 | 0.34 |
| high | -249% | 0.28% | 0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.072% | 64.9% | 565 |
| TSLA@2010-06-29 | TSLA | -0.055% | 49.1% | 2478 |
| ISIS@2004-01-02 | IONS | -0.050% | 44.5% | 2515 |
| KPTI@2013-11-06 | KPTI | 0.049% | -44.1% | 1688 |
| MPWR@2004-11-19 | MPWR | -0.048% | 43.4% | 2468 |
| IMMU@2004-01-02 |  | -0.048% | 43.4% | 786 |
| RGEN@2004-01-02 | RGEN | -0.045% | 40.0% | 1911 |
| RH@2012-11-02 | RH | -0.043% | 39.0% | 2055 |
| LYV@2005-12-22 | LYV | 0.042% | -37.6% | 2479 |
| TWP@2004-01-02 | TREX | -0.041% | 36.6% | 2471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00176 | 168.1% | -0.2957% | 26.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00171 | 151.2% | -0.2589% | 23.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 230.9% | 0.2462% | -22.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00127 | 134.8% | 0.1714% | -15.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1631% | -14.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00142 | 112.2% | -0.1589% | 14.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00203 | 76.3% | -0.1547% | 13.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1546% | -13.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00172 | 87.0% | -0.1493% | 13.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00149 | 97.6% | -0.1455% | 13.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.04 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **68,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
