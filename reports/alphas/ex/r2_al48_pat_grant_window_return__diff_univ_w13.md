# r2_al48_pat_grant_window_return__diff_univ_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 13 weeks; the whole universe as the zero-score control group.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 185% / 20% / -73% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / -1.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | 0.09 |
| residual Sharpe after momentum and reversal | 0.16 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.23 |
| rank IC x 100 | -0.06 | -0.01 |
| IC t-stat | -0.77 | -0.21 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.30 |
| Sharpe, gross, best-net half-life | 0.10 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **0.16** | -0.05 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.07 | 0.11 | -0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | -0.09 | 0.01 | 0.01 | -0.03 | -0.15 | 0.03 | -0.10 | -0.01 | 0.04 | 0.08 | 0.07 | 0.07 | -0.06 | 0.03 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.07 | -1.26% | 1.10% | 8.7% |
| 2 | -0.76 | 0.07 | -1.08% | 0.92% | 7.3% |
| 5 | -0.64 | 0.03 | -0.92% | 0.71% | 5.6% |
| 10 | -0.59 | 0.00 | -0.86% | 0.61% | 4.8% |
| 20 | -0.53 | 0.00 | -0.77% | 0.52% | 4.1% |
| 40 | -0.39 | 0.08 | -0.58% | 0.45% | 3.5% |
| 60 | -0.34 | 0.10 | -0.52% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.05 | -0.08 | -0.10 | -0.10 | -0.07 | -0.05 | -0.00 | -0.02 | -0.03 | -0.02 | -0.02 | -0.05 | -0.05 | -0.05 | -0.08 | -0.04 | -0.05 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.03 | -0.44 | 0.07 | -1.09 | 0.03 | -0.44 |
| 2013 | -0.10 | 1.31 | 0.84 | 1.52 | 0.33 | 1.31 | 0.84 |
| 2014 | -0.01 | 0.89 | 0.42 | 1.37 | 0.18 | 0.89 | 0.42 |
| 2015 | -0.17 | -1.40 | -1.85 | 0.31 | -0.63 | -1.40 | -1.85 |
| 2016 | 0.17 | 0.92 | 0.44 | -0.10 | -1.05 | 0.92 | 0.44 |
| 2017 | -0.01 | -1.67 | -2.09 | -0.40 | -1.41 | -1.67 | -2.09 |
| 2018 | -0.49 | 0.56 | 0.17 | -0.57 | -1.47 | 0.56 | 0.17 |
| 2019 | 0.01 | 1.24 | 0.81 | 0.22 | -0.69 | 1.24 | 0.81 |
| 2020 | -0.42 | -0.49 | -0.93 | -1.15 | -1.97 | -0.49 | -0.93 |
| 2021 | 0.24 | -0.15 | -0.57 | 0.26 | -0.61 | -0.15 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: 185% of the gross P&L (20% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.18% against 0.15%).
- Against the market: long side 1.51% a year (Sharpe 0.75), short side -1.37% (Sharpe -0.63; positive = its names lagged the market); long share 1037%. Raw: long 9.38%, short -9.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.03% | 0.03 | 0.28 |
| mid | 167% | 0.25% | 0.25 | 0.33 |
| high | -85% | -0.12% | -0.15 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.095% | 65.1% | 2517 |
| ARRY@2004-01-02 |  | -0.093% | -63.7% | 1023 |
| ICPT@2012-10-11 | ICPT | 0.078% | 53.5% | 2014 |
| EXAS@2004-01-02 | EXAS | 0.075% | 51.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.069% | -47.4% | 985 |
| TEX@2004-01-02 | TEX | -0.067% | -45.5% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.066% | -45.0% | 2517 |
| MNK@2013-07-01 | MNK | -0.064% | -43.6% | 1302 |
| MNTA@2004-06-22 |  | 0.055% | 37.6% | 2224 |
| ARM@2004-01-02 | MTOR | -0.053% | -36.0% | 2289 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00171 | 281.1% | 0.4805% | 32.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00203 | 170.8% | 0.3467% | 23.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00196 | 168.1% | -0.3293% | -22.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00363 | 86.9% | -0.3152% | -21.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00318 | 95.1% | -0.3023% | -20.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00395 | 76.3% | 0.3017% | 20.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00244 | 112.2% | -0.2740% | -18.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00186 | 145.0% | 0.2701% | 18.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00191 | 130.0% | 0.2488% | 17.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00258 | 84.2% | 0.2170% | 14.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 116% of the gross P&L (18% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.16% against 0.09%).
- Against the market: long side 1.28% a year (Sharpe 0.65), short side -1.20% (Sharpe -0.59; positive = its names lagged the market); long share 1529%. Raw: long 9.15%, short -9.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.05% | 0.05 | 0.28 |
| mid | 212% | 0.20% | 0.20 | 0.33 |
| high | -163% | -0.15% | -0.19 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCXI@2012-02-08 | CCXI | -0.065% | -70.8% | 483 |
| SNTA@2007-02-06 | MDGL | 0.058% | 63.1% | 1319 |
| FLDM@2011-02-10 | FLDM | 0.058% | 62.8% | 881 |
| SWKS@2004-01-02 | SWKS | -0.057% | -61.4% | 2517 |
| TEX@2004-01-02 | TEX | -0.057% | -61.3% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.056% | -60.6% | 2181 |
| ARRY@2004-01-02 |  | -0.055% | -59.2% | 1023 |
| PANL@2004-01-02 | OLED | 0.053% | 57.2% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.052% | 56.7% | 1826 |
| NDSN@2004-01-02 | NDSN | 0.051% | 55.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00169 | 295.4% | 0.4992% | 54.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00168 | 230.9% | -0.3890% | -42.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00173 | 193.5% | -0.3344% | -36.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00181 | 168.1% | -0.3042% | -33.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00188 | 130.4% | 0.2457% | 26.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00162 | 145.0% | 0.2348% | 25.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00132 | 170.8% | 0.2247% | 24.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00157 | 130.0% | 0.2045% | 22.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00166 | 119.6% | -0.1987% | -21.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00162 | 120.1% | 0.1945% | 21.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.10 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **44,928**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
