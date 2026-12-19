# r2_fc32_cash_confirmation__ctrl_c_h10

Control on the __h10 book: c = clip(SUR(cfo_q / A1), +-3) / 3 alone, held 10 sessions from the 10-Q.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.73** |
| Sharpe, gross, unsmoothed | 1.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.68 / 1.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.73 / 1.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 23% / 7% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 3.41 |
| IC t-stat (Newey-West, 10 lags) | 8.19 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0159 / 8.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.21 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -5.85 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 33.0% |
| cost-model cost a year | 24.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.80% / 1.97% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.73 | 1.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.73 | 1.44 |
| residual Sharpe after momentum and reversal | 1.68 | 1.46 |
| Sharpe, gross, returns clipped at ±30% | 1.73 | 1.44 |
| rank IC x 100 | 0.49 | 0.47 |
| IC t-stat | 8.19 | 7.80 |
| P&L t-stat, gross, unsmoothed | 5.21 | 4.51 |
| Sharpe, gross, best-net half-life | 1.73 | 1.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.73 | **1.68** | 0.11 | 0.00 | 0.03 |
| unsmoothed (h0) | 1.73 | 1.68 | 0.11 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.03 | 0.00 | -0.03 | -0.04 | 0.14 | -0.04 | 0.03 | 0.12 | -0.08 | -0.09 | -0.06 | -0.10 | 0.14 | 0.06 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 1.73 | 0.46% | 4.15% | 33.0% |
| 2 | -0.13 | 1.01 | -0.29% | 2.34% | 18.6% |
| 5 | -0.35 | 0.75 | -0.56% | 1.57% | 12.4% |
| 10 | -0.52 | 0.47 | -0.78% | 1.25% | 9.9% |
| 20 | -0.09 | 0.50 | -0.14% | 0.62% | 4.9% |
| 40 | 0.04 | 0.50 | 0.06% | 0.47% | 3.7% |
| 60 | 0.08 | 0.50 | 0.14% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.34 | 0.27 | 0.25 | 0.19 | 0.17 | 0.14 | 0.18 | 0.19 | 0.16 | 0.14 | 0.10 | 0.12 | 0.13 | 0.13 | 0.13 | 0.14 | 0.16 | 0.15 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.02 | -0.04 | 2.02 | -0.04 | 2.02 | -0.04 |
| 2013 | 0.43 | 0.49 | -2.16 | 0.49 | -2.16 | 0.49 | -2.16 |
| 2014 | 0.57 | 2.02 | -0.21 | 2.02 | -0.21 | 2.02 | -0.21 |
| 2015 | 0.74 | 3.25 | 1.23 | 3.25 | 1.23 | 3.25 | 1.23 |
| 2016 | 0.72 | 4.40 | 2.67 | 4.40 | 2.67 | 4.40 | 2.67 |
| 2017 | 0.79 | 1.74 | -0.27 | 1.74 | -0.27 | 1.74 | -0.27 |
| 2018 | 0.40 | 2.28 | 0.48 | 2.28 | 0.48 | 2.28 | 0.48 |
| 2019 | 0.36 | 0.23 | -1.31 | 0.23 | -1.31 | 0.23 | -1.31 |
| 2020 | 0.19 | 1.26 | 0.41 | 1.26 | 0.41 | 1.26 | 0.41 |
| 2021 | 0.25 | 1.45 | -0.03 | 1.45 | -0.03 | 1.45 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.73

- Top 1% of name-days: 43% of the gross P&L (23% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.73 (return a year 4.74% against 4.79%).
- Against the market: long side 2.80% a year (Sharpe 1.00), short side 1.97% (Sharpe 0.74; positive = its names lagged the market); long share 59%. Raw: long 8.34%, short -3.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 2.61% | 1.41 | 0.19 |
| mid | 8% | 0.40% | 0.23 | 0.21 |
| high | 37% | 1.78% | 0.97 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRAN@2011-07-22 | FRAN | -0.209% | -4.4% | 196 |
| GIII@2004-01-02 | GIII | 0.175% | 3.7% | 324 |
| JWN@2004-01-02 | JWN | 0.172% | 3.6% | 368 |
| CONN@2004-01-02 | CONN | 0.170% | 3.5% | 226 |
| BBY@2004-01-02 | BBY | 0.166% | 3.5% | 263 |
| CTRN@2005-05-18 | CTRN | 0.153% | 3.2% | 237 |
| FLXN@2014-02-12 |  | -0.143% | -3.0% | 200 |
| DDS@2004-01-02 | DDS | 0.139% | 2.9% | 368 |
| LE@2014-04-07 | LE | -0.135% | -2.8% | 215 |
| EXPR@2010-05-13 | EXPR | -0.133% | -2.8% | 220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.03118 | 38.4% | 1.1966% | 2.5% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01899 | 58.4% | -1.1090% | -2.3% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.02729 | 38.2% | 1.0425% | 2.2% |  |
| 2016-09-21 | CONN@2004-01-02 | CONN | 0.05858 | 16.9% | 0.9918% | 2.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01220 | 71.9% | 0.8775% | 1.8% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | -0.02767 | 30.9% | -0.8555% | -1.8% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.01556 | 51.8% | 0.8054% | 1.7% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | -0.01662 | 45.2% | -0.7517% | -1.6% |  |
| 2020-03-19 | BNFT@2013-09-18 | BNFT | -0.02060 | 34.6% | -0.7132% | -1.5% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.02778 | 25.3% | -0.7029% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.28 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **78,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
