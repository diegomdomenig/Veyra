# r2_ps56_rev_gate_ac_lag__1530_pos_top

__1530's follow side (rho_1 > 0) within the more liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -179% / 19% / 47% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -2.55 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 54% |
| event IC (scored names only), mean / t-stat | -0.0045 / -2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 16.0% |
| cost-model cost a year | 3.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.28% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | 0.04 |
| residual Sharpe after momentum and reversal | 0.50 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.19 |
| rank IC x 100 | -0.19 | -0.20 |
| IC t-stat | -2.55 | -2.25 |
| P&L t-stat, gross, unsmoothed | -1.00 | 0.15 |
| Sharpe, gross, best-net half-life | 0.27 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.50** | 0.51 | -0.35 | 0.60 |
| unsmoothed (h0) | -0.31 | -0.07 | -0.02 | -0.21 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.29 | 0.01 | 0.10 | -0.08 | -0.18 | 0.61 | 0.37 | 0.26 | 0.27 | -0.30 | -0.33 | -0.24 | -0.23 | 0.19 | 0.62 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.89 | -0.31 | -16.07% | 14.99% | 118.9% |
| 2 | -4.13 | -0.87 | -13.47% | 10.39% | 82.4% |
| 5 | -3.09 | -0.85 | -10.16% | 7.12% | 56.5% |
| 10 | -2.24 | -0.60 | -7.31% | 5.09% | 40.4% |
| 20 | -1.38 | -0.23 | -4.56% | 3.56% | 28.3% |
| 40 | -0.70 | 0.10 | -2.39% | 2.47% | 19.6% |
| 60 | -0.38 | 0.27 | -1.31% | 2.01% | 16.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.12 | -0.05 | 0.02 | -0.03 | -0.09 | -0.04 | -0.08 | 0.08 | 0.14 | 0.01 | -0.10 | 0.05 | 0.05 | 0.15 | 0.05 | -0.08 | -0.07 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.96 | -1.85 | 0.15 | -8.81 | -0.96 | -1.85 |
| 2013 | -0.11 | 1.23 | 0.18 | 1.71 | -9.40 | 1.23 | 0.18 |
| 2014 | -0.53 | 1.08 | 0.16 | -0.61 | -8.68 | 1.08 | 0.16 |
| 2015 | -0.45 | 1.78 | 1.17 | -1.24 | -8.34 | 1.78 | 1.17 |
| 2016 | -0.44 | -1.32 | -2.21 | -1.49 | -8.20 | -1.32 | -2.21 |
| 2017 | -0.30 | 0.62 | -0.36 | -1.30 | -10.93 | 0.62 | -0.36 |
| 2018 | -0.32 | 0.48 | -0.37 | -1.83 | -10.22 | 0.48 | -0.37 |
| 2019 | 0.04 | -0.82 | -1.70 | 0.17 | -6.98 | -0.82 | -1.70 |
| 2020 | -0.11 | 0.56 | 0.22 | 0.44 | -2.23 | 0.56 | 0.22 |
| 2021 | 0.11 | -0.15 | -0.78 | -0.33 | -4.52 | -0.15 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -179% of the gross P&L (19% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.88% against 0.95%).
- Against the market: long side 0.65% a year (Sharpe 0.24), short side 0.28% (Sharpe 0.12; positive = its names lagged the market); long share 70%. Raw: long 8.51%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.15% | 0.49 | 0.01 |
| mid | 37% | 0.36% | 0.23 | 0.36 |
| high | 47% | 0.45% | 0.17 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TERP@2014-07-18 |  | 0.089% | 9.4% | 1280 |
| TSLA@2010-06-29 | TSLA | 0.077% | 8.1% | 2517 |
| CCw@2015-06-19 | CC | 0.073% | 7.7% | 1384 |
| FTSV@2018-06-28 |  | 0.072% | 7.6% | 51 |
| DVAX@2004-02-19 | DVAX | 0.067% | 7.1% | 580 |
| PENN@2004-01-02 | PENN | 0.065% | 6.8% | 2517 |
| LYFT@2019-03-29 | LYFT | -0.065% | -6.8% | 441 |
| INHX@2004-06-04 |  | 0.065% | 6.8% | 39 |
| NVAX@2004-01-02 | NVAX | 0.064% | 6.8% | 907 |
| TLRY@2018-07-19 | TLRY | -0.063% | -6.7% | 587 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00351 | 199.7% | -0.7017% | -7.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00456 | 140.1% | 0.6393% | 6.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00909 | 61.9% | 0.5629% | 6.0% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | -0.01139 | 38.6% | -0.4391% | -4.6% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.01405 | 26.0% | 0.3654% | 3.9% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00589 | 59.9% | -0.3525% | -3.7% |  |
| 2021-04-23 | GMHI@2019-03-25 | LAZR | -0.01835 | 18.0% | -0.3311% | -3.5% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.00732 | 42.9% | -0.3142% | -3.3% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.01094 | 28.7% | 0.3141% | 3.3% |  |
| 2021-04-21 | GMHI@2019-03-25 | LAZR | -0.02033 | 15.2% | -0.3094% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: -24% of the gross P&L (14% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.93% against -0.84%).
- Against the market: long side -0.63% a year (Sharpe -0.27), short side -0.20% (Sharpe -0.09; positive = its names lagged the market); long share 76%. Raw: long 7.25%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 42% | -0.35% | -0.27 | 0.34 |
| high | 58% | -0.48% | -0.25 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.085% | -10.2% | 1841 |
| Z@2011-07-20 | Z | 0.073% | -8.8% | 2390 |
| PENN@2004-01-02 | PENN | 0.070% | -8.4% | 1543 |
| CVNA@2017-04-28 | CVNA | 0.058% | -7.0% | 889 |
| PTEN@2004-01-02 | PTEN | 0.055% | -6.6% | 2062 |
| OKE@2004-01-02 | OKE | 0.054% | -6.5% | 2517 |
| ERI@2014-09-22 | CZR | 0.051% | -6.1% | 877 |
| KMRT@2004-01-02 | SHLD | 0.049% | -5.9% | 856 |
| SWKS@2004-01-02 | SWKS | -0.047% | 5.6% | 2517 |
| TWLO@2016-06-23 | TWLO | 0.046% | -5.5% | 1132 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00323 | 134.8% | 0.4351% | -5.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00201 | 140.1% | 0.2815% | -3.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00281 | -86.4% | -0.2425% | 2.9% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00270 | 87.0% | -0.2352% | 2.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00230 | 99.8% | -0.2298% | 2.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00229 | -92.8% | 0.2127% | -2.6% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00304 | 67.9% | -0.2062% | 2.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00237 | -84.5% | 0.2005% | -2.4% | yes |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00348 | 57.0% | -0.1984% | 2.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00201 | 97.6% | -0.1962% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.08 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **67,293**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
