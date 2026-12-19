# r2_ps2_rev_three_leg__leg_c_bot

__leg_c within the less liquid half.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.96 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.24 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 14% / 7% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.73 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -2.48 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 15.4% |
| cost-model cost a year | 7.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 0.66% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.11 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.12 | 0.88 |
| residual Sharpe after momentum and reversal | 0.96 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.13 |
| rank IC x 100 | -0.06 | -0.06 |
| IC t-stat | -0.73 | -0.58 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.13 |
| Sharpe, gross, best-net half-life | 0.76 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.39 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.22 | **0.96** | -0.02 | 0.48 | 0.50 |
| unsmoothed (h0) | 1.12 | 0.82 | -0.01 | 0.42 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | 0.04 | -0.06 | 0.01 | 0.25 | -0.29 | -0.46 | -0.11 | -0.20 | 0.15 | 0.25 | 0.17 | 0.17 | -0.04 | 0.39 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.91 | 1.12 | -7.51% | 10.16% | 80.7% |
| 2 | -1.11 | 1.22 | -2.83% | 5.67% | 45.0% |
| 5 | -0.51 | 1.13 | -1.26% | 3.83% | 30.4% |
| 10 | -0.21 | 1.01 | -0.50% | 2.74% | 21.8% |
| 20 | -0.13 | 0.76 | -0.32% | 1.95% | 15.4% |
| 40 | -0.21 | 0.44 | -0.53% | 1.40% | 11.1% |
| 60 | -0.30 | 0.25 | -0.79% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.01 | -0.02 | -0.16 | -0.13 | 0.03 | -0.11 | -0.09 | -0.14 | -0.00 | 0.12 | 0.12 | 0.09 | 0.10 | 0.09 | 0.07 | -0.03 | -0.03 | -0.12 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.93 | -2.34 | 1.73 | -4.38 | 1.58 | 0.36 |
| 2013 | -0.22 | 0.76 | -3.16 | 1.47 | -5.47 | -0.57 | -2.01 |
| 2014 | -0.01 | 1.65 | -1.45 | 0.36 | -5.21 | 1.16 | -0.02 |
| 2015 | 0.31 | 1.93 | -0.86 | 2.22 | -2.90 | -0.32 | -1.23 |
| 2016 | -0.41 | -0.11 | -2.93 | 0.25 | -4.57 | 0.26 | -0.95 |
| 2017 | 0.08 | 0.06 | -2.97 | 0.21 | -5.42 | 0.84 | -0.22 |
| 2018 | 0.04 | 0.44 | -2.83 | 1.49 | -4.09 | -0.76 | -1.86 |
| 2019 | -0.59 | -0.62 | -3.73 | -1.46 | -7.35 | 0.74 | -0.28 |
| 2020 | 0.42 | 2.91 | 1.76 | 2.75 | 0.88 | 1.82 | 1.34 |
| 2021 | -0.22 | 2.27 | -0.07 | 0.80 | -3.32 | 1.56 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.22

- Top 1% of name-days: 85% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 3.04% against 3.09%).
- Against the market: long side 2.08% a year (Sharpe 0.93), short side 1.01% (Sharpe 0.50; positive = its names lagged the market); long share 67%. Raw: long 9.96%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.73% | 0.90 | 0.67 |
| mid | 44% | 1.36% | 1.05 | 0.33 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.062% | 2.0% | 2517 |
| WRLD@2004-01-02 | WRLD | 0.055% | 1.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.055% | 1.8% | 2054 |
| AIMT@2015-08-06 |  | 0.054% | 1.7% | 944 |
| AXSM@2015-11-19 | AXSM | -0.050% | -1.6% | 694 |
| MGNX@2013-10-10 | MGNX | 0.049% | 1.6% | 1741 |
| WATT@2014-03-28 | WATT | 0.048% | 1.5% | 668 |
| ZAGG@2009-11-10 | ZAGG | 0.047% | 1.5% | 1085 |
| ONCE@2015-01-30 |  | -0.047% | -1.5% | 962 |
| MXWL@2004-01-02 | MXWL | -0.047% | -1.5% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00318 | 171.6% | 0.5464% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00282 | 120.1% | -0.3386% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00144 | 230.9% | 0.3319% | 1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00260 | 112.4% | -0.2926% | -0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00228 | 119.6% | 0.2727% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00159 | 170.8% | 0.2709% | 0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00259 | 101.1% | 0.2619% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00256 | 95.1% | -0.2431% | -0.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00270 | 84.4% | 0.2276% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00132 | 168.1% | 0.2212% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.12

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 2.84% against 2.90%).
- Against the market: long side 1.73% a year (Sharpe 0.75), short side 1.17% (Sharpe 0.57; positive = its names lagged the market); long share 60%. Raw: long 9.62%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.60% | 0.85 | 0.67 |
| mid | 45% | 1.30% | 0.98 | 0.33 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLXN@2014-02-12 |  | 0.054% | 1.9% | 1170 |
| ZAGG@2009-11-10 | ZAGG | 0.052% | 1.8% | 1085 |
| CVM@2004-01-02 | CVM | 0.051% | 1.7% | 587 |
| INSM@2004-01-02 | INSM | 0.049% | 1.7% | 1991 |
| CHRS@2014-11-06 | CHRS | 0.048% | 1.6% | 1490 |
| PCR@2004-01-02 | TPC | 0.047% | 1.6% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.046% | -1.6% | 297 |
| BLMN@2012-08-08 | BLMN | 0.046% | 1.6% | 1051 |
| MXWL@2004-01-02 | MXWL | -0.046% | -1.6% | 901 |
| CCXI@2012-02-08 | CCXI | 0.045% | 1.5% | 255 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00180 | 281.1% | -0.5054% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00189 | 193.5% | 0.3665% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00188 | 171.6% | 0.3226% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00222 | 130.4% | -0.2898% | -1.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00254 | -87.3% | -0.2216% | -0.8% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00184 | 119.6% | 0.2205% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00166 | 121.7% | 0.2016% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00162 | 120.1% | -0.1942% | -0.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00211 | 91.1% | -0.1920% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00114 | 168.1% | 0.1914% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.02 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **78,101**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
