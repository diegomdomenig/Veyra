# r2_fq4_sbc_burden__ewin_style

__style only 50-70 sessions after the last earnings release (names outside at 0).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 166% / 32% / 1% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -2.11 |
| annual return, net of 5 bps | -2.68% |
| daily turnover | 23.0% |
| cost-model cost a year | 12.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.36 |
| residual Sharpe after momentum and reversal | 0.31 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.35 |
| rank IC x 100 | -0.03 | 0.04 |
| IC t-stat | -0.55 | 0.76 |
| P&L t-stat, gross, unsmoothed | 0.87 | 1.03 |
| Sharpe, gross, best-net half-life | 0.08 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.31 |
| best-net half-life | 2 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.31** | -0.06 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.29 | 0.31 | -0.06 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.04 | 0.02 | -0.08 | -0.04 | -0.02 | 0.08 | 0.01 | 0.02 | 0.04 | 0.05 | -0.02 | 0.03 | -0.01 | 0.02 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.29 | -3.55% | 5.45% | 43.3% |
| 2 | -0.46 | 0.08 | -2.68% | 2.90% | 23.0% |
| 5 | -0.99 | -0.43 | -3.27% | 1.61% | 12.8% |
| 10 | -1.42 | -0.86 | -3.01% | 0.94% | 7.5% |
| 20 | -1.44 | -0.98 | -2.61% | 0.59% | 4.7% |
| 40 | -1.36 | -0.98 | -2.33% | 0.41% | 3.2% |
| 60 | -1.31 | -0.96 | -2.21% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.01 | -0.04 | -0.04 | -0.05 | -0.08 | -0.07 | -0.04 | -0.05 | -0.09 | -0.07 | -0.05 | -0.04 | -0.04 | -0.07 | -0.08 | -0.09 | -0.10 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.52 | -0.32 | 0.52 | -0.32 | 0.11 | -0.48 |
| 2013 | 0.13 | -0.45 | -1.29 | -0.45 | -1.29 | 0.19 | -0.42 |
| 2014 | -0.06 | 0.10 | -0.78 | 0.10 | -0.78 | 0.02 | -0.60 |
| 2015 | -0.16 | -0.49 | -1.49 | -0.49 | -1.49 | -1.18 | -1.86 |
| 2016 | 0.06 | 0.49 | -0.35 | 0.49 | -0.35 | 0.50 | -0.04 |
| 2017 | -0.24 | -0.60 | -1.45 | -0.60 | -1.45 | 0.46 | -0.13 |
| 2018 | -0.15 | 1.68 | 1.00 | 1.68 | 1.00 | 0.76 | 0.21 |
| 2019 | -0.27 | -0.63 | -1.37 | -0.63 | -1.37 | -0.73 | -1.29 |
| 2020 | -0.04 | 1.53 | 0.95 | 1.53 | 0.95 | 0.44 | 0.08 |
| 2021 | 0.33 | -0.11 | -0.82 | -0.11 | -0.82 | -0.17 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 166% of the gross P&L (32% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 2.04% against 2.16%).
- Against the market: long side 1.37% a year (Sharpe 0.25), short side 0.77% (Sharpe 0.12; positive = its names lagged the market); long share 64%. Raw: long 9.41%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.04% | 0.01 | 0.30 |
| mid | 132% | 2.84% | 0.58 | 0.31 |
| high | -33% | -0.72% | -0.16 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.907% | -42.0% | 496 |
| CAMP@2004-01-02 | CAMP | -0.555% | -25.7% | 257 |
| PLCE@2004-01-02 | PLCE | 0.524% | 24.3% | 473 |
| MW@2004-01-02 | TLRD | 0.505% | 23.4% | 343 |
| ACN@2004-01-02 | ACN | -0.412% | -19.1% | 509 |
| SGH@2017-05-24 | SGH | -0.352% | -16.3% | 187 |
| SAIC@2013-09-30 | SAIC | 0.341% | 15.8% | 343 |
| RAD@2004-01-02 | RAD | 0.293% | 13.6% | 191 |
| ANF@2004-01-02 | ANF | 0.289% | 13.4% | 454 |
| CPAA@2016-09-15 | SMPL | 0.288% | 13.4% | 76 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-20 | CAG@2004-01-02 | CAG | -0.24503 | -16.5% | 4.0515% | 18.8% |  |
| 2020-03-17 | PLCE@2004-01-02 | PLCE | -0.12079 | -29.1% | 3.5175% | 16.3% |  |
| 2019-12-20 | CAMP@2004-01-02 | CAMP | 0.14118 | -18.4% | -2.6020% | -12.1% |  |
| 2020-03-16 | PLCE@2004-01-02 | PLCE | -0.10234 | -23.6% | 2.4200% | 11.2% |  |
| 2020-09-17 | MLHR@2004-01-02 | MLHR | 0.07201 | 33.5% | 2.4106% | 11.2% |  |
| 2014-12-09 | CONN@2004-01-02 | CONN | 0.05645 | -40.6% | -2.2942% | -10.7% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.07618 | -29.8% | 2.2732% | 10.6% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | 0.05492 | 39.7% | 2.1790% | 10.1% |  |
| 2013-12-18 | JBL@2004-01-02 | JBL | -0.10380 | -20.5% | 2.1318% | 9.9% |  |
| 2015-03-19 | GES@2004-01-02 | GES | -0.13179 | 16.0% | -2.1098% | -9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.09 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **20,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
