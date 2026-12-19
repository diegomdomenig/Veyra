# r2_fc31_cfo_resid_10q__epos

The main where the release's EPS surprise was >= 0 (Battalio et al.: informed traders act on filings only after good earnings news); other names neutral.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 23% / 18% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 2.07 |
| IC t-stat (Newey-West, 10 lags) | 6.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0096 / 5.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.47 |
| residual Sharpe after momentum and reversal | 0.92 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.50 |
| rank IC x 100 | 0.27 | 0.21 |
| IC t-stat | 6.05 | 4.59 |
| P&L t-stat, gross, unsmoothed | 3.14 | 1.51 |
| Sharpe, gross, best-net half-life | 0.55 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.92** | 0.07 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.97 | 0.92 | 0.07 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.03 | 0.01 | -0.00 | -0.08 | 0.31 | 0.04 | 0.11 | 0.03 | -0.13 | -0.14 | -0.11 | -0.14 | 0.19 | 0.13 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.97 | -0.87% | 3.70% | 29.4% |
| 2 | -0.73 | 0.23 | -1.85% | 2.19% | 17.4% |
| 5 | -0.77 | 0.08 | -1.44% | 1.35% | 10.7% |
| 10 | -0.43 | 0.33 | -0.63% | 0.86% | 6.8% |
| 20 | -0.15 | 0.46 | -0.21% | 0.59% | 4.7% |
| 40 | 0.03 | 0.56 | 0.04% | 0.46% | 3.6% |
| 60 | 0.06 | 0.55 | 0.08% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.16 | 0.19 | 0.16 | 0.18 | 0.17 | 0.13 | 0.10 | 0.08 | 0.06 | 0.03 | 0.04 | 0.04 | 0.01 | 0.02 | 0.01 | 0.03 | 0.05 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.17 | -1.26 | 0.17 | -1.26 | 1.38 | 0.92 |
| 2013 | 0.03 | -1.40 | -3.09 | -1.40 | -3.09 | -0.53 | -1.24 |
| 2014 | 0.40 | 1.88 | 0.55 | 1.88 | 0.55 | 0.38 | -0.15 |
| 2015 | 0.30 | 0.83 | -0.65 | 0.83 | -0.65 | 0.85 | 0.30 |
| 2016 | 0.39 | 2.39 | 1.19 | 2.39 | 1.19 | 0.75 | 0.12 |
| 2017 | 0.31 | 1.69 | 0.27 | 1.69 | 0.27 | 0.52 | 0.06 |
| 2018 | 0.29 | 0.85 | -0.61 | 0.85 | -0.61 | 2.80 | 2.29 |
| 2019 | 0.28 | 1.47 | -0.08 | 1.47 | -0.08 | -1.11 | -1.62 |
| 2020 | 0.28 | 1.10 | 0.33 | 1.10 | 0.33 | -1.43 | -1.81 |
| 2021 | 0.24 | 0.35 | -0.92 | 0.35 | -0.92 | 2.35 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 15% of the gross P&L (23% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.15% against 3.07%).
- Against the market: long side 1.53% a year (Sharpe 0.44), short side 1.54% (Sharpe 0.50; positive = its names lagged the market); long share 50%. Raw: long 8.64%, short -5.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.44% | 0.64 | 0.26 |
| mid | 16% | 0.50% | 0.25 | 0.29 |
| high | 37% | 1.13% | 0.55 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMX@2004-01-02 | KMX | -0.217% | -7.1% | 432 |
| DOCU@2018-04-27 | DOCU | 0.196% | 6.4% | 97 |
| RH@2012-11-02 | RH | 0.160% | 5.2% | 369 |
| SNAP@2017-03-02 | SNAP | 0.147% | 4.8% | 180 |
| GCO@2004-01-02 | GCO | -0.146% | -4.7% | 392 |
| FRAN@2011-07-22 | FRAN | -0.144% | -4.7% | 180 |
| HQY@2014-07-31 | HQY | 0.139% | 4.5% | 280 |
| GBX@2004-01-02 | GBX | 0.139% | 4.5% | 394 |
| URI@2004-01-02 | URI | 0.136% | 4.4% | 499 |
| ADBE@2004-01-02 | ADBE | 0.134% | 4.4% | 571 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01760 | 81.1% | -1.4267% | -4.7% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | -0.05176 | 27.1% | -1.4051% | -4.6% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.06058 | 18.8% | 1.1414% | 3.7% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.04010 | 27.9% | 1.1180% | 3.6% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.07822 | 12.2% | 0.9575% | 3.1% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.03356 | 22.2% | -0.7457% | -2.4% |  |
| 2021-07-19 | SLP@2004-03-17 | SLP | -0.13164 | 5.6% | -0.7315% | -2.4% |  |
| 2020-04-17 | GCO@2004-01-02 | GCO | -0.03565 | 20.2% | -0.7210% | -2.4% |  |
| 2021-01-29 | AGYS@2004-01-02 | AGYS | 0.09223 | -7.4% | -0.6825% | -2.2% |  |
| 2017-09-29 | CMTL@2004-01-02 | CMTL | 0.04076 | 16.6% | 0.6759% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.18 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **74,027**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
