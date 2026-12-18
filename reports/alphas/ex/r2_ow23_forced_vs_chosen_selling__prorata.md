# r2_ow23_forced_vs_chosen_selling__prorata

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); forced filers sold out of at most 25% of positions (pro-rata redemption selling).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.12 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.12 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 314% / 18% / 88% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / -0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | -0.09 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.11 |
| residual Sharpe after momentum and reversal | -0.12 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.04 |
| rank IC x 100 | 0.04 | 0.01 |
| IC t-stat | 0.60 | 0.23 |
| P&L t-stat, gross, unsmoothed | -0.44 | -0.35 |
| Sharpe, gross, best-net half-life | -0.23 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.14 | **-0.12** | 0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.14 | -0.12 | 0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | -0.18 | -0.06 | 0.08 | -0.21 | 0.01 | 0.07 | -0.09 | 0.10 | 0.07 | 0.10 | 0.17 | 0.14 | -0.13 | 0.11 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | -0.14 | -1.35% | 0.88% | 7.0% |
| 2 | -0.77 | -0.20 | -1.20% | 0.64% | 5.1% |
| 5 | -0.71 | -0.19 | -1.10% | 0.55% | 4.4% |
| 10 | -0.69 | -0.21 | -1.05% | 0.49% | 3.9% |
| 20 | -0.68 | -0.23 | -1.02% | 0.43% | 3.4% |
| 40 | -0.66 | -0.23 | -0.96% | 0.37% | 3.0% |
| 60 | -0.63 | -0.23 | -0.93% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.01 | 0.02 | 0.02 | 0.02 | 0.04 | 0.04 | 0.04 | 0.06 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.04 | 0.02 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -1.10 | -2.04 | -1.10 | -2.04 | -1.09 | -1.60 |
| 2013 | 0.24 | 1.59 | 0.56 | 1.59 | 0.56 | -0.21 | -0.75 |
| 2014 | 0.28 | 0.46 | -0.42 | 0.46 | -0.42 | -0.79 | -1.27 |
| 2015 | 0.15 | 1.22 | 0.51 | 1.22 | 0.51 | 0.58 | 0.17 |
| 2016 | -0.19 | -0.29 | -1.18 | -0.29 | -1.18 | -0.35 | -0.83 |
| 2017 | 0.29 | -0.80 | -1.52 | -0.80 | -1.52 | -1.26 | -1.69 |
| 2018 | -0.10 | 0.37 | -0.48 | 0.37 | -0.48 | -0.54 | -0.99 |
| 2019 | 0.16 | -0.19 | -0.90 | -0.19 | -0.90 | 0.23 | -0.19 |
| 2020 | -0.12 | -2.07 | -2.60 | -2.07 | -2.60 | -0.60 | -0.91 |
| 2021 | -0.27 | 0.51 | -0.03 | 0.51 | -0.03 | 1.04 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.14

- Top 1% of name-days: 314% of the gross P&L (18% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.18% against -0.22%).
- Against the market: long side -0.30% a year (Sharpe -0.28), short side 0.06% (Sharpe 0.05; positive = its names lagged the market); long share 124%. Raw: long 7.56%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | 0.16% | 0.16 | 0.33 |
| mid | -20% | 0.05% | 0.04 | 0.35 |
| high | 191% | -0.42% | -0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | 26.5% | 2285 |
| HOME@2016-08-04 |  | -0.059% | 26.5% | 670 |
| ATI@2004-01-02 | ATI | -0.056% | 25.2% | 2517 |
| NNBR@2004-02-06 | NNBR | 0.054% | -24.2% | 1153 |
| IRTC@2016-10-20 | IRTC | -0.041% | 18.7% | 1048 |
| DDS@2004-01-02 | DDS | 0.041% | -18.7% | 2517 |
| EB@2018-09-20 | EB | -0.038% | 17.0% | 568 |
| ARRY@2004-01-02 |  | -0.037% | 16.8% | 1023 |
| TWOU@2014-03-28 | TWOU | -0.036% | 16.2% | 1595 |
| HZNP@2011-07-28 | HZNP | 0.036% | -16.1% | 2016 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00271 | 99.8% | 0.2708% | -12.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2500% | 11.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00256 | -89.9% | 0.2300% | -10.4% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00278 | 81.6% | -0.2268% | 10.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00160 | 134.8% | -0.2156% | 9.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00301 | 68.6% | 0.2068% | -9.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00272 | 74.6% | -0.2030% | 9.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00225 | 87.3% | -0.1967% | 8.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00291 | 65.2% | -0.1894% | 8.6% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00251 | 70.5% | 0.1769% | -8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.08 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **23,858**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
