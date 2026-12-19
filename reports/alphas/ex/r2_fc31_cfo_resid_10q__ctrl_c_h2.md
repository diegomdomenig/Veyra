# r2_fc31_cfo_resid_10q__ctrl_c_h2

Control on the __h2 book: c = SUR(cfo_q / A1) itself, DECAY 2.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.09** |
| Sharpe, gross, unsmoothed | 2.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.09 / 2.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.11 / 2.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 5.96 |
| IC t-stat (Newey-West, 10 lags) | 6.86 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0321 / 8.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.09 | 2.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.09 | 2.00 |
| residual Sharpe after momentum and reversal | 2.09 | 2.02 |
| Sharpe, gross, returns clipped at ±30% | 2.11 | 2.02 |
| rank IC x 100 | 0.84 | 0.77 |
| IC t-stat | 6.86 | 6.54 |
| P&L t-stat, gross, unsmoothed | 5.16 | 5.05 |
| Sharpe, gross, best-net half-life | 0.61 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.09 | **2.09** | 0.05 | -0.02 | 0.02 |
| unsmoothed (h0) | 2.09 | 2.09 | 0.05 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.07 | 0.02 | -0.01 | -0.03 | 0.43 | 0.04 | 0.22 | 0.06 | -0.19 | -0.21 | -0.06 | -0.18 | 0.27 | 0.24 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 2.09 | -0.25% | 3.74% | 29.7% |
| 2 | 0.05 | 1.62 | 0.07% | 2.06% | 16.3% |
| 5 | -0.12 | 1.29 | -0.15% | 1.72% | 13.6% |
| 10 | -0.20 | 1.08 | -0.27% | 1.63% | 12.9% |
| 20 | -0.32 | 0.73 | -0.48% | 1.36% | 10.8% |
| 40 | 0.15 | 0.55 | 0.25% | 0.44% | 3.5% |
| 60 | 0.23 | 0.61 | 0.41% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.39 | 0.25 | 0.19 | 0.28 | 0.13 | 0.13 | 0.10 | 0.07 | 0.30 | 0.24 | 0.02 | 0.06 | 0.05 | 0.07 | 0.18 | 0.11 | 0.06 | 0.04 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.79 | -2.15 | 0.79 | -2.15 | 0.98 | 0.51 |
| 2013 | 0.59 | 2.64 | -0.12 | 2.64 | -0.12 | 1.11 | 0.58 |
| 2014 | 0.66 | 2.11 | -0.25 | 2.11 | -0.25 | 0.40 | -0.13 |
| 2015 | 0.92 | 3.83 | 1.45 | 3.83 | 1.45 | 2.37 | 1.99 |
| 2016 | 1.60 | 2.97 | 1.27 | 2.97 | 1.27 | -1.32 | -1.72 |
| 2017 | 2.07 | 4.37 | 2.41 | 4.37 | 2.41 | 0.73 | 0.40 |
| 2018 | 1.26 | 2.89 | 0.21 | 2.89 | 0.21 | 2.22 | 1.85 |
| 2019 | 0.56 | 0.81 | -1.75 | 0.81 | -1.75 | -0.17 | -0.52 |
| 2020 | 0.40 | 0.16 | -1.55 | 0.16 | -1.55 | -0.98 | -1.30 |
| 2021 | 0.04 | 0.82 | -1.24 | 0.82 | -1.24 | 1.58 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.09

- Top 1% of name-days: 13% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 2.11 (return a year 3.50% against 3.55%).
- Against the market: long side 2.23% a year (Sharpe 1.60), short side 1.33% (Sharpe 0.99; positive = its names lagged the market); long share 63%. Raw: long 2.75%, short 0.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.72% | 1.61 | 0.06 |
| mid | 25% | 0.88% | 0.91 | 0.07 |
| high | 27% | 0.96% | 1.09 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLSK@2020-01-24 | CLSK | -0.099% | -2.8% | 4 |
| OLG@2004-01-02 | BRS | 0.094% | 2.7% | 26 |
| ENTA@2013-03-21 | ENTA | 0.078% | 2.2% | 38 |
| VNDA@2006-04-12 | VNDA | -0.073% | -2.1% | 65 |
| CRBP@2015-04-16 | CRBP | 0.065% | 1.8% | 21 |
| MXL@2010-03-24 | MXL | 0.059% | 1.7% | 48 |
| BIIB@2004-01-02 | BIIB | 0.059% | 1.7% | 46 |
| DBD@2004-01-02 | DBD | 0.059% | 1.7% | 54 |
| OYOG@2004-01-02 | GEOS | 0.053% | 1.5% | 22 |
| AMCC@2004-01-02 | AMCC | -0.052% | -1.5% | 19 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.03307 | 25.9% | -0.8554% | -2.4% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.04364 | -14.2% | 0.6184% | 1.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00571 | 95.9% | -0.5473% | -1.5% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.01027 | 51.3% | 0.5267% | 1.5% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02428 | -18.3% | -0.4455% | -1.3% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.05592 | -7.5% | 0.4181% | 1.2% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.04375 | 9.3% | 0.4051% | 1.1% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.02391 | 16.5% | 0.3950% | 1.1% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.01566 | -24.9% | 0.3891% | 1.1% |  |
| 2015-02-03 | GY@2004-01-02 | GY | 0.08508 | 4.4% | 0.3765% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.26 | 0.61 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **74,867**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
