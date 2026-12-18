# r2_pm1_resid_mom_beta__on_w126

T-stat of the overnight-leg residual over 6-1 months.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.11 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -120% / 12% / 43% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.44 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.28 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.24 | 0.25 |
| residual Sharpe after momentum and reversal | -0.11 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.27 |
| rank IC x 100 | 0.34 | 0.36 |
| IC t-stat | 3.44 | 2.81 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.78 |
| Sharpe, gross, best-net half-life | 0.21 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.05 |
| best-net half-life | 5 | 20 |
| style R² | 0.62 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **-0.11** | 0.37 | 0.02 | 0.60 |
| unsmoothed (h0) | 0.24 | -0.11 | 0.37 | 0.02 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.09 | 0.24 | -0.02 | -0.00 | 0.11 | 0.75 | -0.06 | 0.31 | 0.13 | -0.28 | -0.30 | -0.28 | -0.26 | 0.25 | 0.62 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.24 | -0.89% | 1.17% | 9.3% |
| 2 | -0.16 | 0.24 | -0.35% | 0.63% | 5.0% |
| 5 | -0.13 | 0.21 | -0.29% | 0.49% | 3.9% |
| 10 | -0.13 | 0.17 | -0.29% | 0.41% | 3.3% |
| 20 | -0.14 | 0.13 | -0.31% | 0.36% | 2.9% |
| 40 | -0.16 | 0.09 | -0.36% | 0.33% | 2.6% |
| 60 | -0.17 | 0.07 | -0.39% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.34 | 0.33 | 0.32 | 0.31 | 0.31 | 0.30 | 0.30 | 0.31 | 0.29 | 0.29 | 0.27 | 0.26 | 0.26 | 0.25 | 0.26 | 0.24 | 0.25 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.64 | -1.56 | -0.64 | -1.56 | -0.72 | -1.21 |
| 2013 | 0.34 | 0.22 | -0.73 | 0.22 | -0.73 | 0.13 | -0.37 |
| 2014 | 0.27 | -0.27 | -1.09 | -0.27 | -1.09 | -0.62 | -1.07 |
| 2015 | 1.12 | 1.23 | 0.74 | 1.23 | 0.74 | 1.08 | 0.82 |
| 2016 | -0.12 | -1.96 | -2.60 | -1.96 | -2.60 | -1.93 | -2.26 |
| 2017 | 0.61 | 0.72 | -0.03 | 0.72 | -0.03 | 0.59 | 0.20 |
| 2018 | -0.24 | -0.90 | -1.68 | -0.90 | -1.68 | -1.01 | -1.42 |
| 2019 | -0.26 | -1.43 | -2.12 | -1.43 | -2.12 | -1.13 | -1.49 |
| 2020 | 0.74 | 1.71 | 1.21 | 1.71 | 1.21 | 1.77 | 1.50 |
| 2021 | 0.84 | 1.94 | 1.29 | 1.94 | 1.29 | 1.94 | 1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: -120% of the gross P&L (12% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.51% against 0.53%).
- Against the market: long side 0.42% a year (Sharpe 0.36), short side 0.12% (Sharpe 0.11; positive = its names lagged the market); long share 77%. Raw: long 8.28%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.06% | -0.06 | 0.35 |
| mid | 30% | 0.16% | 0.14 | 0.33 |
| high | 80% | 0.42% | 0.39 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.052% | -9.8% | 1951 |
| RUBI@2014-04-02 | MGNI | 0.042% | 7.9% | 944 |
| NVDA@2004-01-02 | NVDA | 0.034% | 6.5% | 2517 |
| TDSC@2004-01-02 | DDD | 0.031% | 5.9% | 2434 |
| BCEI@2011-12-15 |  | 0.030% | 5.7% | 1590 |
| PENN@2004-01-02 | PENN | 0.030% | 5.7% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.029% | 5.4% | 442 |
| LCC@2005-09-27 | AAL | 0.028% | 5.3% | 2516 |
| NVAX@2004-01-02 | NVAX | 0.027% | 5.1% | 985 |
| TSLA@2010-06-29 | TSLA | 0.027% | 5.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00101 | 295.4% | -0.2985% | -5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1703% | -3.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00076 | 199.7% | 0.1527% | 2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1390% | 2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00089 | 146.0% | 0.1297% | 2.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00155 | -81.2% | -0.1256% | -2.4% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1239% | 2.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00085 | 140.1% | 0.1187% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00091 | 130.0% | -0.1179% | -2.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00098 | 108.0% | 0.1055% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.35 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **8,108**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
