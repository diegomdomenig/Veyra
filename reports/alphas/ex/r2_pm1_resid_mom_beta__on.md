# r2_pm1_resid_mom_beta__on

T-stat of the overnight-leg residual over 12-1 months.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.32 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -197% / 12% / 98% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.27 |
| residual Sharpe after momentum and reversal | -0.32 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.25 |
| rank IC x 100 | 0.30 | 0.30 |
| IC t-stat | 2.82 | 2.23 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.82 |
| Sharpe, gross, best-net half-life | 0.11 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | 0.04 |
| best-net half-life | 2 | 2 |
| style R² | 0.67 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **-0.32** | 0.40 | 0.04 | 0.58 |
| unsmoothed (h0) | 0.13 | -0.32 | 0.40 | 0.04 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.08 | 0.34 | -0.04 | 0.00 | 0.20 | 0.75 | -0.08 | 0.38 | 0.01 | -0.29 | -0.33 | -0.31 | -0.32 | 0.33 | 0.67 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.13 | -0.70% | 0.75% | 6.0% |
| 2 | -0.18 | 0.11 | -0.43% | 0.45% | 3.6% |
| 5 | -0.18 | 0.08 | -0.43% | 0.37% | 2.9% |
| 10 | -0.21 | 0.04 | -0.49% | 0.32% | 2.6% |
| 20 | -0.25 | -0.01 | -0.57% | 0.30% | 2.3% |
| 40 | -0.29 | -0.05 | -0.65% | 0.28% | 2.2% |
| 60 | -0.30 | -0.07 | -0.67% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.29 | 0.28 | 0.28 | 0.27 | 0.26 | 0.25 | 0.25 | 0.24 | 0.23 | 0.22 | 0.22 | 0.21 | 0.20 | 0.19 | 0.19 | 0.18 | 0.18 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -1.01 | -1.62 | -1.01 | -1.62 | -1.03 | -1.46 |
| 2013 | 0.15 | -0.26 | -0.90 | -0.26 | -0.90 | -0.35 | -0.79 |
| 2014 | 0.28 | 0.19 | -0.38 | 0.19 | -0.38 | 0.11 | -0.29 |
| 2015 | 1.28 | 1.23 | 0.93 | 1.23 | 0.93 | 1.25 | 1.04 |
| 2016 | -0.19 | -2.25 | -2.63 | -2.25 | -2.63 | -2.26 | -2.53 |
| 2017 | 0.67 | 0.13 | -0.40 | 0.13 | -0.40 | 0.08 | -0.28 |
| 2018 | -0.30 | -1.00 | -1.54 | -1.00 | -1.54 | -1.19 | -1.56 |
| 2019 | -0.22 | -0.78 | -1.26 | -0.78 | -1.26 | -0.75 | -1.08 |
| 2020 | 0.68 | 1.49 | 1.14 | 1.49 | 1.14 | 1.57 | 1.33 |
| 2021 | 0.68 | 1.61 | 1.22 | 1.61 | 1.22 | 1.59 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: -197% of the gross P&L (12% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.30% against 0.31%).
- Against the market: long side 0.22% a year (Sharpe 0.17), short side 0.10% (Sharpe 0.09; positive = its names lagged the market); long share 68%. Raw: long 8.08%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -202% | -0.62% | -0.65 | 0.35 |
| mid | 107% | 0.33% | 0.29 | 0.33 |
| high | 195% | 0.60% | 0.52 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.044% | 14.5% | 1590 |
| TDSC@2004-01-02 | DDD | 0.042% | 13.8% | 2434 |
| PENN@2004-01-02 | PENN | 0.040% | 13.2% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.037% | 12.0% | 944 |
| MRNA@2018-12-07 | MRNA | 0.035% | 11.5% | 525 |
| NVDA@2004-01-02 | NVDA | 0.035% | 11.5% | 2517 |
| LCC@2005-09-27 | AAL | 0.033% | 10.9% | 2516 |
| MU@2004-01-02 | MU | 0.033% | 10.8% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.032% | 10.6% | 985 |
| TGH@2007-10-10 | TGH | -0.032% | -10.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00143 | 171.6% | 0.2454% | 8.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00154 | 146.0% | 0.2255% | 7.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1805% | -5.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00072 | 199.7% | 0.1430% | 4.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00109 | 130.0% | -0.1422% | -4.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00161 | 87.3% | 0.1404% | 4.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00165 | -81.2% | -0.1341% | -4.4% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00122 | 103.9% | 0.1265% | 4.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00117 | 108.0% | 0.1263% | 4.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00133 | 91.1% | 0.1210% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.36 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **8,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
