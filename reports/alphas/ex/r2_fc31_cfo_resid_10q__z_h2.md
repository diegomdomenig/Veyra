# r2_fc31_cfo_resid_10q__z_h2

__h2 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.11** |
| Sharpe, gross, unsmoothed | 2.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.11 / 2.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.14 / 2.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 15% / 7% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 5.56 |
| IC t-stat (Newey-West, 10 lags) | 6.77 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0283 / 7.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.11 | 2.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.11 | 2.02 |
| residual Sharpe after momentum and reversal | 2.11 | 2.03 |
| Sharpe, gross, returns clipped at ±30% | 2.14 | 2.05 |
| rank IC x 100 | 0.72 | 0.65 |
| IC t-stat | 6.77 | 6.47 |
| P&L t-stat, gross, unsmoothed | 5.30 | 5.22 |
| Sharpe, gross, best-net half-life | 0.80 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.11 | **2.11** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 2.11 | 2.11 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.01 | 0.04 | -0.02 | -0.07 | 0.32 | 0.06 | 0.13 | 0.05 | -0.12 | -0.15 | -0.03 | -0.13 | 0.19 | 0.14 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 2.11 | -0.18% | 3.94% | 31.2% |
| 2 | 0.18 | 1.74 | 0.24% | 2.09% | 16.6% |
| 5 | 0.08 | 1.49 | 0.10% | 1.74% | 13.8% |
| 10 | -0.05 | 1.23 | -0.07% | 1.65% | 13.1% |
| 20 | -0.13 | 0.93 | -0.19% | 1.37% | 10.9% |
| 40 | 0.33 | 0.74 | 0.55% | 0.44% | 3.5% |
| 60 | 0.42 | 0.80 | 0.74% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.33 | 0.27 | 0.14 | 0.21 | 0.11 | 0.06 | 0.10 | 0.05 | 0.39 | 0.27 | -0.04 | 0.05 | -0.00 | 0.02 | 0.13 | 0.03 | 0.05 | 0.15 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.47 | -1.98 | 1.47 | -1.98 | 1.06 | 0.65 |
| 2013 | 0.59 | 2.49 | -0.04 | 2.49 | -0.04 | 1.19 | 0.65 |
| 2014 | 0.41 | 2.38 | 0.17 | 2.38 | 0.17 | 0.64 | 0.13 |
| 2015 | 0.87 | 3.33 | 0.92 | 3.33 | 0.92 | 2.30 | 1.88 |
| 2016 | 1.56 | 2.66 | 0.88 | 2.66 | 0.88 | -0.74 | -1.18 |
| 2017 | 1.67 | 3.53 | 1.54 | 3.53 | 1.54 | 1.10 | 0.77 |
| 2018 | 0.98 | 3.42 | 1.10 | 3.42 | 1.10 | 2.72 | 2.34 |
| 2019 | 0.40 | 1.03 | -1.42 | 1.03 | -1.42 | -0.01 | -0.36 |
| 2020 | 0.03 | 0.45 | -1.44 | 0.45 | -1.44 | -1.13 | -1.46 |
| 2021 | 0.37 | 0.76 | -1.23 | 0.76 | -1.23 | 1.80 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.11

- Top 1% of name-days: 10% of the gross P&L (15% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 2.14 (return a year 3.80% against 3.81%).
- Against the market: long side 2.31% a year (Sharpe 1.58), short side 1.50% (Sharpe 1.00; positive = its names lagged the market); long share 61%. Raw: long 2.84%, short 0.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.89% | 1.64 | 0.06 |
| mid | 25% | 0.94% | 0.89 | 0.07 |
| high | 26% | 0.98% | 0.99 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLSK@2020-01-24 | CLSK | -0.125% | -3.3% | 4 |
| OLG@2004-01-02 | BRS | 0.116% | 3.0% | 26 |
| VNDA@2006-04-12 | VNDA | -0.100% | -2.6% | 65 |
| ONE@2010-06-17 | ONE | 0.099% | 2.6% | 6 |
| MXL@2010-03-24 | MXL | 0.081% | 2.1% | 48 |
| PTEN@2004-01-02 | PTEN | 0.081% | 2.1% | 53 |
| ACXM@2004-01-02 | RAMP | -0.073% | -1.9% | 55 |
| CRBP@2015-04-16 | CRBP | 0.068% | 1.8% | 21 |
| VRSN@2004-01-02 | VRSN | 0.067% | 1.8% | 74 |
| DBD@2004-01-02 | DBD | 0.066% | 1.7% | 54 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.03796 | 25.9% | -0.9820% | -2.6% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.03562 | -24.9% | 0.8851% | 2.3% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.05240 | -14.2% | 0.7424% | 2.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00722 | 95.9% | -0.6925% | -1.8% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.03242 | 16.5% | 0.5357% | 1.4% |  |
| 2014-02-21 | OCR@2004-01-02 | OCR | -0.14349 | 3.6% | -0.5115% | -1.3% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.06613 | -7.5% | 0.4945% | 1.3% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.05263 | 9.3% | 0.4873% | 1.3% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.05718 | -8.3% | 0.4771% | 1.3% |  |
| 2015-02-03 | GY@2004-01-02 | GY | 0.10514 | 4.4% | 0.4653% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.10 | 0.59 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **74,573**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
