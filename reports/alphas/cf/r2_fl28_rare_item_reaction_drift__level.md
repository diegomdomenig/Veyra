# r2_fl28_rare_item_reaction_drift__level

FL28 diagnostic: the rarity rank alone, u - 0.5 summed over non-earnings 8-Ks (no reaction), held sessions t0+1 .. t0+10: do rare-item filers drift up and routine ones down whatever the reaction?.

Family FL, catalogue idea FL28; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.60 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.05 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.00 / -0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 737% / 15% / 1016% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.89 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.46 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -1.48 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.59% / 0.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.30 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.60 | -0.36 |
| residual Sharpe after momentum and reversal | 0.05 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.29 |
| rank IC x 100 | -0.13 | -0.03 |
| IC t-stat | -0.54 | -0.11 |
| P&L t-stat, gross, unsmoothed | -0.89 | -0.56 |
| Sharpe, gross, best-net half-life | -0.19 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.75 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.03 | **0.05** | -0.03 | 0.01 | 0.02 |
| unsmoothed (h0) | -0.60 | -0.58 | -0.04 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.18 | -0.02 | 0.19 | -0.05 | 0.04 | -0.16 | 0.00 | 0.16 | -0.12 | -0.12 | -0.29 | -0.10 | -0.23 | 0.11 | 0.18 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.89 | -0.60 | -4.37% | 3.21% | 25.4% |
| 2 | -2.00 | -0.19 | -2.87% | 2.34% | 18.6% |
| 5 | -1.46 | 0.03 | -2.01% | 1.80% | 14.3% |
| 10 | -1.15 | 0.00 | -1.55% | 1.31% | 10.4% |
| 20 | -0.97 | -0.12 | -1.31% | 0.90% | 7.1% |
| 40 | -0.84 | -0.19 | -1.13% | 0.63% | 5.0% |
| 60 | -0.85 | -0.29 | -1.17% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.22 | -0.13 | -0.07 | -0.02 | -0.09 | -0.07 | 0.03 | -0.08 | -0.10 | -0.02 | -0.03 | -0.12 | -0.14 | -0.08 | 0.02 | 0.02 | -0.01 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.11 | -0.39 | -1.88 | -0.99 | -3.24 | -1.73 | -2.37 |
| 2023 | -0.16 | 0.44 | -1.04 | -0.20 | -2.52 | 1.45 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.03

- Top 1% of name-days: 737% of the gross P&L (15% of the absolute contributions); top 10 names: 1016%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.04%).
- Against the market: long side -0.42% a year (Sharpe -0.40), short side 0.49% (Sharpe 0.39; positive = its names lagged the market); long share -579%. Raw: long 0.48%, short -0.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1677% | 0.61% | 0.65 | 0.32 |
| mid | -905% | -0.33% | -0.37 | 0.32 |
| high | -672% | -0.24% | -0.30 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.240% | 660.8% | 314 |
| GBT@2015-08-12 |  | -0.182% | -501.6% | 210 |
| PSAC@2020-09-02 | FFIE | 0.166% | 457.3% | 20 |
| VRX@2004-01-02 | BHC | 0.144% | 397.9% | 478 |
| MAXR@2017-10-10 |  | -0.141% | -387.4% | 355 |
| CUTR@2004-03-31 | CUTR | 0.133% | 366.7% | 461 |
| APPY@2007-08-28 | RIOT | 0.131% | 359.4% | 421 |
| ICPT@2012-10-11 |  | -0.129% | -355.9% | 482 |
| ZYME@2017-04-28 | ZYME | 0.121% | 333.0% | 501 |
| TALO@2018-05-10 | TALO | -0.114% | -313.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00230 | 124.8% | -0.2875% | -398.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00073 | 259.7% | 0.1907% | 264.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00233 | 68.4% | 0.1591% | 220.3% |  |
| 2022-08-04 | GBT@2015-08-12 | GBT | -0.00345 | 41.4% | -0.1428% | -197.8% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00282 | -44.3% | 0.1251% | 173.3% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | 0.00211 | 54.0% | 0.1142% | 158.2% |  |
| 2022-08-05 | GBT@2015-08-12 | GBT | -0.00344 | 33.0% | -0.1137% | -157.5% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00184 | 60.7% | 0.1119% | 155.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00128 | -83.1% | -0.1066% | -147.7% | yes |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00192 | -54.4% | 0.1045% | 144.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.60

- Top 1% of name-days: -3% of the gross P&L (18% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -0.94% against -0.91%).
- Against the market: long side -0.54% a year (Sharpe -0.41), short side -0.31% (Sharpe -0.21; positive = its names lagged the market); long share 64%. Raw: long 0.33%, short -1.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | 0.32% | 0.30 | 0.32 |
| mid | 126% | -1.15% | -1.10 | 0.32 |
| high | 9% | -0.08% | -0.08 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TALO@2018-05-10 | TALO | -0.188% | 20.6% | 501 |
| APPY@2007-08-28 | RIOT | 0.162% | -17.8% | 421 |
| PSAC@2020-09-02 | FFIE | 0.152% | -16.6% | 20 |
| GBT@2015-08-12 |  | -0.137% | 15.0% | 210 |
| MSTR@2004-01-02 | MSTR | -0.131% | 14.3% | 501 |
| NFE@2019-01-31 | NFE | 0.125% | -13.7% | 501 |
| PLUG@2004-01-02 | PLUG | 0.120% | -13.2% | 482 |
| VRX@2004-01-02 | BHC | 0.119% | -13.1% | 478 |
| NVAX@2004-01-02 | NVAX | 0.119% | -13.0% | 501 |
| TDSC@2004-01-02 | DDD | 0.118% | -12.9% | 458 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00184 | 124.8% | -0.2302% | 12.7% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00269 | 69.4% | 0.1868% | -10.3% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00271 | 60.7% | 0.1643% | -9.1% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00316 | 50.6% | 0.1602% | -8.8% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | 0.00292 | -45.6% | -0.1334% | 7.3% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00237 | -54.4% | 0.1289% | -7.1% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | 0.00222 | 55.7% | 0.1239% | -6.8% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00167 | 68.4% | 0.1143% | -6.3% |  |
| 2022-08-04 | GBT@2015-08-12 | GBT | -0.00268 | 41.4% | -0.1112% | 6.1% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | 0.00246 | -44.4% | -0.1095% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.23 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **1,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
