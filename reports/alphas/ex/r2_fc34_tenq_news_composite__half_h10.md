# r2_fc34_tenq_news_composite__half_h10

__half at DECAY 10; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.43** |
| Sharpe, gross, unsmoothed | 1.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.49 / 1.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.49 / 1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 21% / 23% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 3.02 |
| IC t-stat (Newey-West, 10 lags) | 7.31 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0143 / 6.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.74 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.43 | 1.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.43 | 1.26 |
| residual Sharpe after momentum and reversal | 1.49 | 1.36 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.29 |
| rank IC x 100 | 0.41 | 0.35 |
| IC t-stat | 7.31 | 6.12 |
| P&L t-stat, gross, unsmoothed | 4.74 | 4.00 |
| Sharpe, gross, best-net half-life | 0.77 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.43 | **1.49** | 0.02 | -0.06 | 0.01 |
| unsmoothed (h0) | 1.43 | 1.49 | 0.02 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | -0.02 | -0.00 | -0.03 | -0.07 | 0.13 | 0.08 | -0.14 | 0.05 | -0.01 | -0.03 | 0.02 | 0.01 | 0.12 | 0.10 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 1.43 | -0.05% | 4.03% | 32.0% |
| 2 | -0.07 | 1.11 | -0.15% | 2.37% | 18.8% |
| 5 | -0.33 | 0.78 | -0.54% | 1.60% | 12.7% |
| 10 | -0.32 | 0.76 | -0.47% | 1.35% | 10.7% |
| 20 | 0.09 | 0.74 | 0.12% | 0.61% | 4.8% |
| 40 | 0.27 | 0.77 | 0.38% | 0.45% | 3.6% |
| 60 | 0.27 | 0.71 | 0.39% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.28 | 0.17 | 0.15 | 0.13 | 0.13 | 0.12 | 0.13 | 0.07 | 0.07 | 0.02 | 0.01 | 0.03 | -0.02 | -0.02 | -0.00 | 0.02 | 0.03 | 0.06 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.24 | 0.38 | 2.24 | 0.38 | 2.37 | 2.00 |
| 2013 | 0.32 | -0.01 | -2.13 | -0.01 | -2.13 | 2.10 | 1.46 |
| 2014 | 0.34 | 1.00 | -1.08 | 1.00 | -1.08 | 1.81 | 1.22 |
| 2015 | 0.56 | 1.36 | -0.54 | 1.36 | -0.54 | 2.70 | 2.11 |
| 2016 | 0.86 | 3.29 | 1.60 | 3.29 | 1.60 | 0.34 | -0.25 |
| 2017 | 0.74 | 2.83 | 0.91 | 2.83 | 0.91 | 0.06 | -0.46 |
| 2018 | 0.46 | 1.73 | 0.14 | 1.73 | 0.14 | 0.95 | 0.44 |
| 2019 | 0.32 | 2.37 | 0.64 | 2.37 | 0.64 | -0.95 | -1.50 |
| 2020 | 0.08 | 0.80 | -0.00 | 0.80 | -0.00 | -2.59 | -3.02 |
| 2021 | 0.03 | 0.82 | -0.38 | 0.82 | -0.38 | 2.21 | 1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.43

- Top 1% of name-days: 32% of the gross P&L (21% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 4.16% against 4.14%).
- Against the market: long side 2.55% a year (Sharpe 0.95), short side 1.59% (Sharpe 0.61; positive = its names lagged the market); long share 62%. Raw: long 7.54%, short -3.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 2.92% | 1.43 | 0.18 |
| mid | -12% | -0.48% | -0.26 | 0.20 |
| high | 41% | 1.70% | 0.93 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.205% | 5.0% | 290 |
| CTRN@2005-05-18 | CTRN | 0.179% | 4.3% | 212 |
| BLI@2004-01-02 | BIG | 0.169% | 4.1% | 304 |
| LE@2014-04-07 | LE | -0.165% | -4.0% | 214 |
| GIII@2004-01-02 | GIII | 0.161% | 3.9% | 320 |
| JWN@2004-01-02 | JWN | 0.143% | 3.5% | 363 |
| TPNL@2018-08-10 | PAYS | -0.134% | -3.2% | 43 |
| BBY@2004-01-02 | BBY | 0.134% | 3.2% | 259 |
| WSM@2004-01-02 | WSM | 0.133% | 3.2% | 290 |
| LCI@2004-01-02 | LCI | 0.131% | 3.2% | 250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-25 | GME@2004-01-02 | GME | 0.03055 | 52.7% | 1.6096% | 3.9% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02279 | 58.4% | -1.3308% | -3.2% |  |
| 2020-03-24 | OSTK@2004-01-02 | OSTK | 0.04026 | 25.8% | 1.0393% | 2.5% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | -0.02189 | 45.2% | -0.9901% | -2.4% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | -0.03062 | 30.9% | -0.9469% | -2.3% |  |
| 2020-04-06 | FL@2004-01-02 | FL | 0.03813 | 20.6% | 0.7868% | 1.9% |  |
| 2019-08-30 | LCI@2004-01-02 | LCI | 0.04844 | 16.0% | 0.7746% | 1.9% |  |
| 2020-03-18 | ICHR@2016-12-09 | ICHR | -0.02644 | -28.2% | 0.7463% | 1.8% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.03131 | 22.2% | -0.6957% | -1.7% |  |
| 2020-04-14 | WDFC@2004-01-02 | WDFC | -0.05903 | 11.5% | -0.6785% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.21 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **84,023**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
