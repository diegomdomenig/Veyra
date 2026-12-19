# r2_sh79_flow_in_constrained_names__in_s_cihi

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside the less liquid half's top third of CI (ranked within the half; gated).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 664% / 12% / -108% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.53 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.05 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 6.0% |
| cost-model cost a year | 3.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.37% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | 0.00 |
| residual Sharpe after momentum and reversal | 0.03 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.14 |
| rank IC x 100 | -0.08 | -0.07 |
| IC t-stat | -1.53 | -1.37 |
| P&L t-stat, gross, unsmoothed | 0.18 | 0.01 |
| Sharpe, gross, best-net half-life | -0.13 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.03** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.05 | 0.03 | 0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.09 | 0.04 | -0.02 | -0.06 | -0.04 | -0.04 | -0.01 | 0.08 | 0.03 | 0.02 | 0.02 | 0.03 | -0.04 | 0.02 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.05 | -3.48% | 3.41% | 27.1% |
| 2 | -0.78 | -0.06 | -2.56% | 2.11% | 16.7% |
| 5 | -0.67 | -0.09 | -2.16% | 1.62% | 12.8% |
| 10 | -0.59 | -0.11 | -1.87% | 1.28% | 10.2% |
| 20 | -0.57 | -0.16 | -1.75% | 1.02% | 8.1% |
| 40 | -0.51 | -0.14 | -1.50% | 0.83% | 6.6% |
| 60 | -0.48 | -0.13 | -1.37% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.07 | -0.09 | -0.09 | -0.13 | -0.07 | -0.08 | -0.05 | -0.05 | -0.07 | -0.08 | -0.01 | -0.01 | -0.02 | -0.01 | 0.06 | 0.05 | 0.04 | 0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 2.41 | 1.11 | 2.41 | 1.11 | 1.06 | 0.68 |
| 2013 | -0.12 | -0.43 | -2.04 | -0.43 | -2.04 | 0.29 | -0.08 |
| 2014 | 0.34 | 1.91 | 0.60 | 1.91 | 0.60 | 0.51 | 0.14 |
| 2015 | 0.06 | -0.10 | -1.19 | -0.10 | -1.19 | -1.60 | -1.95 |
| 2016 | -0.37 | -1.25 | -2.45 | -1.25 | -2.45 | 0.40 | -0.01 |
| 2017 | 0.00 | 0.02 | -1.15 | 0.02 | -1.15 | -0.69 | -1.03 |
| 2018 | -0.22 | -0.08 | -1.14 | -0.08 | -1.14 | -0.03 | -0.39 |
| 2019 | -0.21 | -1.83 | -2.79 | -1.83 | -2.79 | -0.61 | -0.92 |
| 2020 | -0.18 | 0.47 | -0.35 | 0.47 | -0.35 | -0.31 | -0.60 |
| 2021 | -0.05 | -0.24 | -1.27 | -0.24 | -1.27 | 0.05 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: 664% of the gross P&L (12% of the absolute contributions); top 10 names: -108%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.64% against 0.18%).
- Against the market: long side -0.58% a year (Sharpe -0.16), short side 0.76% (Sharpe 0.20; positive = its names lagged the market); long share -324%. Raw: long 7.31%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -451% | -0.80% | -0.30 | 0.59 |
| mid | 525% | 0.93% | 0.44 | 0.41 |
| high | 26% | 0.05% | 0.52 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVAC@2016-12-28 | PVAC | 0.193% | 109.3% | 425 |
| AERI@2013-10-25 | AERI | 0.157% | 89.0% | 1526 |
| SYRG@2011-07-27 | SRCI | -0.141% | -79.6% | 705 |
| SNTA@2007-02-06 | MDGL | -0.135% | -76.5% | 1004 |
| ZGNX@2010-11-23 | ZGNX | -0.134% | -76.1% | 1099 |
| MXWL@2004-01-02 | MXWL | -0.125% | -71.0% | 800 |
| ECYT@2011-02-04 | ECYT | -0.121% | -68.5% | 759 |
| ZONA@2004-01-02 | RPRX | 0.119% | 67.2% | 647 |
| FLXN@2014-02-12 |  | -0.117% | -66.5% | 1103 |
| IRWD@2010-02-03 | IRWD | 0.114% | 64.4% | 2109 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00613 | 193.5% | -1.1864% | -67.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00806 | 87.3% | 0.7036% | 39.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00654 | 92.4% | -0.6044% | -34.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00740 | -81.4% | -0.6027% | -34.2% | yes |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00692 | 86.9% | 0.6014% | 34.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00442 | 130.0% | -0.5742% | -32.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00395 | 145.0% | -0.5721% | -32.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00466 | 120.1% | -0.5596% | -31.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00607 | -85.4% | -0.5177% | -29.4% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00299 | 171.6% | -0.5125% | -29.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.07 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **82,049**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
