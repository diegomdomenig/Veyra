# r2_pa26_sparse_basket_coint__blend_1530_trend

__blend_1530 on the trend-fitted basket: equal blend of the ranks of __1530_trend and __d5_1530_trend.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.66** |
| Sharpe, gross, unsmoothed | 1.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.51 / 1.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.72 / 1.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 3.20 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.88 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.87 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 10.8% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.78% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.66 | 1.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.66 | 1.58 |
| residual Sharpe after momentum and reversal | 1.51 | 1.50 |
| Sharpe, gross, returns clipped at ±30% | 1.72 | 1.64 |
| rank IC x 100 | 0.35 | 0.34 |
| IC t-stat | 3.20 | 3.13 |
| P&L t-stat, gross, unsmoothed | 3.88 | 3.84 |
| Sharpe, gross, best-net half-life | 1.10 | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.18 |
| best-net half-life | 10 | 10 |
| style R² | 0.33 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.66 | **1.51** | 0.03 | 0.35 | 0.46 |
| unsmoothed (h0) | 1.66 | 1.51 | 0.03 | 0.35 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.29 | 0.05 | -0.12 | 0.07 | 0.21 | -0.06 | -0.47 | 0.04 | -0.28 | 0.07 | 0.13 | 0.11 | 0.07 | 0.01 | 0.33 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.87 | 1.66 | -3.56% | 6.50% | 51.6% |
| 2 | -0.29 | 1.54 | -0.55% | 3.25% | 25.8% |
| 5 | -0.04 | 1.32 | -0.07% | 2.08% | 16.5% |
| 10 | 0.10 | 1.10 | 0.16% | 1.36% | 10.8% |
| 20 | 0.05 | 0.81 | 0.09% | 0.96% | 7.6% |
| 40 | -0.21 | 0.37 | -0.36% | 0.73% | 5.8% |
| 60 | -0.15 | 0.36 | -0.27% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.09 | 0.09 | 0.08 | 0.11 | 0.09 | 0.08 | 0.08 | 0.05 | 0.06 | 0.06 | 0.12 | 0.05 | 0.08 | 0.07 | 0.06 | 0.02 | -0.08 | -0.12 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 2.86 | -2.69 | 2.86 | -2.69 | 3.02 | 1.80 |
| 2013 | 0.54 | 2.74 | -3.88 | 2.74 | -3.88 | 0.76 | -0.80 |
| 2014 | 0.31 | 1.02 | -3.82 | 1.02 | -3.82 | 0.04 | -1.17 |
| 2015 | 0.30 | 0.81 | -4.53 | 0.81 | -4.53 | -0.34 | -1.56 |
| 2016 | 0.49 | 2.51 | -1.93 | 2.51 | -1.93 | 1.78 | 0.62 |
| 2017 | 0.60 | 2.51 | -3.44 | 2.51 | -3.44 | 0.69 | -0.71 |
| 2018 | 0.14 | 1.82 | -3.44 | 1.82 | -3.44 | -0.31 | -1.68 |
| 2019 | -0.06 | -0.90 | -5.69 | -0.90 | -5.69 | -0.04 | -1.29 |
| 2020 | 0.60 | 2.89 | 1.12 | 2.89 | 1.12 | 1.77 | 1.23 |
| 2021 | 0.03 | 1.42 | -1.07 | 1.42 | -1.07 | 2.66 | 1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.66

- Top 1% of name-days: 49% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.72 (return a year 3.23% against 3.18%).
- Against the market: long side 1.70% a year (Sharpe 1.41), short side 1.49% (Sharpe 1.38; positive = its names lagged the market); long share 53%. Raw: long 9.58%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.04% | 1.13 | 0.31 |
| mid | 35% | 1.11% | 1.00 | 0.34 |
| high | 33% | 1.04% | 1.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LKQX@2004-01-02 | LKQ | 0.065% | 2.0% | 2006 |
| HUBS@2014-10-09 | HUBS | 0.044% | 1.4% | 1302 |
| MOV@2004-01-02 | MOV | 0.043% | 1.4% | 1908 |
| LFUS@2004-01-02 | LFUS | 0.043% | 1.4% | 1653 |
| BMI@2004-01-02 | BMI | 0.041% | 1.3% | 1944 |
| NSTG@2013-06-26 | NSTG | 0.041% | 1.3% | 559 |
| MYGN@2004-01-02 | MYGN | 0.039% | 1.2% | 2000 |
| ZUMZ@2005-05-06 | ZUMZ | -0.038% | -1.2% | 1982 |
| DCPH@2017-09-28 | DCPH | 0.038% | 1.2% | 616 |
| FMC@2004-01-02 | FMC | 0.038% | 1.2% | 2100 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | MYGN@2004-01-02 | MYGN | 0.01442 | 25.2% | 0.3629% | 1.1% |  |
| 2020-04-06 | ELF@2016-09-22 | ELF | 0.02094 | 15.5% | 0.3240% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2876% | -0.9% |  |
| 2020-04-06 | SPLK@2012-04-19 | SPLK | 0.01516 | 15.9% | 0.2413% | 0.8% |  |
| 2020-03-24 | CTMX@2015-10-08 | CTMX | -0.00692 | 32.5% | -0.2247% | -0.7% |  |
| 2020-03-24 | VSAT@2004-01-02 | VSAT | 0.00737 | 29.7% | 0.2191% | 0.7% |  |
| 2020-03-24 | SGMS@2004-01-02 | SGMS | -0.00972 | 22.2% | -0.2161% | -0.7% |  |
| 2020-04-06 | RNT@2004-01-02 | AAN | -0.01126 | 18.9% | -0.2129% | -0.7% |  |
| 2020-04-06 | DCPH@2017-09-28 | DCPH | 0.01511 | 14.0% | 0.2116% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00171 | 121.7% | 0.2084% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.22 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **61,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
