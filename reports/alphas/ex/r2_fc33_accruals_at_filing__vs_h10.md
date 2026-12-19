# r2_fc33_accruals_at_filing__vs_h10

The main held 10 sessions, sized by inverse volatility.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.60** |
| Sharpe, gross, unsmoothed | 1.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.62 / 1.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.61 / 1.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 23% / -10% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 6.00 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0098 / 5.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.60 | 1.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.60 | 1.58 |
| residual Sharpe after momentum and reversal | 1.62 | 1.62 |
| Sharpe, gross, returns clipped at ±30% | 1.61 | 1.57 |
| rank IC x 100 | 0.30 | 0.29 |
| IC t-stat | 6.00 | 5.62 |
| P&L t-stat, gross, unsmoothed | 4.73 | 4.58 |
| Sharpe, gross, best-net half-life | 0.82 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.60 | **1.62** | -0.06 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.60 | 1.62 | -0.06 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.12 | -0.01 | 0.01 | -0.10 | -0.18 | -0.00 | -0.23 | -0.02 | 0.15 | 0.13 | 0.10 | 0.10 | -0.17 | 0.11 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 1.60 | -0.44% | 4.21% | 33.4% |
| 2 | -0.23 | 1.24 | -0.40% | 2.37% | 18.8% |
| 5 | -0.65 | 0.70 | -0.87% | 1.58% | 12.6% |
| 10 | -0.62 | 0.63 | -0.74% | 1.25% | 9.9% |
| 20 | -0.15 | 0.71 | -0.16% | 0.67% | 5.3% |
| 40 | 0.15 | 0.84 | 0.17% | 0.53% | 4.2% |
| 60 | 0.19 | 0.82 | 0.22% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.23 | 0.10 | 0.10 | 0.11 | 0.13 | 0.14 | 0.11 | 0.08 | 0.05 | 0.02 | 0.05 | 0.08 | 0.06 | 0.07 | 0.09 | 0.05 | 0.04 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.12 | -2.23 | -0.12 | -2.23 | 1.08 | 0.52 |
| 2013 | 0.39 | 3.08 | 0.31 | 3.08 | 0.31 | 0.82 | -0.07 |
| 2014 | 0.23 | 3.01 | 0.62 | 3.01 | 0.62 | 0.80 | -0.05 |
| 2015 | 0.32 | 1.85 | -0.12 | 1.85 | -0.12 | 0.25 | -0.51 |
| 2016 | 0.58 | 2.96 | 0.89 | 2.96 | 0.89 | 2.75 | 2.04 |
| 2017 | 0.65 | 2.64 | 0.56 | 2.64 | 0.56 | 0.77 | 0.07 |
| 2018 | 0.24 | 0.92 | -0.94 | 0.92 | -0.94 | 2.72 | 2.07 |
| 2019 | 0.23 | 0.30 | -1.42 | 0.30 | -1.42 | 1.68 | 0.95 |
| 2020 | 0.19 | 1.76 | 0.69 | 1.76 | 0.69 | -1.99 | -2.41 |
| 2021 | 0.07 | 0.57 | -1.22 | 0.57 | -1.22 | 1.83 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.60

- Top 1% of name-days: 51% of the gross P&L (23% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.61 (return a year 3.88% against 3.94%).
- Against the market: long side 2.54% a year (Sharpe 0.98), short side 1.38% (Sharpe 0.52; positive = its names lagged the market); long share 65%. Raw: long 7.50%, short -3.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 2.26% | 1.30 | 0.19 |
| mid | 18% | 0.71% | 0.45 | 0.20 |
| high | 25% | 0.98% | 0.62 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MYOV@2016-10-27 | MYOV | 0.179% | 4.5% | 80 |
| BKE@2004-01-02 | BKE | 0.139% | 3.5% | 309 |
| LE@2014-04-07 | LE | -0.136% | -3.5% | 246 |
| FLXN@2014-02-12 |  | -0.128% | -3.3% | 200 |
| FRAN@2011-07-22 | FRAN | -0.126% | -3.2% | 197 |
| GME@2004-01-02 | GME | -0.114% | -2.9% | 298 |
| PETS@2004-01-23 | PETS | -0.113% | -2.9% | 315 |
| HIBB@2004-01-02 | HIBB | 0.113% | 2.9% | 321 |
| PLCE@2004-01-02 | PLCE | -0.112% | -2.8% | 359 |
| AZPN@2004-01-02 | AZPN | -0.111% | -2.8% | 304 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.04639 | 38.2% | 1.7723% | 4.5% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02369 | 38.4% | 0.9093% | 2.3% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01160 | 58.4% | -0.6775% | -1.7% |  |
| 2020-03-24 | CIEN@2004-01-02 | CIEN | -0.05063 | 12.7% | -0.6413% | -1.6% |  |
| 2020-04-06 | FL@2004-01-02 | FL | -0.03006 | 20.6% | -0.6202% | -1.6% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.02407 | 25.3% | -0.6092% | -1.5% |  |
| 2020-03-18 | CHUY@2012-07-24 | CHUY | 0.01863 | -31.1% | -0.5800% | -1.5% |  |
| 2021-04-05 | THLD@2005-02-04 | MTEM | -0.02373 | -23.6% | 0.5590% | 1.4% |  |
| 2018-10-24 | CE@2005-01-21 | CE | 0.08230 | -6.7% | -0.5534% | -1.4% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | 0.01938 | 28.1% | 0.5454% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.15 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **81,391**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
