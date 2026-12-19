# r2_sh76_constraint_x_disagreement__xto

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the pure turnover interaction: the turnover-only product's cross-sectional residual on xr(CI) and DIS (turnover), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -467% / 15% / -68% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.04 |
| residual Sharpe after momentum and reversal | 0.20 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.30 |
| rank IC x 100 | 0.12 | 0.20 |
| IC t-stat | 1.57 | 2.87 |
| P&L t-stat, gross, unsmoothed | -0.18 | -0.10 |
| Sharpe, gross, best-net half-life | 0.23 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.20** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.06 | -0.15 | 0.03 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.36 | 0.19 | -0.06 | -0.39 | -0.03 | -0.04 | 0.14 | 0.16 | -0.07 | 0.01 | 0.16 | 0.06 | -0.01 | 0.32 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.06 | -1.07% | 0.70% | 5.5% |
| 2 | -0.42 | -0.02 | -0.80% | 0.51% | 4.0% |
| 5 | -0.36 | -0.00 | -0.68% | 0.43% | 3.4% |
| 10 | -0.28 | 0.05 | -0.53% | 0.38% | 3.0% |
| 20 | -0.19 | 0.11 | -0.37% | 0.34% | 2.7% |
| 40 | -0.11 | 0.18 | -0.21% | 0.31% | 2.4% |
| 60 | -0.05 | 0.23 | -0.10% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.10 | 0.75 | 1.29 | 0.66 | 1.10 | 0.75 |
| 2013 | -0.13 | -0.49 | -0.86 | -0.20 | -0.93 | -0.49 | -0.86 |
| 2014 | 0.45 | 3.50 | 3.19 | 3.10 | 2.44 | 3.50 | 3.19 |
| 2015 | -0.12 | 1.63 | 1.27 | 1.25 | 0.56 | 1.63 | 1.27 |
| 2016 | -0.22 | -1.18 | -1.49 | -2.30 | -2.86 | -1.18 | -1.49 |
| 2017 | 0.31 | 0.75 | 0.41 | 0.23 | -0.35 | 0.75 | 0.41 |
| 2018 | -0.17 | -0.88 | -1.26 | -1.21 | -1.94 | -0.88 | -1.26 |
| 2019 | -0.06 | -0.25 | -0.58 | -0.20 | -0.81 | -0.25 | -0.58 |
| 2020 | 0.17 | -1.96 | -2.25 | -1.80 | -2.23 | -1.96 | -2.25 |
| 2021 | 0.66 | 0.70 | 0.54 | 0.26 | -0.01 | 0.70 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: -467% of the gross P&L (15% of the absolute contributions); top 10 names: -68%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.64% against 0.45%).
- Against the market: long side 0.19% a year (Sharpe 0.20), short side 0.26% (Sharpe 0.14; positive = its names lagged the market); long share 43%. Raw: long 8.06%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.08% | -0.08 | 0.32 |
| mid | 181% | 0.81% | 0.66 | 0.33 |
| high | -63% | -0.28% | -0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.099% | -22.1% | 2328 |
| TSLA@2010-06-29 | TSLA | -0.097% | -21.7% | 2517 |
| LCC@2005-09-27 | AAL | -0.063% | -14.1% | 2516 |
| GPRO@2014-06-26 | GPRO | 0.058% | 12.8% | 1244 |
| ADPT@2014-06-25 | ADPT | 0.054% | 12.1% | 442 |
| TTD@2016-09-21 | TTD | -0.053% | -11.9% | 1070 |
| STRP@2013-08-01 |  | -0.053% | -11.7% | 565 |
| SPWRA@2008-09-30 | SPWR | -0.050% | -11.1% | 2331 |
| NVAX@2004-01-02 | NVAX | -0.050% | -11.1% | 985 |
| ICPT@2012-10-11 | ICPT | 0.047% | 10.5% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00202 | 199.7% | -0.4042% | -9.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00129 | 281.1% | 0.3634% | 8.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00178 | 168.1% | -0.2993% | -6.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00131 | 171.6% | -0.2241% | -5.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00214 | 87.7% | -0.1874% | -4.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00206 | 87.3% | -0.1796% | -4.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00143 | 124.5% | -0.1781% | -4.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1707% | 3.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00148 | 112.4% | -0.1666% | -3.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00203 | -81.2% | 0.1647% | 3.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 2157% of the gross P&L (15% of the absolute contributions); top 10 names: 425%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against -0.12%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side -0.19% (Sharpe -0.11; positive = its names lagged the market); long share -53%. Raw: long 7.93%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | -0.05% | -0.05 | 0.31 |
| mid | -419% | 0.50% | 0.42 | 0.34 |
| high | 480% | -0.57% | -0.45 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.096% | 80.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.087% | 72.8% | 2328 |
| NVAX@2004-01-02 | NVAX | -0.065% | 54.9% | 985 |
| STRP@2013-08-01 |  | -0.055% | 46.6% | 565 |
| CWEI@2004-01-02 |  | -0.053% | 44.8% | 1340 |
| LCC@2005-09-27 | AAL | -0.053% | 44.4% | 2516 |
| SPWRA@2008-09-30 | SPWR | -0.051% | 42.9% | 2331 |
| GPRO@2014-06-26 | GPRO | 0.051% | -42.9% | 1244 |
| CWH@2016-10-07 | CWH | -0.049% | 41.2% | 1070 |
| TTD@2016-09-21 | TTD | -0.047% | 39.8% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00181 | 199.7% | -0.3623% | 30.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00107 | 281.1% | 0.2998% | -25.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00135 | 168.1% | -0.2276% | 19.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2177% | 18.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00112 | 171.6% | -0.1927% | 16.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00195 | 97.6% | -0.1908% | 16.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00204 | 87.3% | -0.1781% | 15.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00190 | 87.7% | -0.1669% | 14.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00104 | 151.2% | -0.1575% | 13.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00168 | -92.8% | 0.1556% | -13.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.25 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **80,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
