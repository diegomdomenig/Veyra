# r2_pr17_predicted_jump_premium__annual_q12_vs

As __annual_q12_w14, sized by inverse volatility.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.87 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.00 |
| residual Sharpe after momentum and reversal | 1.06 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.94 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 2.60 | 2.93 |
| P&L t-stat, gross, unsmoothed | 3.34 | 2.85 |
| Sharpe, gross, best-net half-life | 0.23 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.06** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 1.11 | 1.06 | 0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | -0.11 | 0.02 | 0.00 | 0.08 | -0.13 | -0.02 | -0.25 | 0.07 | 0.04 | 0.07 | 0.15 | 0.11 | -0.13 | 0.11 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.87 | 1.11 | -1.73% | 2.51% | 20.0% |
| 2 | -1.23 | 0.93 | -1.18% | 1.82% | 14.4% |
| 5 | -1.29 | 0.58 | -1.24% | 1.55% | 12.3% |
| 10 | -1.33 | 0.29 | -1.28% | 1.31% | 10.4% |
| 20 | -1.15 | 0.16 | -1.14% | 1.05% | 8.4% |
| 40 | -0.81 | 0.19 | -0.85% | 0.80% | 6.4% |
| 60 | -0.61 | 0.23 | -0.67% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.19 | 0.16 | 0.12 | 0.01 | -0.10 | -0.16 | -0.18 | -0.19 | -0.17 | -0.23 | -0.24 | -0.25 | -0.30 | -0.31 | -0.28 | -0.26 | -0.23 | -0.24 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 2.70 | -0.68 | 2.70 | -0.68 | -0.68 | -1.62 |
| 2013 | 0.20 | -0.34 | -4.43 | -0.34 | -4.43 | 0.62 | -0.40 |
| 2014 | 0.27 | 0.56 | -3.53 | 0.56 | -3.53 | 0.21 | -0.91 |
| 2015 | 0.52 | 0.87 | -2.39 | 0.87 | -2.39 | 0.64 | -0.29 |
| 2016 | 0.62 | 2.69 | -0.64 | 2.69 | -0.64 | 1.92 | 1.07 |
| 2017 | 0.06 | 1.13 | -2.41 | 1.13 | -2.41 | -0.91 | -1.91 |
| 2018 | 0.06 | 0.11 | -3.01 | 0.11 | -3.01 | -1.10 | -2.04 |
| 2019 | 0.09 | 0.92 | -2.29 | 0.92 | -2.29 | -0.59 | -1.49 |
| 2020 | 0.09 | 2.48 | 0.62 | 2.48 | 0.62 | -0.16 | -0.74 |
| 2021 | -0.04 | -0.51 | -3.18 | -0.51 | -3.18 | 1.98 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 0.93% against 1.03%).
- Against the market: long side 0.97% a year (Sharpe 0.67), short side 0.08% (Sharpe 0.06; positive = its names lagged the market); long share 93%. Raw: long 8.82%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.41% | 0.67 | 0.30 |
| mid | 39% | 0.40% | 0.69 | 0.32 |
| high | 21% | 0.22% | 0.40 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.033% | 3.2% | 1412 |
| RAVN@2004-01-02 |  | -0.026% | -2.5% | 2496 |
| THO@2004-01-02 | THO | 0.025% | 2.4% | 2517 |
| SYNA@2004-01-02 | SYNA | 0.025% | 2.4% | 2517 |
| ATU@2004-01-02 | EPAC | -0.025% | -2.4% | 2517 |
| NVRO@2014-11-06 | NVRO | -0.024% | -2.3% | 1369 |
| ZBRA@2004-01-02 | ZBRA | 0.023% | 2.2% | 2517 |
| ATKR@2016-06-10 | ATKR | 0.023% | 2.2% | 972 |
| LOPE@2008-11-20 | LOPE | 0.022% | 2.2% | 2517 |
| ENR@2004-01-02 | EPC | 0.022% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00124 | 193.5% | 0.2401% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00112 | 171.6% | 0.1928% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1406% | 1.4% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.00297 | 38.3% | 0.1140% | 1.1% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00254 | -42.9% | -0.1089% | -1.1% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00137 | 78.7% | 0.1076% | 1.0% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00258 | 38.8% | 0.1000% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00066 | 146.0% | 0.0961% | 0.9% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.00202 | 47.2% | 0.0952% | 0.9% |  |
| 2018-12-14 | OEH@2004-01-02 | BEL | 0.00235 | 39.8% | 0.0936% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.16 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **6,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
