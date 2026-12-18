# r2_ea71_runup_reversal_into_release__lb5

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 5, W(2), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.17 / -0.56 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.14 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -176% / 18% / -60% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0033 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.36 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.73% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | 0.03 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.45 | 0.03 |
| residual Sharpe after momentum and reversal | -0.17 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | 0.08 |
| rank IC x 100 | 0.02 | 0.18 |
| IC t-stat | 0.24 | 2.01 |
| P&L t-stat, gross, unsmoothed | -1.36 | 0.10 |
| Sharpe, gross, best-net half-life | -0.15 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.46 |
| best-net half-life | 40 | 20 |
| style R² | 0.26 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.12 | **-0.17** | -0.15 | 0.11 | 0.18 |
| unsmoothed (h0) | -0.45 | -0.56 | -0.01 | 0.32 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.21 | -0.02 | -0.08 | 0.05 | 0.08 | -0.41 | -0.14 | -0.20 | -0.19 | 0.21 | 0.23 | 0.12 | 0.16 | -0.16 | 0.26 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | -0.45 | -9.69% | 5.70% | 45.3% |
| 2 | -0.86 | -0.28 | -3.96% | 2.52% | 20.0% |
| 5 | -0.84 | -0.16 | -2.31% | 1.73% | 13.7% |
| 10 | -0.90 | -0.26 | -2.19% | 1.39% | 11.0% |
| 20 | -0.54 | -0.12 | -1.03% | 0.61% | 4.9% |
| 40 | -0.51 | -0.15 | -0.92% | 0.45% | 3.6% |
| 60 | -0.52 | -0.19 | -0.93% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.05 | -0.05 | 0.09 | 0.08 | 0.10 | 0.00 | 0.05 | 0.09 | 0.09 | -0.00 | 0.04 | -0.08 | -0.09 | -0.10 | -0.19 | -0.05 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.26 | -0.24 | -0.82 | -0.71 | -1.49 | 0.56 | 0.10 |
| 2015 | -0.04 | -1.00 | -1.52 | -0.82 | -1.76 | -1.31 | -1.77 |
| 2016 | 0.12 | 0.71 | 0.21 | -0.96 | -1.79 | 1.02 | 0.56 |
| 2017 | -0.17 | -0.67 | -1.13 | -0.98 | -1.78 | -1.25 | -1.63 |
| 2018 | 0.22 | 0.04 | -0.54 | 0.88 | -0.01 | 0.04 | -0.44 |
| 2019 | -0.17 | -1.05 | -1.58 | -1.57 | -2.06 | -1.25 | -1.72 |
| 2020 | 0.14 | 0.40 | 0.04 | -0.86 | -1.61 | 0.39 | 0.08 |
| 2021 | 0.12 | 0.27 | -0.16 | 1.50 | 0.64 | -0.01 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.12

- Top 1% of name-days: -176% of the gross P&L (18% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.26% against -0.22%).
- Against the market: long side 0.50% a year (Sharpe 0.38), short side -0.73% (Sharpe -0.57; positive = its names lagged the market); long share -218%. Raw: long 5.96%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 271% | -0.59% | -0.52 | 0.26 |
| mid | -13% | 0.03% | 0.03 | 0.26 |
| high | -158% | 0.35% | 0.36 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.064% | -29.2% | 1428 |
| SNDK@2004-01-02 |  | 0.063% | -28.6% | 533 |
| WLL@2004-01-02 | WLL | 0.051% | -23.3% | 1435 |
| ASF@2004-01-02 | NSP | -0.050% | 22.8% | 1922 |
| TASR@2004-01-02 | AXON | 0.050% | -22.7% | 1728 |
| CELH@2017-05-24 | CELH | -0.047% | 21.6% | 292 |
| WFR@2004-01-02 | SUNE | -0.047% | 21.6% | 354 |
| GPRO@2014-06-26 | GPRO | 0.047% | -21.3% | 279 |
| NVAX@2004-01-02 | NVAX | 0.046% | -21.0% | 883 |
| PRTA@2012-12-21 | PRTA | -0.045% | 20.3% | 922 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-04-16 | ADTN@2004-01-02 | ADTN | 0.04940 | -9.0% | -0.4426% | 20.2% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01997 | -19.1% | 0.3823% | -17.5% |  |
| 2014-04-15 | ADTN@2004-01-02 | ADTN | 0.08043 | 4.7% | 0.3754% | -17.1% |  |
| 2014-04-17 | SNDK@2004-01-02 | SNDK | 0.03929 | 9.4% | 0.3698% | -16.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00152 | 230.9% | 0.3518% | -16.1% |  |
| 2015-08-06 | RDYN@2006-06-28 | CSII | 0.01672 | -20.9% | -0.3491% | 15.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00174 | 172.2% | -0.3004% | 13.7% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | 0.01027 | 27.9% | 0.2862% | -13.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00185 | 130.4% | 0.2408% | -11.0% |  |
| 2017-02-02 | EGOV@2004-01-02 | EGOV | 0.02642 | -9.0% | -0.2367% | 10.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.45

- Top 1% of name-days: 143% of the gross P&L (27% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -3.73% against -3.89%).
- Against the market: long side -2.47% a year (Sharpe -0.41), short side -1.41% (Sharpe -0.22; positive = its names lagged the market); long share 64%. Raw: long 1.27%, short -5.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | -3.33% | -0.55 | 0.12 |
| mid | 19% | -0.73% | -0.17 | 0.12 |
| high | -4% | 0.18% | 0.04 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZAGG@2009-11-10 | ZAGG | 0.557% | -14.3% | 36 |
| SMAR@2018-04-27 | SMAR | -0.516% | 13.3% | 12 |
| VRA@2010-10-21 | VRA | -0.425% | 10.9% | 13 |
| STGS@2004-01-02 | SSI | -0.412% | 10.6% | 15 |
| KLIC@2004-01-02 | KLIC | -0.409% | 10.5% | 65 |
| SONO@2018-08-02 | SONO | -0.397% | 10.2% | 30 |
| CTRN@2005-05-18 | CTRN | -0.381% | 9.8% | 46 |
| DDS@2004-01-02 | DDS | 0.333% | -8.6% | 72 |
| FRAN@2011-07-22 | FRAN | 0.332% | -8.5% | 4 |
| NVEE@2013-09-30 | NVEE | -0.324% | 8.3% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.10147 | -54.4% | 5.5209% | -14.2% |  |
| 2017-11-14 | KLIC@2004-01-02 | KLIC | -0.17977 | 20.4% | -3.6652% | 9.4% |  |
| 2019-03-13 | VRA@2010-10-21 | VRA | -0.15989 | 21.8% | -3.4897% | 9.0% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.09261 | 33.8% | -3.1302% | 8.1% |  |
| 2015-08-20 | STGS@2004-01-02 | SSI | 0.10387 | -29.3% | -3.0422% | 7.8% |  |
| 2019-03-08 | NVEE@2013-09-30 | NVEE | 0.08472 | -32.3% | -2.7347% | 7.0% |  |
| 2016-12-06 | FRAN@2011-07-22 | FRAN | 0.09417 | 28.8% | 2.7087% | -7.0% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | -0.08815 | 29.8% | -2.6306% | 6.8% |  |
| 2017-05-17 | RRGB@2004-01-02 | RRGB | -0.11249 | 23.1% | -2.5989% | 6.7% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | 0.08493 | -30.5% | -2.5883% | 6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.03 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **68,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
