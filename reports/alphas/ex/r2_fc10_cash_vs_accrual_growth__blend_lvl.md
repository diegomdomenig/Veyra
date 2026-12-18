# r2_fc10_cash_vs_accrual_growth__blend_lvl

Mean of the centred ranks of the main score and the accrual level (__ctrl_acc): the change with the level.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 4.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 4.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.77 |
| residual Sharpe after momentum and reversal | 0.81 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.77 |
| rank IC x 100 | 0.32 | 0.20 |
| IC t-stat | 4.40 | 2.39 |
| P&L t-stat, gross, unsmoothed | 2.91 | 2.51 |
| Sharpe, gross, best-net half-life | 0.70 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.27 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.81** | 0.10 | 0.00 | 0.11 |
| unsmoothed (h0) | 0.90 | 0.81 | 0.10 | 0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.06 | 0.20 | -0.02 | -0.03 | 0.04 | 0.30 | -0.02 | 0.06 | 0.02 | -0.24 | -0.25 | -0.27 | -0.22 | 0.20 | 0.21 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.90 | 0.34% | 0.69% | 5.5% |
| 2 | 0.16 | 0.71 | 0.24% | 0.53% | 4.2% |
| 5 | 0.17 | 0.66 | 0.24% | 0.47% | 3.7% |
| 10 | 0.22 | 0.68 | 0.33% | 0.43% | 3.4% |
| 20 | 0.30 | 0.72 | 0.45% | 0.38% | 3.0% |
| 40 | 0.32 | 0.70 | 0.49% | 0.34% | 2.7% |
| 60 | 0.27 | 0.63 | 0.43% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.25 | 0.23 | 0.22 | 0.22 | 0.20 | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 | 0.17 | 0.18 | 0.18 | 0.18 | 0.19 | 0.18 | 0.17 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.86 | 0.20 | 0.86 | 0.20 | 0.88 | 0.43 |
| 2013 | 0.19 | 1.39 | 0.50 | 1.39 | 0.50 | 0.59 | 0.08 |
| 2014 | 0.44 | 0.89 | 0.16 | 0.89 | 0.16 | 0.30 | -0.14 |
| 2015 | 0.22 | 0.99 | 0.19 | 0.99 | 0.19 | 0.36 | -0.07 |
| 2016 | 0.35 | 1.14 | 0.42 | 1.14 | 0.42 | 0.76 | 0.36 |
| 2017 | 0.52 | 1.48 | 0.72 | 1.48 | 0.72 | 1.55 | 1.15 |
| 2018 | 0.89 | 2.32 | 1.70 | 2.32 | 1.70 | 2.27 | 1.92 |
| 2019 | -0.06 | -0.10 | -0.83 | -0.10 | -0.83 | -0.82 | -1.22 |
| 2020 | -0.10 | -0.81 | -1.27 | -0.81 | -1.27 | -0.60 | -0.89 |
| 2021 | 0.61 | 2.24 | 1.58 | 2.24 | 1.58 | 2.27 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: 5% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.30% against 1.28%).
- Against the market: long side 0.95% a year (Sharpe 0.96), short side 0.35% (Sharpe 0.40; positive = its names lagged the market); long share 73%. Raw: long 8.80%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.32% | 0.42 | 0.33 |
| mid | 43% | 0.55% | 0.68 | 0.33 |
| high | 32% | 0.41% | 0.60 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -3.6% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.042% | 3.3% | 2361 |
| BLUE@2013-06-19 | BLUE | -0.041% | -3.2% | 1858 |
| ADPT@2014-06-25 | ADPT | 0.039% | 3.0% | 414 |
| TTD@2016-09-21 | TTD | -0.037% | -2.9% | 1040 |
| EBIX@2004-01-02 | EBIX | -0.035% | -2.8% | 2351 |
| CLF@2004-01-02 | CLF | -0.034% | -2.7% | 2223 |
| X@2004-01-02 | X | 0.034% | 2.6% | 2517 |
| RUN@2015-08-05 | RUN | -0.033% | -2.6% | 1300 |
| IMGN@2004-01-02 | IMGN | 0.032% | 2.5% | 1297 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00114 | 281.1% | 0.3215% | 2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00158 | 199.7% | -0.3160% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00121 | 171.6% | -0.2082% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00093 | 168.1% | 0.1555% | 1.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00135 | 95.9% | -0.1299% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00072 | 170.8% | -0.1226% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00132 | 91.1% | -0.1200% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1085% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00072 | 151.2% | 0.1084% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00077 | 134.8% | -0.1035% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.39 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **49,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
