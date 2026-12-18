# r2_ow46_press_levered_hf__act_pos

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; control: ACT filers, winning holders only.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.39 / 1.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.19 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 16% / 9% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 4.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 2.03% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.88% / 1.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.14 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.12 | 0.95 |
| residual Sharpe after momentum and reversal | 1.39 | 1.35 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.09 |
| rank IC x 100 | 0.47 | 0.41 |
| IC t-stat | 4.22 | 2.82 |
| P&L t-stat, gross, unsmoothed | 3.27 | 2.69 |
| Sharpe, gross, best-net half-life | 0.93 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.39 |
| best-net half-life | 60 | 40 |
| style R² | 0.55 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.22 | **1.39** | 0.10 | -0.17 | 0.08 |
| unsmoothed (h0) | 1.12 | 1.49 | 0.06 | -0.29 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.04 | 0.34 | 0.02 | -0.06 | 0.23 | 0.49 | -0.05 | 0.37 | -0.01 | -0.40 | -0.36 | -0.48 | -0.37 | 0.38 | 0.55 | 0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 1.12 | -4.52% | 7.45% | 59.1% |
| 2 | -0.04 | 1.22 | -0.11% | 3.22% | 25.6% |
| 5 | 0.12 | 0.98 | 0.33% | 2.10% | 16.6% |
| 10 | 0.25 | 0.89 | 0.69% | 1.50% | 11.9% |
| 20 | 0.50 | 0.95 | 1.42% | 1.06% | 8.4% |
| 40 | 0.63 | 0.97 | 1.93% | 0.77% | 6.1% |
| 60 | 0.64 | 0.93 | 2.03% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.31 | 0.24 | 0.22 | 0.25 | 0.15 | 0.22 | 0.19 | 0.18 | 0.07 | 0.13 | 0.05 | 0.16 | 0.11 | 0.04 | -0.12 | -0.07 | -0.06 | -0.16 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.85 | -0.19 | 2.26 | -2.13 | 1.02 | 0.47 |
| 2013 | 0.03 | 0.72 | -1.64 | 0.75 | -4.22 | 0.99 | 0.43 |
| 2014 | 0.71 | 2.92 | 1.22 | 2.63 | -1.29 | 1.96 | 1.60 |
| 2015 | 1.02 | 1.35 | 0.25 | 1.96 | -0.82 | 1.12 | 0.91 |
| 2016 | 0.75 | 1.05 | -0.20 | 2.36 | -0.37 | -0.57 | -0.91 |
| 2017 | -0.03 | 1.01 | -0.55 | 0.90 | -2.37 | 1.21 | 0.84 |
| 2018 | 0.82 | 1.79 | 0.02 | 2.51 | -1.32 | 1.87 | 1.56 |
| 2019 | 0.49 | 1.61 | 0.11 | 1.66 | -1.31 | 1.64 | 1.26 |
| 2020 | -0.14 | 0.39 | -0.29 | -1.32 | -2.70 | 1.27 | 1.10 |
| 2021 | 0.78 | 1.57 | 0.37 | 1.46 | -0.97 | -0.57 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.22

- Top 1% of name-days: 71% of the gross P&L (16% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 3.21% against 3.36%).
- Against the market: long side 2.38% a year (Sharpe 1.01), short side 0.98% (Sharpe 0.70; positive = its names lagged the market); long share 71%. Raw: long 10.25%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.78% | 0.54 | 0.38 |
| mid | 50% | 1.67% | 1.26 | 0.33 |
| high | 27% | 0.90% | 0.77 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | 0.069% | 2.1% | 563 |
| ZGNX@2010-11-23 | ZGNX | 0.057% | 1.7% | 1569 |
| STRP@2013-08-01 |  | 0.054% | 1.6% | 560 |
| DO@2004-01-02 | DO | -0.050% | -1.5% | 2034 |
| AVII@2004-01-02 | SRPT | 0.049% | 1.5% | 2323 |
| RUN@2015-08-05 | RUN | 0.045% | 1.3% | 1295 |
| TRWH@2019-03-29 | BALY | 0.043% | 1.3% | 437 |
| NVRO@2014-11-06 | NVRO | 0.043% | 1.3% | 1547 |
| CZR@2012-02-08 |  | -0.042% | -1.3% | 1818 |
| INSM@2004-01-02 | INSM | 0.042% | 1.2% | 2050 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00685 | 55.9% | 0.3830% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00251 | 151.2% | 0.3790% | 1.1% |  |
| 2020-03-19 | NTRA@2015-07-02 | NTRA | 0.00848 | 40.0% | 0.3387% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00163 | 193.5% | -0.3160% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00156 | 172.2% | 0.2695% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00222 | 112.4% | -0.2493% | -0.7% |  |
| 2019-10-10 | KRA@2009-12-17 | KRA | 0.00757 | -32.1% | -0.2428% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00192 | 119.6% | 0.2296% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00215 | 103.9% | 0.2237% | 0.7% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00395 | -54.7% | -0.2163% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.12

- Top 1% of name-days: 73% of the gross P&L (17% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 3.12% against 3.18%).
- Against the market: long side 2.08% a year (Sharpe 0.85), short side 1.10% (Sharpe 0.69; positive = its names lagged the market); long share 65%. Raw: long 11.06%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.12% | 0.72 | 0.37 |
| mid | 44% | 1.40% | 1.00 | 0.33 |
| high | 21% | 0.66% | 0.57 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.081% | 2.5% | 1560 |
| PTCT@2013-06-20 | PTCT | 0.066% | 2.1% | 1809 |
| ANAC@2010-11-24 |  | 0.064% | 2.0% | 553 |
| AERI@2013-10-25 | AERI | 0.060% | 1.9% | 1709 |
| AVII@2004-01-02 | SRPT | 0.057% | 1.8% | 2311 |
| STRP@2013-08-01 |  | 0.054% | 1.7% | 554 |
| ATRA@2014-10-16 | ATRA | -0.053% | -1.7% | 1560 |
| PCG@2004-01-02 | PCG | -0.051% | -1.6% | 2508 |
| EXTN@2015-11-04 | EXTN | 0.050% | 1.6% | 769 |
| ACOR@2006-02-10 | ACOR | 0.049% | 1.5% | 1923 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NTRA@2015-07-02 | NTRA | 0.01018 | 40.0% | 0.4068% | 1.3% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00649 | 55.9% | 0.3632% | 1.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00373 | 91.1% | 0.3402% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00196 | 172.2% | 0.3374% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00209 | 151.2% | 0.3154% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00133 | 230.9% | -0.3063% | -1.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00338 | -84.5% | -0.2857% | -0.9% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00146 | 193.5% | -0.2817% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00233 | 112.4% | -0.2624% | -0.8% |  |
| 2019-10-10 | KRA@2009-12-17 | KRA | 0.00816 | -32.1% | -0.2620% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.45 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **42,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
