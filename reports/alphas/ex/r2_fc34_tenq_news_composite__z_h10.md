# r2_fc34_tenq_news_composite__z_h10

__h10 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.44 / 1.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.43 / 1.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 24% / 2% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 2.68 |
| IC t-stat (Newey-West, 10 lags) | 6.91 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0125 / 6.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.36 | 1.24 |
| residual Sharpe after momentum and reversal | 1.44 | 1.33 |
| Sharpe, gross, returns clipped at ±30% | 1.43 | 1.28 |
| rank IC x 100 | 0.36 | 0.29 |
| IC t-stat | 6.91 | 5.13 |
| P&L t-stat, gross, unsmoothed | 4.61 | 3.97 |
| Sharpe, gross, best-net half-life | 0.79 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.32 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.36 | **1.44** | -0.01 | -0.07 | 0.01 |
| unsmoothed (h0) | 1.36 | 1.44 | -0.01 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.05 | 0.01 | -0.03 | -0.06 | 0.01 | 0.11 | -0.22 | 0.04 | 0.04 | 0.02 | 0.06 | 0.07 | 0.06 | 0.09 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 1.36 | -0.08% | 4.34% | 34.5% |
| 2 | -0.07 | 1.06 | -0.17% | 2.48% | 19.6% |
| 5 | -0.17 | 0.89 | -0.30% | 1.67% | 13.2% |
| 10 | -0.11 | 0.91 | -0.18% | 1.40% | 11.1% |
| 20 | 0.22 | 0.82 | 0.32% | 0.61% | 4.8% |
| 40 | 0.33 | 0.79 | 0.50% | 0.44% | 3.5% |
| 60 | 0.30 | 0.72 | 0.46% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.28 | 0.22 | 0.16 | 0.12 | 0.14 | 0.10 | 0.08 | 0.07 | 0.05 | 0.03 | -0.01 | -0.03 | -0.05 | -0.07 | -0.01 | 0.02 | 0.06 | 0.03 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.52 | 0.99 | 2.52 | 0.99 | 2.48 | 2.14 |
| 2013 | 0.07 | -0.14 | -2.13 | -0.14 | -2.13 | 1.42 | 0.85 |
| 2014 | 0.33 | 1.57 | -0.35 | 1.57 | -0.35 | 2.27 | 1.70 |
| 2015 | 0.30 | 1.46 | -0.30 | 1.46 | -0.30 | 2.48 | 1.93 |
| 2016 | 0.70 | 2.67 | 1.06 | 2.67 | 1.06 | 0.05 | -0.52 |
| 2017 | 0.61 | 2.05 | 0.31 | 2.05 | 0.31 | 0.08 | -0.41 |
| 2018 | 0.35 | 2.29 | 0.82 | 2.29 | 0.82 | 0.86 | 0.39 |
| 2019 | 0.54 | 2.41 | 0.76 | 2.41 | 0.76 | -0.31 | -0.80 |
| 2020 | 0.09 | 0.42 | -0.42 | 0.42 | -0.42 | -2.11 | -2.51 |
| 2021 | 0.15 | 0.51 | -0.55 | 0.51 | -0.55 | 1.62 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.36

- Top 1% of name-days: 31% of the gross P&L (24% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.43 (return a year 4.47% against 4.43%).
- Against the market: long side 3.15% a year (Sharpe 1.08), short side 1.27% (Sharpe 0.44; positive = its names lagged the market); long share 71%. Raw: long 8.14%, short -3.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 3.18% | 1.33 | 0.18 |
| mid | -10% | -0.46% | -0.22 | 0.20 |
| high | 38% | 1.70% | 0.85 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.251% | 5.7% | 212 |
| LE@2014-04-07 | LE | -0.207% | -4.7% | 214 |
| OSTK@2004-01-02 | OSTK | 0.205% | 4.6% | 290 |
| PVH@2004-01-02 | PVH | 0.184% | 4.2% | 316 |
| KMRT@2004-01-02 | SHLD | -0.183% | -4.1% | 166 |
| GME@2004-01-02 | GME | 0.175% | 3.9% | 258 |
| PETS@2004-01-23 | PETS | -0.167% | -3.8% | 310 |
| FIVE@2012-07-19 | FIVE | -0.159% | -3.6% | 304 |
| STGS@2004-01-02 | SSI | -0.148% | -3.4% | 96 |
| LCI@2004-01-02 | LCI | 0.144% | 3.2% | 250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.03514 | 58.4% | -2.0519% | -4.6% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.02833 | 52.7% | 1.4925% | 3.4% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | 0.04167 | 28.1% | 1.1724% | 2.7% |  |
| 2020-03-24 | FIVE@2012-07-19 | FIVE | -0.05075 | 22.5% | -1.1400% | -2.6% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.05069 | -19.2% | -0.9745% | -2.2% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.04497 | 21.4% | -0.9625% | -2.2% |  |
| 2020-03-18 | ICHR@2016-12-09 | ICHR | -0.03291 | -28.2% | 0.9290% | 2.1% |  |
| 2021-06-03 | PETS@2004-01-23 | PETS | -0.03155 | -28.3% | 0.8939% | 2.0% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | -0.02888 | 30.9% | -0.8930% | -2.0% |  |
| 2020-03-24 | OSTK@2004-01-02 | OSTK | 0.03429 | 25.8% | 0.8851% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.19 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **83,407**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
