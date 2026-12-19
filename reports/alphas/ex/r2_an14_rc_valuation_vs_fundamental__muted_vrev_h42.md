# r2_an14_rc_valuation_vs_fundamental__muted_vrev_h42

As muted_vrev, DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 4.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.51% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.84 |
| residual Sharpe after momentum and reversal | 0.69 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.96 |
| rank IC x 100 | 0.13 | 0.17 |
| IC t-stat | 2.95 | 3.70 |
| P&L t-stat, gross, unsmoothed | 3.10 | 2.99 |
| Sharpe, gross, best-net half-life | 0.54 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.69** | 0.13 | 0.11 | 0.07 |
| unsmoothed (h0) | 0.87 | 0.69 | 0.13 | 0.11 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.09 | 0.08 | 0.05 | 0.01 | 0.01 | 0.29 | -0.18 | 0.12 | -0.02 | -0.21 | -0.07 | -0.10 | -0.04 | 0.11 | 0.16 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.87 | 0.27% | 1.79% | 14.2% |
| 2 | 0.06 | 0.65 | 0.14% | 1.24% | 9.9% |
| 5 | 0.06 | 0.58 | 0.15% | 0.99% | 7.9% |
| 10 | 0.07 | 0.54 | 0.16% | 0.80% | 6.3% |
| 20 | 0.06 | 0.49 | 0.12% | 0.62% | 4.9% |
| 40 | 0.10 | 0.49 | 0.19% | 0.48% | 3.8% |
| 60 | 0.18 | 0.54 | 0.33% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.10 | 0.09 | 0.08 | 0.05 | 0.06 | 0.07 | 0.03 | 0.05 | 0.03 | 0.03 | 0.02 | 0.03 | 0.02 | 0.04 | 0.04 | 0.03 | 0.02 | 0.03 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.66 | -0.11 | 0.66 | -0.11 | 0.43 | 0.15 |
| 2013 | 0.26 | 2.49 | 1.37 | 2.49 | 1.37 | 0.99 | 0.48 |
| 2014 | 0.12 | 0.64 | -0.28 | 0.64 | -0.28 | 0.62 | 0.19 |
| 2015 | 0.32 | 2.56 | 1.67 | 2.56 | 1.67 | 1.37 | 0.91 |
| 2016 | -0.17 | -0.59 | -1.41 | -0.59 | -1.41 | -1.41 | -1.81 |
| 2017 | 0.14 | 0.88 | 0.07 | 0.88 | 0.07 | 0.96 | 0.52 |
| 2018 | 0.02 | 1.22 | 0.40 | 1.22 | 0.40 | 0.83 | 0.38 |
| 2019 | 0.19 | 0.25 | -0.59 | 0.25 | -0.59 | 1.08 | 0.66 |
| 2020 | 0.23 | 0.89 | 0.36 | 0.89 | 0.36 | -0.25 | -0.53 |
| 2021 | 0.11 | 0.57 | -0.04 | 0.57 | -0.04 | 1.67 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.59% against 2.31%).
- Against the market: long side 0.85% a year (Sharpe 0.38), short side 1.44% (Sharpe 0.58; positive = its names lagged the market); long share 37%. Raw: long 8.73%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.75% | 0.76 | 0.11 |
| mid | 31% | 0.71% | 0.45 | 0.28 |
| high | 37% | 0.85% | 0.41 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.157% | -6.8% | 1125 |
| AVII@2004-01-02 | SRPT | -0.127% | -5.5% | 380 |
| GG@2004-01-02 | GG | -0.109% | -4.7% | 838 |
| SPWRA@2008-09-30 | SPWR | 0.107% | 4.6% | 701 |
| X@2004-01-02 | X | -0.101% | -4.4% | 1147 |
| PLAY@2014-10-10 | PLAY | -0.099% | -4.3% | 210 |
| RIMM@2004-01-02 | BB | 0.098% | 4.3% | 959 |
| TLRY@2018-07-19 | TLRY | 0.097% | 4.2% | 208 |
| TDSC@2004-01-02 | DDD | 0.090% | 3.9% | 664 |
| SPR@2006-11-21 | SPR | 0.089% | 3.8% | 844 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00650 | 199.7% | -1.2985% | -5.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00395 | 130.4% | -0.5149% | -2.2% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01381 | 35.4% | -0.4891% | -2.1% |  |
| 2017-05-01 | OCN@2004-01-02 | OCN | -0.01320 | 35.4% | -0.4671% | -2.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00601 | 76.6% | -0.4602% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00467 | 95.2% | -0.4449% | -1.9% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00790 | -53.9% | -0.4255% | -1.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00489 | 85.8% | -0.4200% | -1.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00459 | -87.3% | 0.4007% | 1.7% | yes |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00864 | -46.1% | -0.3988% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.22 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **90,393**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
