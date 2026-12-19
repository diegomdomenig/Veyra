# r2_fc33_accruals_at_filing__large

The main in the larger half by market cap (previous session); other names neutral.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 22% / 11% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.84 |
| residual Sharpe after momentum and reversal | 0.88 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.82 |
| rank IC x 100 | 0.09 | 0.10 |
| IC t-stat | 2.47 | 2.70 |
| P&L t-stat, gross, unsmoothed | 3.06 | 2.93 |
| Sharpe, gross, best-net half-life | 0.34 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.88** | -0.04 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.87 | 0.88 | -0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.06 | -0.11 | -0.03 | 0.04 | -0.09 | -0.18 | -0.11 | -0.18 | -0.02 | 0.16 | 0.11 | 0.15 | 0.08 | -0.13 | 0.09 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.87 | -1.64% | 3.94% | 31.3% |
| 2 | -0.60 | 0.41 | -1.44% | 2.19% | 17.4% |
| 5 | -0.61 | 0.31 | -1.04% | 1.32% | 10.5% |
| 10 | -0.44 | 0.36 | -0.59% | 0.82% | 6.5% |
| 20 | -0.26 | 0.37 | -0.34% | 0.56% | 4.5% |
| 40 | -0.18 | 0.35 | -0.24% | 0.45% | 3.6% |
| 60 | -0.14 | 0.34 | -0.19% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.05 | 0.05 | 0.03 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.06 | 0.06 | 0.02 | 0.04 | 0.03 | 0.00 | -0.00 | 0.04 | 0.02 | 0.05 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.91 | -0.80 | 0.91 | -0.80 | 0.86 | 0.37 |
| 2013 | 0.03 | 0.96 | -0.77 | 0.96 | -0.77 | -0.79 | -1.42 |
| 2014 | 0.06 | 0.20 | -1.55 | 0.20 | -1.55 | 0.49 | -0.05 |
| 2015 | 0.08 | 0.33 | -1.31 | 0.33 | -1.31 | 0.08 | -0.44 |
| 2016 | 0.24 | 1.70 | 0.03 | 1.70 | 0.03 | 0.56 | 0.00 |
| 2017 | 0.16 | 2.22 | 0.55 | 2.22 | 0.55 | 0.30 | -0.32 |
| 2018 | 0.09 | 1.03 | -0.36 | 1.03 | -0.36 | 2.78 | 2.25 |
| 2019 | -0.04 | -0.24 | -1.64 | -0.24 | -1.64 | 0.06 | -0.47 |
| 2020 | 0.13 | 0.97 | -0.12 | 0.97 | -0.12 | -1.41 | -1.72 |
| 2021 | 0.14 | 0.92 | -0.21 | 0.92 | -0.21 | 1.79 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 50% of the gross P&L (22% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.47% against 2.54%).
- Against the market: long side 0.24% a year (Sharpe 0.07), short side 2.29% (Sharpe 0.65; positive = its names lagged the market); long share 10%. Raw: long 7.27%, short -4.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.12% | 0.35 | 0.02 |
| mid | 22% | 0.56% | 0.34 | 0.26 |
| high | 73% | 1.86% | 0.71 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPLK@2012-04-19 | SPLK | -0.215% | -8.5% | 619 |
| PAY@2005-04-29 | PAY | 0.211% | 8.3% | 193 |
| NDSN@2004-01-02 | NDSN | -0.162% | -6.4% | 728 |
| OLLI@2015-07-16 | OLLI | 0.161% | 6.4% | 276 |
| DE@2004-01-02 | DE | -0.159% | -6.3% | 785 |
| RPM@2004-01-02 | RPM | 0.155% | 6.1% | 621 |
| CPB@2004-01-02 | CPB | 0.148% | 5.8% | 759 |
| PSTG@2015-10-07 | PSTG | -0.140% | -5.5% | 297 |
| STZ@2004-01-02 | STZ | 0.136% | 5.4% | 695 |
| GME@2004-01-02 | GME | 0.136% | 5.3% | 413 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | INTC@2004-01-02 | INTC | 0.19565 | 4.6% | 0.9036% | 3.6% |  |
| 2016-07-06 | VRX@2004-01-02 | VRX | -0.04418 | 15.6% | -0.6887% | -2.7% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.05449 | 12.2% | 0.6670% | 2.6% |  |
| 2021-04-14 | MARA@2014-07-28 | MARA | -0.04220 | -15.7% | 0.6644% | 2.6% |  |
| 2015-06-22 | AMBA@2012-10-10 | AMBA | 0.03043 | -20.9% | -0.6373% | -2.5% |  |
| 2018-10-10 | ADBE@2004-01-02 | ADBE | 0.09542 | -6.4% | -0.6101% | -2.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00848 | 71.9% | 0.6098% | 2.4% |  |
| 2020-04-06 | SPLK@2012-04-19 | SPLK | -0.03625 | 15.9% | -0.5770% | -2.3% |  |
| 2017-04-04 | SPLS@2004-01-02 | SPLS | 0.05728 | 9.8% | 0.5622% | 2.2% |  |
| 2021-01-28 | HELE@2004-01-02 | HELE | -0.10302 | -5.4% | 0.5611% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.06 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **80,726**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
