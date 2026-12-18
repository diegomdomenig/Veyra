# r2_ps56_rev_gate_ac_lag__neg

PS56 main, the fade side only (rho < 0; zero elsewhere).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.54 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.96 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 103% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 43% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.15 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -2.01 |
| annual return, net of 5 bps | -1.82% |
| daily turnover | 18.4% |
| cost-model cost a year | 7.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.45% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.70 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.66 | 0.30 |
| residual Sharpe after momentum and reversal | 0.54 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.73 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 0.67 | 0.35 |
| P&L t-stat, gross, unsmoothed | 1.90 | 0.97 |
| Sharpe, gross, best-net half-life | 0.23 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.92 | **0.54** | -0.04 | 0.60 | 0.71 |
| unsmoothed (h0) | 0.66 | 0.29 | 0.00 | 0.29 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.28 | -0.05 | -0.08 | 0.06 | 0.16 | -0.70 | -0.33 | -0.29 | -0.29 | 0.30 | 0.36 | 0.24 | 0.26 | -0.19 | 0.71 | -1.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.75 | 0.66 | -13.81% | 14.92% | 118.4% |
| 2 | -3.15 | 0.92 | -8.44% | 10.66% | 84.6% |
| 5 | -1.84 | 0.90 | -5.16% | 7.42% | 58.9% |
| 10 | -1.13 | 0.84 | -3.24% | 5.40% | 42.8% |
| 20 | -0.76 | 0.62 | -2.26% | 3.86% | 30.6% |
| 40 | -0.58 | 0.37 | -1.85% | 2.77% | 22.0% |
| 60 | -0.55 | 0.23 | -1.82% | 2.32% | 18.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.03 | 0.06 | -0.17 | -0.16 | -0.03 | -0.03 | -0.03 | -0.13 | -0.09 | 0.09 | 0.07 | 0.08 | -0.07 | -0.09 | 0.01 | -0.04 | -0.02 | 0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 3.35 | -4.04 | 2.86 | -9.41 | 2.02 | 0.93 |
| 2013 | 0.21 | 2.21 | -6.03 | 1.98 | -12.20 | 0.41 | -0.83 |
| 2014 | -0.17 | 0.10 | -6.21 | -1.12 | -12.98 | -0.12 | -1.28 |
| 2015 | 0.11 | 0.96 | -4.41 | 0.50 | -8.70 | -1.02 | -1.71 |
| 2016 | -0.03 | -0.02 | -5.47 | 0.98 | -7.76 | 1.22 | 0.12 |
| 2017 | 0.01 | -0.14 | -7.13 | 0.30 | -11.02 | -0.34 | -1.35 |
| 2018 | 0.35 | 1.72 | -3.99 | 2.22 | -7.96 | -0.49 | -1.42 |
| 2019 | -0.53 | -1.08 | -6.75 | -1.67 | -12.20 | 0.77 | -0.09 |
| 2020 | 0.43 | 2.25 | 0.35 | 1.44 | -2.16 | 0.20 | -0.21 |
| 2021 | -0.23 | 0.22 | -2.82 | -0.21 | -5.77 | 0.39 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.92

- Top 1% of name-days: 103% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.51% against 2.48%).
- Against the market: long side 1.52% a year (Sharpe 1.02), short side 0.96% (Sharpe 0.69; positive = its names lagged the market); long share 61%. Raw: long 9.39%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.76% | 0.66 | 0.33 |
| mid | 36% | 0.88% | 0.77 | 0.33 |
| high | 34% | 0.84% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.039% | 1.6% | 1740 |
| CVNA@2017-04-28 | CVNA | 0.036% | 1.5% | 903 |
| CNCE@2014-02-13 | CNCE | 0.034% | 1.4% | 629 |
| GME@2004-01-02 | GME | -0.034% | -1.4% | 2285 |
| VRX@2004-01-02 | BHC | 0.033% | 1.3% | 2517 |
| LCI@2004-01-02 | LCI | 0.032% | 1.3% | 1639 |
| CAKE@2004-01-02 | CAKE | 0.032% | 1.3% | 2517 |
| FOLD@2007-05-31 | FOLD | 0.031% | 1.2% | 1783 |
| EHTH@2006-10-13 | EHTH | -0.031% | -1.2% | 1824 |
| HOLI@2008-08-01 | HOLI | 0.030% | 1.2% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00127 | 145.0% | 0.1835% | 0.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00194 | 92.5% | 0.1797% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 130.4% | 0.1475% | 0.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00149 | 86.9% | 0.1299% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00109 | 112.4% | -0.1229% | -0.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00188 | 65.5% | -0.1229% | -0.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00146 | 82.2% | 0.1201% | 0.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00157 | 76.2% | 0.1193% | 0.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00210 | -54.7% | -0.1152% | -0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00087 | 130.0% | -0.1129% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.37% against 1.35%).
- Against the market: long side 0.71% a year (Sharpe 0.63), short side 0.64% (Sharpe 0.60; positive = its names lagged the market); long share 53%. Raw: long 8.60%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.61% | 0.64 | 0.33 |
| mid | 31% | 0.42% | 0.44 | 0.33 |
| high | 24% | 0.32% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.044% | -3.2% | 2285 |
| LCI@2004-01-02 | LCI | 0.038% | 2.8% | 1639 |
| CVNA@2017-04-28 | CVNA | 0.035% | 2.6% | 903 |
| STMP@2004-01-02 |  | -0.029% | -2.2% | 2458 |
| WDAY@2012-10-12 | WDAY | 0.028% | 2.1% | 2078 |
| HTI@2004-11-01 | HALO | -0.028% | -2.1% | 2517 |
| FOLD@2007-05-31 | FOLD | 0.027% | 2.0% | 1783 |
| SLCA@2012-02-01 | SLCA | 0.027% | 2.0% | 1740 |
| VRX@2004-01-02 | BHC | 0.027% | 2.0% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.027% | 2.0% | 1702 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2294% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00112 | 145.0% | 0.1628% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1628% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1429% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00102 | 130.0% | -0.1320% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00108 | 121.7% | 0.1315% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00101 | 120.1% | -0.1215% | -0.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00156 | 76.2% | 0.1191% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00065 | 170.8% | -0.1103% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00082 | 130.4% | 0.1065% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **65,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
