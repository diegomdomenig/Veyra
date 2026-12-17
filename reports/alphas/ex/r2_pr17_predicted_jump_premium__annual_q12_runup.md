# r2_pr17_predicted_jump_premium__annual_q12_runup

As __annual_q12_w14 with window -14..-1: the run-up only.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.81 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.75 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 109% / 14% / 20% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.04 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.81 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.58 | 0.57 |
| residual Sharpe after momentum and reversal | 0.81 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.70 |
| rank IC x 100 | 0.22 | 0.24 |
| IC t-stat | 2.05 | 2.37 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.67 |
| Sharpe, gross, best-net half-life | 0.44 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.81** | -0.00 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.58 | 0.54 | -0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | -0.13 | 0.03 | 0.00 | 0.08 | -0.17 | -0.00 | -0.32 | 0.09 | 0.07 | 0.11 | 0.21 | 0.09 | -0.16 | 0.17 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.58 | -2.31% | 2.76% | 21.9% |
| 2 | -1.04 | 0.87 | -1.27% | 2.08% | 16.5% |
| 5 | -0.92 | 0.68 | -1.13% | 1.72% | 13.7% |
| 10 | -0.92 | 0.41 | -1.15% | 1.41% | 11.2% |
| 20 | -0.74 | 0.30 | -0.96% | 1.11% | 8.8% |
| 40 | -0.38 | 0.37 | -0.54% | 0.82% | 6.5% |
| 60 | -0.16 | 0.44 | -0.25% | 0.67% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.19 | 0.14 | 0.15 | 0.11 | 0.09 | -0.00 | -0.07 | -0.03 | -0.15 | -0.22 | -0.27 | -0.23 | -0.23 | -0.24 | -0.26 | -0.27 | -0.18 | -0.16 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 1.86 | -0.26 | 1.46 | -1.41 | -0.07 | -0.64 |
| 2013 | 0.03 | -0.87 | -3.58 | -0.48 | -3.94 | 1.01 | 0.19 |
| 2014 | 0.38 | 0.27 | -2.11 | -0.60 | -3.51 | 0.39 | -0.39 |
| 2015 | 0.46 | 0.90 | -1.21 | 0.70 | -2.10 | 0.33 | -0.29 |
| 2016 | 0.48 | 2.10 | -0.04 | 1.05 | -1.65 | 2.23 | 1.68 |
| 2017 | -0.01 | 0.83 | -1.27 | 0.64 | -2.12 | -0.80 | -1.50 |
| 2018 | -0.24 | -0.37 | -2.53 | -0.74 | -3.58 | -0.83 | -1.57 |
| 2019 | 0.07 | 0.89 | -1.16 | 1.14 | -1.44 | -0.80 | -1.50 |
| 2020 | 0.21 | 2.23 | 1.00 | 1.82 | 0.21 | -0.14 | -0.65 |
| 2021 | 0.37 | -0.11 | -1.73 | -0.14 | -2.37 | 2.15 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 109% of the gross P&L (14% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 0.86% against 1.06%).
- Against the market: long side 1.08% a year (Sharpe 0.97), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.90%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.51% | 0.61 | 0.32 |
| mid | 38% | 0.40% | 0.53 | 0.33 |
| high | 14% | 0.14% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.048% | -4.5% | 2420 |
| ITCI@2014-01-31 | ITCI | 0.046% | 4.3% | 1412 |
| AVII@2004-01-02 | SRPT | 0.045% | 4.3% | 2328 |
| PLAY@2014-10-10 | PLAY | 0.039% | 3.7% | 1391 |
| AL@2011-04-19 | AL | 0.033% | 3.1% | 2271 |
| CIR@2004-01-02 | CIR | 0.032% | 3.1% | 2454 |
| SYNA@2004-01-02 | SYNA | 0.032% | 3.0% | 2517 |
| HA@2004-01-02 | HA | 0.032% | 3.0% | 2370 |
| NFLX@2004-01-02 | NFLX | 0.031% | 3.0% | 2517 |
| OPK@2007-06-13 | OPK | -0.030% | -2.9% | 1301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00213 | 193.5% | 0.4122% | 3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00277 | 146.0% | 0.4045% | 3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00154 | 199.7% | 0.3078% | 2.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00131 | 229.0% | 0.3001% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00134 | 171.6% | 0.2299% | 2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 230.9% | 0.2212% | 2.1% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00258 | 78.7% | 0.2034% | 1.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00248 | 76.6% | 0.1896% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00145 | 112.2% | 0.1627% | 1.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00193 | -82.8% | -0.1597% | -1.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 123% of the gross P&L (14% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.55% against 0.70%).
- Against the market: long side 0.90% a year (Sharpe 0.77), short side -0.19% (Sharpe -0.28; positive = its names lagged the market); long share 127%. Raw: long 8.74%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.34% | 0.40 | 0.31 |
| mid | 30% | 0.21% | 0.27 | 0.33 |
| high | 22% | 0.15% | 0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.061% | 8.8% | 1412 |
| TDSC@2004-01-02 | DDD | -0.049% | -7.0% | 2420 |
| AVII@2004-01-02 | SRPT | 0.049% | 6.9% | 2328 |
| AL@2011-04-19 | AL | 0.047% | 6.6% | 2271 |
| RRGB@2004-01-02 | RRGB | -0.037% | -5.2% | 2517 |
| SYNA@2004-01-02 | SYNA | 0.035% | 5.0% | 2517 |
| CIR@2004-01-02 | CIR | 0.035% | 4.9% | 2454 |
| MW@2004-01-02 | TLRD | 0.033% | 4.8% | 1948 |
| HA@2004-01-02 | HA | 0.032% | 4.6% | 2370 |
| ADNT@2016-10-31 | ADNT | 0.032% | 4.6% | 865 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00266 | 193.5% | 0.5156% | 7.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00266 | 146.0% | 0.3879% | 5.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00163 | 229.0% | 0.3728% | 5.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 230.9% | 0.3376% | 4.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00128 | 199.7% | 0.2554% | 3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00137 | 171.6% | 0.2351% | 3.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00250 | 86.9% | 0.2170% | 3.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00264 | 76.6% | 0.2018% | 2.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00138 | 124.5% | -0.1719% | -2.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00149 | 112.2% | 0.1666% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.18 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **4,118**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
