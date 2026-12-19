# r2_fc32_cash_confirmation__fade_z_h5

__fade_h5 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.16 / 1.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 27% / 1% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 4.05 |
| IC t-stat (Newey-West, 10 lags) | 8.06 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0211 / 7.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.23 | 0.97 |
| residual Sharpe after momentum and reversal | 1.16 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.06 |
| rank IC x 100 | 0.59 | 0.56 |
| IC t-stat | 8.06 | 7.03 |
| P&L t-stat, gross, unsmoothed | 3.74 | 3.11 |
| Sharpe, gross, best-net half-life | 0.58 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.23 | **1.16** | 0.14 | 0.02 | 0.04 |
| unsmoothed (h0) | 1.23 | 1.16 | 0.14 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | -0.02 | 0.01 | -0.03 | -0.10 | 0.49 | -0.01 | 0.21 | 0.10 | -0.15 | -0.21 | 0.02 | -0.13 | 0.29 | 0.35 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 1.23 | -0.41% | 4.29% | 34.0% |
| 2 | -0.21 | 0.73 | -0.61% | 2.60% | 20.7% |
| 5 | -0.41 | 0.54 | -0.82% | 1.73% | 13.7% |
| 10 | -0.41 | 0.45 | -0.76% | 1.37% | 10.9% |
| 20 | 0.07 | 0.54 | 0.12% | 0.64% | 5.1% |
| 40 | 0.18 | 0.55 | 0.34% | 0.45% | 3.6% |
| 60 | 0.23 | 0.58 | 0.43% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.29 | 0.24 | 0.20 | 0.18 | 0.17 | 0.12 | 0.21 | 0.17 | 0.12 | 0.07 | 0.09 | 0.10 | 0.14 | 0.13 | 0.09 | 0.13 | 0.11 | 0.12 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.98 | 2.44 | 0.75 | 2.44 | 0.75 | 1.40 | 1.06 |
| 2013 | 0.44 | 2.22 | 0.02 | 2.22 | 0.02 | 0.77 | 0.30 |
| 2014 | 0.62 | 2.11 | 0.32 | 2.11 | 0.32 | 0.76 | 0.21 |
| 2015 | 0.79 | 3.07 | 1.47 | 3.07 | 1.47 | 1.77 | 1.41 |
| 2016 | 0.88 | 2.40 | 0.88 | 2.40 | 0.88 | -0.50 | -0.85 |
| 2017 | 1.04 | 3.57 | 1.84 | 3.57 | 1.84 | 1.48 | 1.15 |
| 2018 | 0.52 | 1.62 | 0.11 | 1.62 | 0.11 | 1.91 | 1.51 |
| 2019 | 0.50 | 0.46 | -1.15 | 0.46 | -1.15 | -1.18 | -1.57 |
| 2020 | 0.01 | -0.66 | -1.50 | -0.66 | -1.50 | -1.28 | -1.54 |
| 2021 | 0.29 | -0.40 | -1.48 | -0.40 | -1.48 | 1.94 | 1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.23

- Top 1% of name-days: 15% of the gross P&L (27% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 4.11% against 3.99%).
- Against the market: long side 2.65% a year (Sharpe 1.00), short side 1.34% (Sharpe 0.47; positive = its names lagged the market); long share 66%. Raw: long 2.86%, short 1.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 2.77% | 1.29 | 0.12 |
| mid | 24% | 0.96% | 0.44 | 0.13 |
| high | 7% | 0.26% | 0.14 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CMTL@2004-01-02 | CMTL | 0.289% | 7.3% | 105 |
| CMN@2004-01-02 |  | -0.270% | -6.8% | 80 |
| LTD@2004-01-02 | LB | -0.242% | -6.1% | 104 |
| CTRN@2005-05-18 | CTRN | 0.203% | 5.1% | 79 |
| BNFT@2013-09-18 | BNFT | 0.177% | 4.4% | 114 |
| DDS@2004-01-02 | DDS | 0.177% | 4.4% | 106 |
| JWN@2004-01-02 | JWN | 0.175% | 4.4% | 106 |
| CHUY@2012-07-24 | CHUY | -0.169% | -4.2% | 127 |
| FRAN@2011-07-22 | FRAN | -0.146% | -3.7% | 59 |
| EXPR@2010-05-13 | EXPR | -0.146% | -3.7% | 69 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | CAKE@2004-01-02 | CAKE | -0.07735 | -28.1% | 2.1714% | 5.5% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.09345 | 22.9% | 2.1375% | 5.4% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.03404 | 58.4% | -1.9878% | -5.0% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.06531 | -29.9% | -1.9517% | -4.9% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.07928 | 21.4% | -1.6967% | -4.3% |  |
| 2020-03-18 | STML@2013-01-29 | STML | 0.08558 | -19.6% | -1.6752% | -4.2% |  |
| 2020-03-16 | CMN@2004-01-02 | CMD | 0.07312 | -22.5% | -1.6442% | -4.1% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.04655 | -26.2% | 1.2196% | 3.1% |  |
| 2020-03-18 | CHUY@2012-07-24 | CHUY | 0.03711 | -31.1% | -1.1551% | -2.9% |  |
| 2020-03-12 | BNFT@2013-09-18 | BNFT | -0.08922 | -12.2% | 1.0923% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 0.44 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **79,501**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
