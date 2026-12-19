# r2_an14_rc_valuation_vs_fundamental__muted_nov_h42

As muted_nov, DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 12% / -14% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 3.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.52% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.77 |
| residual Sharpe after momentum and reversal | 0.60 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.92 |
| rank IC x 100 | 0.10 | 0.16 |
| IC t-stat | 2.16 | 3.28 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.76 |
| Sharpe, gross, best-net half-life | 0.68 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.60** | 0.09 | 0.14 | 0.06 |
| unsmoothed (h0) | 0.78 | 0.60 | 0.09 | 0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.16 | 0.06 | 0.04 | 0.02 | 0.01 | 0.19 | -0.19 | 0.05 | -0.07 | -0.16 | -0.01 | -0.06 | 0.01 | 0.06 | 0.14 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.78 | 0.15% | 1.79% | 14.2% |
| 2 | 0.05 | 0.62 | 0.12% | 1.24% | 9.9% |
| 5 | 0.09 | 0.60 | 0.23% | 1.00% | 7.9% |
| 10 | 0.14 | 0.60 | 0.32% | 0.80% | 6.3% |
| 20 | 0.18 | 0.60 | 0.37% | 0.62% | 4.9% |
| 40 | 0.24 | 0.63 | 0.46% | 0.48% | 3.8% |
| 60 | 0.31 | 0.68 | 0.57% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.06 | 0.04 | 0.04 | 0.04 | 0.04 | 0.02 | 0.05 | 0.03 | 0.03 | 0.04 | 0.02 | 0.04 | 0.03 | 0.04 | 0.03 | 0.02 | 0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.84 | 0.06 | 0.84 | 0.06 | 0.61 | 0.32 |
| 2013 | 0.22 | 2.06 | 0.99 | 2.06 | 0.99 | 1.01 | 0.51 |
| 2014 | 0.09 | 0.04 | -0.80 | 0.04 | -0.80 | 0.97 | 0.55 |
| 2015 | 0.23 | 2.33 | 1.47 | 2.33 | 1.47 | 1.26 | 0.82 |
| 2016 | -0.08 | -0.58 | -1.34 | -0.58 | -1.34 | -1.24 | -1.64 |
| 2017 | 0.12 | 1.12 | 0.28 | 1.12 | 0.28 | 1.14 | 0.71 |
| 2018 | -0.01 | 1.23 | 0.43 | 1.23 | 0.43 | 0.80 | 0.36 |
| 2019 | 0.19 | 0.40 | -0.42 | 0.40 | -0.42 | 1.57 | 1.12 |
| 2020 | 0.08 | 0.47 | -0.04 | 0.47 | -0.04 | -0.55 | -0.83 |
| 2021 | 0.12 | 0.82 | 0.27 | 0.82 | 0.27 | 2.10 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: -7% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.52% against 2.19%).
- Against the market: long side 1.01% a year (Sharpe 0.43), short side 1.16% (Sharpe 0.46; positive = its names lagged the market); long share 47%. Raw: long 8.89%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.66% | 0.65 | 0.11 |
| mid | 42% | 0.91% | 0.58 | 0.28 |
| high | 28% | 0.62% | 0.29 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.176% | -8.0% | 1049 |
| AVII@2004-01-02 | SRPT | -0.116% | -5.3% | 380 |
| X@2004-01-02 | X | -0.112% | -5.1% | 1116 |
| TLRY@2018-07-19 | TLRY | 0.110% | 5.0% | 207 |
| PLAY@2014-10-10 | PLAY | -0.107% | -4.9% | 209 |
| RIMM@2004-01-02 | BB | 0.106% | 4.9% | 914 |
| SPWRA@2008-09-30 | SPWR | 0.105% | 4.8% | 729 |
| GG@2004-01-02 | GG | -0.104% | -4.7% | 744 |
| OXY@2004-01-02 | OXY | -0.098% | -4.5% | 1467 |
| SPR@2006-11-21 | SPR | 0.094% | 4.3% | 844 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00585 | 199.7% | -1.1682% | -5.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00654 | 95.2% | -0.6227% | -2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00435 | 130.4% | -0.5679% | -2.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00725 | 76.6% | -0.5556% | -2.5% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01393 | 35.4% | -0.4934% | -2.3% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00901 | -53.9% | -0.4855% | -2.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00542 | 85.8% | -0.4654% | -2.1% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00974 | -46.1% | -0.4495% | -2.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00515 | -87.3% | 0.4493% | 2.1% | yes |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00914 | 48.9% | -0.4474% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.20 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **90,197**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
