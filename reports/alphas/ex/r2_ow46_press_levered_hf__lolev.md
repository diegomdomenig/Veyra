# r2_ow46_press_levered_hf__lolev

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; only HF filers in the bottom third of LEV (leverage test).

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 16% / 13% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.66 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.72 |
| residual Sharpe after momentum and reversal | 1.03 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.74 |
| rank IC x 100 | 0.14 | 0.17 |
| IC t-stat | 1.79 | 1.82 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.26 |
| Sharpe, gross, best-net half-life | 0.30 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.30 |
| best-net half-life | 40 | 10 |
| style R² | 0.11 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **1.03** | -0.02 | -0.11 | 0.03 |
| unsmoothed (h0) | 0.86 | 1.03 | -0.02 | -0.11 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.11 | 0.04 | -0.04 | 0.04 | 0.26 | 0.06 | 0.15 | 0.06 | -0.12 | -0.14 | -0.18 | -0.16 | 0.13 | 0.11 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 0.86 | -3.90% | 5.68% | 45.1% |
| 2 | -0.71 | 0.61 | -1.65% | 2.81% | 22.3% |
| 5 | -0.48 | 0.50 | -1.12% | 2.01% | 15.9% |
| 10 | -0.33 | 0.46 | -0.75% | 1.53% | 12.2% |
| 20 | -0.26 | 0.36 | -0.59% | 1.17% | 9.3% |
| 40 | -0.17 | 0.30 | -0.41% | 0.86% | 6.8% |
| 60 | -0.24 | 0.18 | -0.59% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.09 | 0.03 | 0.09 | 0.08 | 0.05 | 0.01 | 0.03 | 0.06 | -0.00 | 0.04 | 0.01 | 0.05 | 0.01 | -0.06 | -0.07 | -0.07 | -0.05 | -0.05 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 1.06 | -3.04 | 1.06 | -3.04 | -0.06 | -0.86 |
| 2013 | -0.09 | -0.71 | -5.29 | -0.71 | -5.29 | -1.13 | -1.89 |
| 2014 | 0.40 | 2.60 | -0.45 | 2.60 | -0.45 | 1.97 | 1.45 |
| 2015 | 0.26 | 1.21 | -1.01 | 1.21 | -1.01 | 1.35 | 0.95 |
| 2016 | -0.16 | 0.99 | -1.03 | 0.99 | -1.03 | -0.01 | -0.48 |
| 2017 | 0.03 | 0.35 | -2.85 | 0.35 | -2.85 | -0.03 | -0.68 |
| 2018 | 0.20 | 1.08 | -2.05 | 1.08 | -2.05 | 0.44 | -0.16 |
| 2019 | 0.49 | 1.65 | -1.14 | 1.65 | -1.14 | 0.64 | 0.11 |
| 2020 | -0.01 | -0.69 | -2.31 | -0.69 | -2.31 | -0.02 | -0.30 |
| 2021 | 0.30 | 2.05 | -0.39 | 2.05 | -0.39 | -0.44 | -0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 48% of the gross P&L (16% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.00% against 2.03%).
- Against the market: long side 1.58% a year (Sharpe 0.87), short side 0.45% (Sharpe 0.23; positive = its names lagged the market); long share 78%. Raw: long 9.46%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.01% | 0.82 | 0.33 |
| mid | 36% | 0.73% | 0.54 | 0.35 |
| high | 14% | 0.29% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.088% | 4.3% | 1590 |
| ZGNX@2010-11-23 | ZGNX | 0.068% | 3.3% | 1506 |
| AGIO@2013-07-24 | AGIO | 0.057% | 2.8% | 1863 |
| BCRX@2004-01-02 | BCRX | 0.049% | 2.4% | 924 |
| RETA@2016-05-26 | RETA | -0.044% | -2.2% | 830 |
| ITMN@2004-01-02 |  | 0.042% | 2.1% | 690 |
| EBIX@2004-01-02 | EBIX | 0.041% | 2.0% | 2265 |
| APLS@2017-11-09 | APLS | -0.041% | -2.0% | 584 |
| AIMT@2015-08-06 |  | -0.041% | -2.0% | 924 |
| IMGN@2004-01-02 | IMGN | 0.041% | 2.0% | 1317 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00277 | 193.5% | 0.5357% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00190 | 170.8% | 0.3238% | 1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00086 | 295.4% | -0.2528% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2518% | -1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00294 | 85.3% | -0.2508% | -1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00206 | 119.6% | 0.2468% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00167 | 146.0% | 0.2442% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00141 | 171.6% | -0.2414% | -1.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00261 | 86.9% | 0.2271% | 1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00217 | 103.9% | 0.2253% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.04 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **41,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
