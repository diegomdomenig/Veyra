# r2_sh79_flow_in_constrained_names__dsv_in_cihi

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(Z_63(dsv)) inside CI's top third only (gated; the market-maker clause: does removing facilitation restore the flow's information where shorting is hard?).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.10 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 335% / 18% / 179% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -2.05 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.39 | -0.35 |
| residual Sharpe after momentum and reversal | -0.10 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.13 |
| rank IC x 100 | -0.10 | -0.05 |
| IC t-stat | -2.05 | -1.08 |
| P&L t-stat, gross, unsmoothed | -1.29 | -1.13 |
| Sharpe, gross, best-net half-life | -0.12 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.12 | **-0.10** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.39 | -0.30 | -0.03 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | -0.14 | 0.04 | 0.02 | -0.14 | -0.05 | -0.03 | -0.05 | 0.06 | 0.02 | 0.06 | 0.02 | 0.06 | -0.07 | 0.05 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | -0.39 | -4.34% | 3.24% | 25.8% |
| 2 | -1.46 | -0.40 | -3.13% | 2.01% | 16.0% |
| 5 | -1.18 | -0.34 | -2.52% | 1.54% | 12.2% |
| 10 | -0.99 | -0.30 | -2.10% | 1.22% | 9.6% |
| 20 | -0.88 | -0.30 | -1.82% | 0.95% | 7.6% |
| 40 | -0.72 | -0.21 | -1.41% | 0.75% | 5.9% |
| 60 | -0.59 | -0.12 | -1.13% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.08 | -0.07 | -0.04 | -0.04 | -0.02 | -0.01 | -0.02 | 0.03 | 0.02 | -0.02 | 0.00 | -0.04 | -0.03 | -0.00 | 0.04 | 0.06 | 0.08 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -0.22 | -0.80 | 0.20 | -1.86 | -0.22 | -0.80 |
| 2013 | 0.12 | -0.26 | -0.84 | 0.67 | -1.56 | -0.26 | -0.84 |
| 2014 | 0.23 | 1.68 | 1.19 | 2.03 | -0.04 | 1.68 | 1.19 |
| 2015 | 0.19 | -0.58 | -1.20 | 0.22 | -1.51 | -0.58 | -1.20 |
| 2016 | -0.17 | 0.07 | -0.45 | -1.24 | -3.02 | 0.07 | -0.45 |
| 2017 | -0.17 | -0.38 | -0.95 | -0.36 | -2.09 | -0.38 | -0.95 |
| 2018 | -0.34 | -1.11 | -1.66 | -0.73 | -2.33 | -1.11 | -1.66 |
| 2019 | -0.25 | 0.08 | -0.37 | -2.26 | -3.70 | 0.08 | -0.37 |
| 2020 | -0.16 | -0.22 | -0.58 | 0.15 | -0.99 | -0.22 | -0.58 |
| 2021 | -0.15 | -0.38 | -0.75 | -1.85 | -3.25 | -0.38 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.12

- Top 1% of name-days: 335% of the gross P&L (18% of the absolute contributions); top 10 names: 179%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.10% against -0.22%).
- Against the market: long side 0.13% a year (Sharpe 0.07), short side -0.34% (Sharpe -0.15; positive = its names lagged the market); long share -62%. Raw: long 7.99%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | -0.03% | -0.02 | 0.30 |
| mid | -13% | 0.03% | 0.02 | 0.38 |
| high | 101% | -0.22% | -0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRTX@2013-07-15 | MRTX | -0.103% | 46.7% | 1034 |
| PBYI@2012-10-19 | PBYI | -0.069% | 31.1% | 1912 |
| ZGNX@2010-11-23 | ZGNX | -0.067% | 30.2% | 1535 |
| TSLA@2010-06-29 | TSLA | -0.064% | 28.8% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.062% | -27.9% | 868 |
| X@2004-01-02 | X | 0.059% | -26.9% | 2517 |
| AMD@2004-01-02 | AMD | -0.056% | 25.2% | 1493 |
| CLR@2007-05-15 | CLR | -0.054% | 24.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.052% | 23.8% | 2289 |
| IRBT@2005-11-09 | IRBT | -0.052% | 23.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00242 | 295.4% | -0.7147% | 32.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00283 | 171.6% | -0.4861% | 22.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00208 | 193.5% | -0.4027% | 18.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00398 | 92.4% | -0.3679% | 16.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00405 | 86.9% | -0.3517% | 15.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00229 | 130.0% | 0.2978% | -13.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00266 | 103.9% | -0.2768% | 12.5% |  |
| 2016-06-06 | MRTX@2013-07-15 | MRTX | 0.00605 | -44.4% | -0.2686% | 12.2% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00428 | 60.2% | 0.2580% | -11.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00224 | 114.4% | 0.2562% | -11.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.39

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.41% against -0.84%).
- Against the market: long side -0.22% a year (Sharpe -0.09), short side -0.62% (Sharpe -0.22; positive = its names lagged the market); long share 26%. Raw: long 7.66%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | -0.53% | -0.39 | 0.29 |
| mid | -34% | 0.28% | 0.19 | 0.40 |
| high | 71% | -0.60% | -0.52 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.110% | 13.0% | 1293 |
| ICPT@2012-10-11 | ICPT | 0.095% | -11.3% | 1975 |
| PVAC@2016-12-28 | PVAC | 0.080% | -9.5% | 391 |
| FOSL@2004-01-02 | FOSL | 0.074% | -8.7% | 1718 |
| SNTA@2007-02-06 | MDGL | -0.071% | 8.4% | 1108 |
| ZONA@2004-01-02 | RPRX | 0.070% | -8.3% | 597 |
| AGIO@2013-07-24 | AGIO | 0.068% | -8.1% | 1771 |
| CD@2004-01-02 | CAR | -0.064% | 7.7% | 2016 |
| ESPR@2013-06-26 | ESPR | -0.064% | 7.6% | 1697 |
| FLXN@2014-02-12 |  | -0.063% | 7.5% | 1117 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00306 | 193.5% | -0.5922% | 7.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00311 | 112.2% | -0.3490% | 4.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00299 | 114.4% | 0.3419% | -4.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00197 | 171.6% | -0.3376% | 4.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00384 | 86.9% | 0.3337% | -4.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00249 | 120.1% | -0.2992% | 3.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00363 | -81.4% | -0.2954% | 3.5% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00343 | -85.4% | -0.2927% | 3.5% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00222 | 130.0% | -0.2883% | 3.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00294 | 95.9% | -0.2824% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.06 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **82,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
