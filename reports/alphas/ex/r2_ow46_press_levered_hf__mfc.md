# r2_ow46_press_levered_hf__mfc

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; contrast: ORTH(HP[HF, LEV]) - ORTH(HP[MF]) (variant b).

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.33** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.29 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.29 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 15% / 2% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.04 |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -2.04 |
| annual return, net of 5 bps | -1.94% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / -0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.33 | -0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.33 | -0.16 |
| residual Sharpe after momentum and reversal | -0.29 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.12 |
| rank IC x 100 | -0.08 | -0.09 |
| IC t-stat | -1.13 | -0.99 |
| P&L t-stat, gross, unsmoothed | -0.96 | -0.46 |
| Sharpe, gross, best-net half-life | -0.55 | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 | -0.92 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.33 | **-0.29** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | -0.33 | -0.29 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.10 | 0.01 | 0.05 | -0.09 | -0.00 | 0.04 | -0.08 | 0.04 | 0.12 | 0.10 | 0.13 | 0.05 | -0.14 | 0.06 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.04 | -0.33 | -6.39% | 5.62% | 44.6% |
| 2 | -2.43 | -0.53 | -3.83% | 2.75% | 21.9% |
| 5 | -1.96 | -0.56 | -3.11% | 1.97% | 15.6% |
| 10 | -1.64 | -0.56 | -2.66% | 1.50% | 11.9% |
| 20 | -1.43 | -0.59 | -2.35% | 1.12% | 8.9% |
| 40 | -1.23 | -0.58 | -2.07% | 0.85% | 6.8% |
| 60 | -1.13 | -0.55 | -1.94% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.11 | -0.08 | -0.13 | -0.08 | -0.04 | -0.08 | -0.09 | -0.08 | -0.03 | 0.00 | 0.01 | -0.03 | -0.02 | -0.01 | -0.01 | -0.03 | 0.02 | -0.00 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.61 | -3.41 | 1.61 | -3.41 | -0.16 | -1.00 |
| 2013 | -0.36 | -2.03 | -7.37 | -2.03 | -7.37 | -1.77 | -2.64 |
| 2014 | -0.06 | -0.07 | -4.05 | -0.07 | -4.05 | -0.18 | -0.89 |
| 2015 | 0.15 | 0.29 | -3.69 | 0.29 | -3.69 | 0.01 | -0.57 |
| 2016 | -0.03 | 0.30 | -3.29 | 0.30 | -3.29 | 0.09 | -0.58 |
| 2017 | -0.13 | 0.04 | -4.00 | 0.04 | -4.00 | -0.04 | -0.69 |
| 2018 | -0.18 | -0.28 | -4.25 | -0.28 | -4.25 | -1.35 | -1.88 |
| 2019 | 0.16 | -0.20 | -3.51 | -0.20 | -3.51 | -1.80 | -2.32 |
| 2020 | 0.12 | -0.61 | -3.42 | -0.61 | -3.42 | -1.44 | -1.91 |
| 2021 | -0.47 | -1.84 | -5.01 | -1.84 | -5.01 | 0.75 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.33

- Top 1% of name-days: 96% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.44% against -0.52%).
- Against the market: long side -0.24% a year (Sharpe -0.19), short side -0.28% (Sharpe -0.20; positive = its names lagged the market); long share 47%. Raw: long 7.64%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.07% | -0.06 | 0.37 |
| mid | 103% | -0.54% | -0.47 | 0.34 |
| high | -16% | 0.08% | 0.11 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.069% | 13.3% | 1946 |
| XON@2013-08-08 |  | 0.057% | -10.9% | 1338 |
| TLRY@2018-07-19 | TLRY | -0.052% | 9.9% | 583 |
| ZGNX@2010-11-23 | ZGNX | 0.051% | -9.9% | 1569 |
| APA@2004-01-02 | APA | -0.044% | 8.5% | 2496 |
| AXSM@2015-11-19 | AXSM | 0.042% | -8.1% | 690 |
| AXK@2004-01-02 | AXDX | 0.040% | -7.7% | 1297 |
| MGNX@2013-10-10 | MGNX | -0.035% | 6.7% | 1737 |
| MRNA@2018-12-07 | MRNA | 0.034% | -6.6% | 520 |
| MPET@2004-01-02 | TELL | -0.034% | 6.6% | 517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00166 | 295.4% | -0.4913% | 9.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00176 | 172.2% | 0.3030% | -5.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00194 | 151.2% | 0.2940% | -5.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00205 | 130.4% | -0.2669% | 5.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00195 | 114.4% | -0.2227% | 4.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00182 | 121.7% | -0.2209% | 4.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00147 | 145.0% | -0.2133% | 4.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00171 | 106.0% | 0.1814% | -3.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00189 | 88.3% | -0.1667% | 3.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00182 | 89.7% | 0.1632% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.06 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **41,176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
