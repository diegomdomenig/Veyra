# r2_ps55_rev_gate_illiq_shock__1530_iprev_hi

-Z_3 at 15:30 only in the top third of the close-panel I.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.53** |
| Sharpe, gross, unsmoothed | 1.47 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.70 / 1.26 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.57 / 1.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 19% / 2% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.99 |
| IC t-stat (Newey-West, 10 lags) | 5.57 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0095 / 5.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.02 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 14.5% |
| cost-model cost a year | 5.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.85% / 1.07% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.53 | 1.06 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.47 | 0.94 |
| residual Sharpe after momentum and reversal | 1.70 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.57 | 1.09 |
| rank IC x 100 | 0.51 | 0.54 |
| IC t-stat | 5.57 | 4.78 |
| P&L t-stat, gross, unsmoothed | 4.02 | 2.91 |
| Sharpe, gross, best-net half-life | 1.01 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.24 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.53 | **1.70** | -0.03 | 0.82 | 0.74 |
| unsmoothed (h0) | 1.47 | 1.26 | 0.01 | 0.67 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | 0.05 | -0.13 | 0.08 | 0.22 | -0.37 | -0.61 | -0.13 | -0.26 | 0.20 | 0.30 | 0.21 | 0.21 | -0.07 | 0.62 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.20 | 1.47 | -8.60% | 14.12% | 112.0% |
| 2 | -0.40 | 1.53 | -1.44% | 6.64% | 52.7% |
| 5 | 0.06 | 1.38 | 0.18% | 4.00% | 31.7% |
| 10 | 0.26 | 1.23 | 0.77% | 2.67% | 21.2% |
| 20 | 0.29 | 1.01 | 0.84% | 1.82% | 14.5% |
| 40 | 0.20 | 0.74 | 0.59% | 1.32% | 10.4% |
| 60 | 0.13 | 0.59 | 0.38% | 1.13% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.19 | 0.08 | -0.07 | -0.09 | -0.01 | 0.01 | -0.08 | -0.08 | -0.15 | 0.02 | 0.04 | -0.01 | 0.00 | -0.08 | -0.04 | 0.03 | 0.01 | -0.01 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 4.01 | 0.07 | 2.61 | -4.36 | 2.91 | 1.74 |
| 2013 | 0.48 | 2.84 | -1.56 | 2.10 | -5.68 | 0.29 | -1.13 |
| 2014 | 0.46 | 1.01 | -1.99 | 1.00 | -4.70 | 0.33 | -0.58 |
| 2015 | 0.62 | 0.71 | -1.77 | 0.94 | -3.73 | -0.90 | -1.58 |
| 2016 | 0.49 | 1.60 | -1.03 | 2.12 | -2.23 | 2.55 | 1.57 |
| 2017 | 0.58 | 2.36 | -1.05 | 2.68 | -3.41 | 1.54 | 0.37 |
| 2018 | 0.48 | 2.83 | -0.34 | 2.85 | -2.66 | 1.48 | 0.29 |
| 2019 | 0.24 | 0.72 | -2.04 | 0.25 | -4.70 | 2.26 | 1.25 |
| 2020 | 1.01 | 2.35 | 1.51 | 2.35 | 0.73 | 1.13 | 0.80 |
| 2021 | 0.12 | 0.54 | -1.16 | 0.11 | -3.32 | 0.98 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.53

- Top 1% of name-days: 60% of the gross P&L (19% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.57 (return a year 5.31% against 5.45%).
- Against the market: long side 3.33% a year (Sharpe 1.20), short side 2.12% (Sharpe 1.23; positive = its names lagged the market); long share 61%. Raw: long 11.21%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 2.24% | 1.42 | 0.33 |
| mid | 36% | 1.96% | 1.25 | 0.34 |
| high | 23% | 1.25% | 0.92 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.064% | 1.2% | 1263 |
| ARVN@2018-09-27 | ARVN | -0.059% | -1.1% | 464 |
| GLNG@2004-01-02 | GLNG | 0.051% | 0.9% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.045% | 0.8% | 739 |
| NBR@2004-01-02 | NBR | 0.040% | 0.7% | 2065 |
| SNCR@2006-06-15 | SNCR | -0.038% | -0.7% | 1614 |
| PTCT@2013-06-20 | PTCT | 0.037% | 0.7% | 1803 |
| SMCI@2007-03-29 | SMCI | -0.036% | -0.7% | 1115 |
| SRNE@2013-10-25 | SRNE | -0.036% | -0.7% | 829 |
| SPPI@2004-01-02 | SPPI | 0.035% | 0.6% | 1555 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00352 | 145.0% | 0.5106% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00408 | 95.1% | -0.3877% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00185 | 171.6% | 0.3175% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00259 | 119.6% | 0.3096% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00230 | 124.5% | 0.2862% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00159 | 146.0% | 0.2324% | 0.4% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00352 | 65.5% | -0.2306% | -0.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00292 | 71.5% | 0.2084% | 0.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00235 | 88.3% | 0.2079% | 0.4% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00310 | 66.0% | 0.2048% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.47

- Top 1% of name-days: 25% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.55 (return a year 5.73% against 5.76%).
- Against the market: long side 3.28% a year (Sharpe 1.06), short side 2.48% (Sharpe 1.13; positive = its names lagged the market); long share 57%. Raw: long 11.17%, short -5.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 3.45% | 1.97 | 0.33 |
| mid | 29% | 1.66% | 0.90 | 0.34 |
| high | 11% | 0.65% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.078% | 1.4% | 498 |
| GLNG@2004-01-02 | GLNG | 0.066% | 1.2% | 861 |
| UCO@2004-01-02 | AROC | 0.056% | 1.0% | 758 |
| ARVN@2018-09-27 | ARVN | -0.053% | -0.9% | 151 |
| WLL@2004-01-02 | WLL | 0.051% | 0.9% | 859 |
| SNCR@2006-06-15 | SNCR | -0.051% | -0.9% | 449 |
| NVAX@2004-01-02 | NVAX | -0.051% | -0.9% | 242 |
| STMP@2004-01-02 | STMP | -0.050% | -0.9% | 683 |
| CMTL@2004-01-02 | CMTL | 0.049% | 0.8% | 817 |
| TWLO@2016-06-23 | TWLO | -0.047% | -0.8% | 323 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00328 | 145.0% | 0.4762% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00349 | 119.6% | 0.4172% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00312 | 124.5% | 0.3880% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00392 | 95.1% | -0.3722% | -0.6% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00328 | 85.2% | 0.2794% | 0.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00262 | 101.1% | 0.2651% | 0.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00299 | 88.3% | 0.2645% | 0.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00292 | 83.0% | -0.2426% | -0.4% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00359 | 66.0% | 0.2369% | 0.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00330 | 71.5% | 0.2361% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.39 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **60,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
