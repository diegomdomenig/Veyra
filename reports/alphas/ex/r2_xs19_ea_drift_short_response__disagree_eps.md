# r2_xs19_ea_drift_short_response__disagree_eps

As __disagree with S from eps_sue only.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 19% / 71% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.23 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.03 | -0.02 |
| residual Sharpe after momentum and reversal | 0.23 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.20 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.82 | 2.18 |
| P&L t-stat, gross, unsmoothed | -0.11 | -0.07 |
| Sharpe, gross, best-net half-life | 0.40 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.23** | 0.19 | 0.01 | 0.24 |
| unsmoothed (h0) | -0.03 | -0.21 | 0.22 | 0.06 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.01 | 0.05 | -0.03 | -0.00 | 0.42 | -0.01 | 0.16 | 0.13 | -0.19 | -0.21 | 0.01 | -0.11 | 0.24 | 0.26 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.03 | -3.65% | 3.28% | 26.0% |
| 2 | -0.82 | -0.09 | -2.52% | 1.99% | 15.8% |
| 5 | -0.66 | -0.04 | -1.63% | 1.29% | 10.2% |
| 10 | -0.37 | 0.15 | -0.79% | 0.86% | 6.8% |
| 20 | -0.13 | 0.31 | -0.25% | 0.61% | 4.8% |
| 40 | -0.02 | 0.37 | -0.04% | 0.46% | 3.6% |
| 60 | 0.03 | 0.40 | 0.05% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.12 | 0.11 | 0.09 | 0.13 | 0.11 | 0.13 | 0.15 | 0.13 | 0.10 | 0.10 | 0.11 | 0.09 | 0.07 | 0.05 | 0.03 | 0.05 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.22 | -0.70 | 1.41 | 0.07 | -0.22 | -0.70 |
| 2013 | -0.04 | -1.54 | -2.05 | -1.05 | -2.64 | -1.54 | -2.05 |
| 2014 | 0.10 | 1.18 | 0.67 | -1.10 | -2.66 | 1.18 | 0.67 |
| 2015 | 0.33 | 1.81 | 1.42 | 0.83 | -0.22 | 1.81 | 1.42 |
| 2016 | 0.02 | -0.58 | -0.94 | -1.47 | -2.55 | -0.58 | -0.94 |
| 2017 | 0.40 | 1.11 | 0.72 | 2.65 | 1.54 | 1.11 | 0.72 |
| 2018 | 0.20 | -0.12 | -0.53 | -0.01 | -1.12 | -0.12 | -0.53 |
| 2019 | -0.06 | -0.86 | -1.27 | -1.15 | -2.33 | -0.86 | -1.27 |
| 2020 | -0.18 | 0.00 | -0.27 | -0.50 | -1.23 | 0.00 | -0.27 |
| 2021 | 0.18 | 2.61 | 2.30 | -0.13 | -0.87 | 2.61 | 2.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -7% of the gross P&L (19% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.55% against 0.70%).
- Against the market: long side 1.04% a year (Sharpe 0.82), short side -0.34% (Sharpe -0.27; positive = its names lagged the market); long share 149%. Raw: long 8.92%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.69% | 0.70 | 0.30 |
| mid | 50% | 0.35% | 0.32 | 0.34 |
| high | -48% | -0.34% | -0.33 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RCPT@2013-05-09 |  | 0.095% | 13.5% | 327 |
| NVAX@2004-01-02 | NVAX | -0.091% | -12.9% | 830 |
| SGRY@2015-10-01 | SGRY | 0.086% | 12.2% | 458 |
| EXPI@2018-05-21 | EXPI | 0.072% | 10.2% | 285 |
| VIR@2019-10-11 | VIR | 0.063% | 9.0% | 283 |
| SGY@2004-01-02 | SGY | 0.059% | 8.3% | 834 |
| XBIT@2015-04-15 | XBIT | 0.057% | 8.0% | 199 |
| PAYC@2014-04-15 | PAYC | 0.055% | 7.9% | 1673 |
| MNK@2013-07-01 | MNK | 0.053% | 7.5% | 1273 |
| VEEV@2013-10-16 | VEEV | 0.052% | 7.4% | 1718 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.01180 | 36.8% | 0.4341% | 6.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00551 | 74.3% | 0.4092% | 5.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00421 | -89.9% | 0.3784% | 5.4% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00189 | 193.5% | 0.3660% | 5.2% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00731 | 47.5% | 0.3471% | 4.9% |  |
| 2020-04-08 | SGRY@2015-10-01 | SGRY | 0.00765 | 39.1% | 0.2994% | 4.3% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.00695 | 42.9% | -0.2984% | -4.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00305 | -84.5% | 0.2575% | 3.7% | yes |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00391 | 65.0% | -0.2538% | -3.6% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00389 | 62.5% | -0.2433% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 131% of the gross P&L (22% of the absolute contributions); top 10 names: 406%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.06% against -0.12%).
- Against the market: long side 0.52% a year (Sharpe 0.18), short side -0.64% (Sharpe -0.20; positive = its names lagged the market); long share -444%. Raw: long 8.40%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -562% | 0.66% | 0.32 | 0.29 |
| mid | 1161% | -1.36% | -0.60 | 0.33 |
| high | -499% | 0.59% | 0.30 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | -0.262% | 223.3% | 150 |
| FIZ@2004-01-02 | FIZZ | -0.252% | 214.9% | 150 |
| FRED@2004-01-02 | FRED | 0.247% | -210.2% | 210 |
| SFIX@2017-11-17 | SFIX | -0.215% | 183.1% | 226 |
| JOYG@2004-01-02 | JOY | 0.206% | -175.7% | 401 |
| AXSM@2015-11-19 | AXSM | -0.182% | 155.0% | 90 |
| PAY@2005-04-29 | PAY | -0.181% | 154.5% | 360 |
| FINL@2004-01-02 | FINL | -0.181% | 154.0% | 242 |
| BBBY@2004-01-02 | BBBY | 0.179% | -152.8% | 327 |
| THO@2004-01-02 | THO | 0.164% | -139.7% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.02592 | 72.5% | -1.8802% | 160.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.01366 | 112.2% | -1.5315% | 130.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.01100 | 92.6% | 1.0189% | -86.9% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.04074 | -22.8% | 0.9292% | -79.2% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.02271 | 40.2% | -0.9123% | 77.8% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.03970 | -19.2% | -0.7642% | 65.2% |  |
| 2017-07-03 | FRED@2004-01-02 | FRED | -0.04407 | -15.9% | 0.7018% | -59.8% |  |
| 2021-10-22 | GME@2004-01-02 | GME | 0.10454 | -6.6% | -0.6852% | 58.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00787 | -84.5% | 0.6656% | -56.7% | yes |
| 2017-06-26 | FRED@2004-01-02 | FRED | -0.02810 | 23.0% | -0.6469% | 55.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.06 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **36,066**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
