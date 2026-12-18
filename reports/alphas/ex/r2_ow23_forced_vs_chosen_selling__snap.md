# r2_ow23_forced_vs_chosen_selling__snap

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); SNAP clock: S(q) to S(q+1).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.35 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.22 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 17% / -51% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / -0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | -0.05 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.34 | -0.15 |
| residual Sharpe after momentum and reversal | -0.35 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.22 | -0.06 |
| rank IC x 100 | 0.01 | -0.11 |
| IC t-stat | 0.21 | -1.63 |
| P&L t-stat, gross, unsmoothed | -1.09 | -0.47 |
| Sharpe, gross, best-net half-life | -0.29 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.36 |
| best-net half-life | 40 | 60 |
| style R² | 0.12 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.24 | **-0.35** | 0.07 | 0.01 | 0.04 |
| unsmoothed (h0) | -0.34 | -0.41 | 0.07 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.02 | -0.00 | 0.02 | -0.05 | 0.16 | 0.19 | -0.06 | 0.04 | 0.08 | -0.05 | 0.02 | 0.04 | 0.13 | 0.03 | 0.12 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.34 | -1.33% | 0.55% | 4.3% |
| 2 | -0.79 | -0.30 | -1.23% | 0.52% | 4.1% |
| 5 | -0.72 | -0.25 | -1.13% | 0.49% | 3.9% |
| 10 | -0.69 | -0.24 | -1.08% | 0.45% | 3.6% |
| 20 | -0.68 | -0.26 | -1.06% | 0.41% | 3.3% |
| 40 | -0.68 | -0.29 | -1.07% | 0.36% | 2.9% |
| 60 | -0.69 | -0.31 | -1.09% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.03 | 0.04 | 0.04 | 0.04 | 0.06 | 0.07 | 0.06 | 0.09 | 0.09 | 0.10 | 0.11 | 0.11 | 0.08 | 0.07 | 0.06 | 0.08 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.85 | -1.40 | -0.50 | -1.14 | -1.19 | -1.68 |
| 2013 | 0.05 | 0.31 | -0.29 | -0.02 | -0.70 | 0.44 | -0.08 |
| 2014 | 0.01 | -0.72 | -1.25 | -0.97 | -1.57 | -1.30 | -1.74 |
| 2015 | 0.13 | 0.56 | 0.07 | 0.47 | -0.08 | -0.42 | -0.84 |
| 2016 | -0.37 | -1.47 | -1.91 | -1.93 | -2.43 | -0.98 | -1.37 |
| 2017 | 0.30 | -0.10 | -0.57 | -0.33 | -0.84 | -0.02 | -0.44 |
| 2018 | -0.18 | -0.09 | -0.64 | 0.45 | -0.16 | -0.50 | -1.00 |
| 2019 | 0.14 | -0.10 | -0.56 | -0.09 | -0.61 | -0.08 | -0.48 |
| 2020 | 0.14 | 0.33 | 0.00 | -0.42 | -0.78 | 0.32 | 0.03 |
| 2021 | -0.12 | -0.56 | -0.96 | -0.05 | -0.49 | 0.15 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.24

- Top 1% of name-days: 124% of the gross P&L (17% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.33% against -0.38%).
- Against the market: long side -0.26% a year (Sharpe -0.20), short side -0.12% (Sharpe -0.09; positive = its names lagged the market); long share 69%. Raw: long 7.59%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | -0.38% | -0.34 | 0.33 |
| mid | -51% | 0.19% | 0.16 | 0.36 |
| high | 50% | -0.19% | -0.23 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.060% | -16.0% | 1574 |
| X@2004-01-02 | X | 0.049% | -12.9% | 2517 |
| ATI@2004-01-02 | ATI | -0.048% | 12.8% | 2517 |
| LCC@2005-09-27 | AAL | 0.046% | -12.1% | 2516 |
| DDS@2004-01-02 | DDS | 0.044% | -11.6% | 2517 |
| PLCE@2004-01-02 | PLCE | 0.044% | -11.6% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.041% | 10.8% | 483 |
| OSTK@2004-01-02 | OSTK | 0.040% | -10.5% | 2181 |
| GDP@2004-01-02 | GDP | -0.039% | 10.4% | 755 |
| SLCA@2012-02-01 | SLCA | 0.038% | -10.0% | 1740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00183 | 172.2% | 0.3146% | -8.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2929% | 7.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00256 | 109.7% | 0.2806% | -7.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00261 | 99.8% | 0.2600% | -6.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00234 | -89.9% | 0.2107% | -5.6% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00263 | 74.6% | -0.1961% | 5.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00214 | 87.3% | -0.1866% | 5.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00194 | 95.9% | -0.1864% | 5.0% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00225 | 81.6% | -0.1837% | 4.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00184 | 96.0% | -0.1762% | 4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 51% of the gross P&L (17% of the absolute contributions); top 10 names: -55%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -0.55% against -0.54%).
- Against the market: long side -0.32% a year (Sharpe -0.24), short side -0.22% (Sharpe -0.18; positive = its names lagged the market); long share 59%. Raw: long 7.54%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | -0.37% | -0.34 | 0.33 |
| mid | -11% | 0.06% | 0.05 | 0.36 |
| high | 41% | -0.22% | -0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.056% | -10.4% | 2181 |
| ZGNX@2010-11-23 | ZGNX | 0.055% | -10.3% | 1574 |
| X@2004-01-02 | X | 0.053% | -9.9% | 2517 |
| NNBR@2004-02-06 | NNBR | 0.045% | -8.4% | 1153 |
| PLCE@2004-01-02 | PLCE | 0.044% | -8.3% | 2517 |
| DDS@2004-01-02 | DDS | 0.044% | -8.2% | 2517 |
| ATI@2004-01-02 | ATI | -0.042% | 7.8% | 2517 |
| ANF@2004-01-02 | ANF | 0.040% | -7.5% | 2517 |
| REGI@2012-01-19 | REGI | 0.039% | -7.3% | 2098 |
| CCXI@2012-02-08 | CCXI | -0.039% | 7.3% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00175 | 172.2% | 0.3011% | -5.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00257 | 109.7% | 0.2819% | -5.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2743% | 5.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00262 | 99.8% | 0.2617% | -4.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00209 | 106.0% | 0.2214% | -4.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00240 | -89.9% | 0.2156% | -4.0% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00220 | 92.5% | 0.2034% | -3.8% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00245 | 81.6% | -0.1995% | 3.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00225 | 87.3% | -0.1960% | 3.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00262 | 74.6% | -0.1952% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.06 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **24,082**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
