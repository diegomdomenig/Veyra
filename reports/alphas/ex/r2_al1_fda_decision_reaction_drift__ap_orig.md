# r2_al1_fda_decision_reaction_drift__ap_orig

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; original NDA/BLA approvals only (a new drug, not a supplement), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.02 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1512% / 34% / -2332% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.03% / 0.96% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.09 |
| residual Sharpe after momentum and reversal | -0.01 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.03 |
| rank IC x 100 | 0.12 | -0.03 |
| IC t-stat | 0.13 | -0.02 |
| P&L t-stat, gross, unsmoothed | -0.45 | -0.30 |
| Sharpe, gross, best-net half-life | -0.01 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.01 | **-0.01** | 0.08 | -0.04 | 0.00 |
| unsmoothed (h0) | -0.15 | -0.15 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | -0.10 | 0.07 | 0.01 | -0.05 | 0.06 | 0.00 | 0.04 | 0.07 | 0.01 | -0.00 | 0.07 | -0.01 | -0.07 | 0.03 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | -0.15 | -0.60% | 0.24% | 1.9% |
| 2 | -0.42 | -0.34 | -1.15% | 0.21% | 1.7% |
| 5 | -0.31 | -0.23 | -0.94% | 0.21% | 1.7% |
| 10 | -0.24 | -0.17 | -0.90% | 0.23% | 1.8% |
| 20 | -0.23 | -0.16 | -1.04% | 0.26% | 2.0% |
| 40 | -0.17 | -0.11 | -1.06% | 0.29% | 2.3% |
| 60 | -0.08 | -0.01 | -0.53% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.31 | 1.00 | 1.14 | 1.61 | 1.99 | 2.74 | 2.62 | 2.27 | 3.56 | 3.70 | 2.88 | 2.41 | 1.98 | 1.63 | 0.79 | 0.41 | 1.33 | 1.16 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | -0.28 | -0.32 | n/a | n/a | -0.28 | -0.32 |
| 2013 | -1.39 | -1.04 | -1.14 | 0.79 | 0.62 | -1.04 | -1.14 |
| 2014 | -2.10 | 0.17 | 0.08 | -1.32 | -1.54 | 0.17 | 0.08 |
| 2015 | -0.37 | 2.39 | 2.28 | 0.46 | 0.32 | 2.39 | 2.28 |
| 2016 | 0.59 | -0.56 | -0.64 | 2.30 | 2.05 | -0.56 | -0.64 |
| 2017 | -2.62 | 0.05 | -0.04 | 0.05 | -0.05 | 0.05 | -0.04 |
| 2018 | 0.97 | -1.10 | -1.19 | -0.31 | -0.44 | -1.10 | -1.19 |
| 2019 | 1.51 | -1.05 | -1.11 | 0.24 | 0.14 | -1.05 | -1.11 |
| 2020 | 2.29 | 0.14 | 0.07 | 0.85 | 0.71 | 0.14 | 0.07 |
| 2021 | -0.48 | 0.70 | 0.63 | -1.08 | -1.23 | 0.70 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.01

- Top 1% of name-days: -1512% of the gross P&L (34% of the absolute contributions); top 10 names: -2332%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.10% against -0.08%).
- Against the market: long side -1.03% a year (Sharpe -0.14), short side 0.96% (Sharpe 0.15; positive = its names lagged the market); long share 1431%. Raw: long 1.62%, short -1.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -280% | 0.21% | 0.06 | 0.08 |
| mid | -842% | 0.64% | 0.13 | 0.13 |
| high | 1222% | -0.93% | -0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KERX@2004-01-02 | KERX | 1.987% | -2598.5% | 449 |
| EGRX@2014-02-12 | EGRX | -0.739% | 966.5% | 976 |
| ABBVw@2012-12-10 | ABBV | -0.524% | 685.2% | 1198 |
| AVII@2004-01-02 | SRPT | 0.468% | -611.8% | 1325 |
| PGNX@2004-01-02 | PGNX | -0.452% | 591.1% | 380 |
| SUPN@2012-05-01 | SUPN | -0.378% | 493.9% | 976 |
| LLY@2004-01-02 | LLY | 0.375% | -489.9% | 1364 |
| GBT@2015-08-12 | GBT | 0.374% | -488.7% | 670 |
| AUPH@2014-09-02 | AUPH | 0.346% | -452.5% | 365 |
| HSP@2004-05-03 |  | 0.326% | -426.8% | 434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.15227 | -19.0% | -2.8878% | 378.1% |  |
| 2012-02-17 | GILD@2004-01-02 | GILD | -0.20222 | -14.2% | 2.8815% | -377.2% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | 0.07623 | -37.2% | -2.8350% | 371.1% |  |
| 2021-05-07 | AUPH@2014-09-02 | AUPH | 0.14457 | -17.8% | -2.5716% | 336.7% |  |
| 2020-03-16 | GBT@2015-08-12 | GBT | 0.10865 | -23.3% | -2.5280% | 331.0% |  |
| 2018-03-22 | ABBVw@2012-12-10 | ABBV | 0.19272 | -12.8% | -2.4594% | 322.0% |  |
| 2021-07-28 | AUPH@2014-09-02 | AUPH | 0.10320 | 23.8% | 2.4589% | -321.9% |  |
| 2018-05-11 | SUPN@2012-05-01 | SUPN | -0.16542 | 14.3% | -2.3702% | 310.3% |  |
| 2012-02-03 | GILD@2004-01-02 | GILD | -0.21180 | 10.9% | -2.3131% | 302.8% |  |
| 2021-08-06 | AUPH@2014-09-02 | AUPH | 0.09827 | 23.1% | 2.2743% | -297.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 19% of the gross P&L (41% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.29% against -0.34%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side -0.28% (Sharpe -0.16; positive = its names lagged the market); long share 17%. Raw: long 0.70%, short -1.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | -0.07% | -0.07 | 0.01 |
| mid | 226% | -0.77% | -0.55 | 0.02 |
| high | -147% | 0.50% | 0.33 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SUPN@2012-05-01 | SUPN | -0.348% | 102.2% | 133 |
| GBT@2015-08-12 | GBT | 0.285% | -83.6% | 115 |
| HRTX@2014-01-23 | HRTX | -0.245% | 71.9% | 129 |
| VRTX@2004-01-02 | VRTX | 0.186% | -54.7% | 153 |
| KERX@2004-01-02 | KERX | -0.176% | 51.7% | 31 |
| ALKS@2004-01-02 | ALKS | 0.150% | -43.9% | 153 |
| CCXI@2012-02-08 | CCXI | -0.141% | 41.5% | 10 |
| AUPH@2014-09-02 | AUPH | -0.140% | 41.0% | 51 |
| APLS@2017-11-09 | APLS | 0.125% | -36.7% | 66 |
| ARRY@2004-01-02 | ARRY | 0.115% | -33.8% | 56 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-30 | VRTX@2004-01-02 | VRTX | 0.19312 | 7.8% | 1.5127% | -44.5% |  |
| 2021-01-27 | AUPH@2014-09-02 | AUPH | 0.14824 | -8.9% | -1.3209% | 38.8% |  |
| 2018-06-15 | BMRN@2004-01-02 | BMRN | 0.15071 | 8.5% | 1.2763% | -37.5% |  |
| 2018-08-03 | PGNX@2004-01-02 | PGNX | 0.13987 | 8.9% | 1.2444% | -36.6% |  |
| 2018-08-02 | PGNX@2004-01-02 | PGNX | 0.13920 | 8.6% | 1.2018% | -35.3% |  |
| 2021-06-09 | HRTX@2014-01-23 | HRTX | -0.22275 | 5.3% | -1.1916% | 35.0% |  |
| 2021-10-12 | CCXI@2012-02-08 | CCXI | 0.10598 | -11.1% | -1.1776% | 34.6% |  |
| 2018-01-02 | XENT@2014-07-24 | XENT | 0.15647 | 7.4% | 1.1590% | -34.1% |  |
| 2018-08-08 | PGNX@2004-01-02 | PGNX | 0.14373 | -8.0% | -1.1427% | 33.6% |  |
| 2021-02-08 | AUPH@2014-09-02 | AUPH | 0.15190 | 7.5% | 1.1353% | -33.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | -0.21 | 2.08 |

## Trials

Trials in this window, every evaluation counted: **75,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
