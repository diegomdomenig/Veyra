# r2_pr2_lowrisk_short_leg_kink__smax

Only the SMAX hinge (kink at 0.8).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.23 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 13% / -13% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -0.91 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0030 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 1.56% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.78 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.17 | 0.07 |
| residual Sharpe after momentum and reversal | 1.23 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.86 |
| rank IC x 100 | -0.30 | -0.09 |
| IC t-stat | -0.91 | -0.34 |
| P&L t-stat, gross, unsmoothed | -0.28 | 0.13 |
| Sharpe, gross, best-net half-life | 0.63 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **1.23** | -0.46 | 0.12 | 0.60 |
| unsmoothed (h0) | -0.17 | -0.24 | -0.07 | 0.32 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.45 | 0.30 | -0.16 | -0.07 | -0.05 | 0.28 | -0.67 | -0.19 | 0.04 | -0.45 | 0.16 | 0.19 | 0.10 | 0.11 | -0.05 | 0.72 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | -0.17 | -3.94% | 3.27% | 25.9% |
| 2 | -0.91 | -0.06 | -2.31% | 1.90% | 15.1% |
| 5 | -0.58 | 0.08 | -1.47% | 1.43% | 11.3% |
| 10 | -0.26 | 0.28 | -0.68% | 1.15% | 9.1% |
| 20 | 0.03 | 0.44 | 0.07% | 0.93% | 7.3% |
| 40 | 0.14 | 0.46 | 0.42% | 0.76% | 6.0% |
| 60 | 0.34 | 0.63 | 1.09% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.17 | -0.10 | -0.12 | -0.18 | -0.09 | -0.14 | -0.30 | -0.05 | -0.05 | 0.00 | -0.02 | 0.04 | -0.02 | 0.09 | 0.25 | 0.20 | 0.14 | 0.18 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.39 | 0.25 | -0.02 | -0.97 | -2.24 | 0.25 | -0.02 |
| 2023 | 0.80 | 1.09 | 0.77 | 1.05 | -0.65 | 1.09 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 64% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.17% against 2.04%).
- Against the market: long side 0.44% a year (Sharpe 0.27), short side 1.56% (Sharpe 0.79; positive = its names lagged the market); long share 22%. Raw: long 1.27%, short 0.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.62% | -0.47 | 0.33 |
| mid | 57% | 1.15% | 0.93 | 0.33 |
| high | 74% | 1.51% | 0.95 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.173% | 8.5% | 81 |
| NFE@2019-01-31 | NFE | -0.172% | -8.5% | 476 |
| ZNTL@2020-04-03 | ZNTL | 0.151% | 7.4% | 434 |
| TPTX@2019-04-17 |  | -0.147% | -7.2% | 168 |
| HYFM@2020-12-10 | HYFM | -0.144% | -7.1% | 100 |
| VRT@2020-02-10 | VRT | -0.133% | -6.5% | 501 |
| GRPN@2011-11-04 | GRPN | 0.129% | 6.3% | 376 |
| FHC@2007-07-09 | VERU | 0.119% | 5.9% | 141 |
| SHLS@2021-01-27 | SHLS | -0.116% | -5.7% | 434 |
| DMYI@2021-01-04 | IONQ | -0.115% | -5.6% | 372 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00156 | 259.7% | 0.4059% | 10.0% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00235 | 118.4% | -0.2780% | -6.9% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00629 | -35.0% | 0.2204% | 5.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00208 | 97.0% | -0.2020% | -5.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00132 | 135.8% | 0.1798% | 4.4% |  |
| 2023-06-28 | RTP@2020-11-09 | JOBY | -0.00415 | 40.2% | -0.1668% | -4.1% |  |
| 2022-04-08 | ZNTL@2020-04-03 | ZNTL | -0.00519 | -30.0% | 0.1558% | 3.8% |  |
| 2023-01-23 | CPRX@2006-11-08 | CPRX | -0.00524 | -29.0% | 0.1521% | 3.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00055 | 268.1% | -0.1473% | -3.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00115 | 124.8% | -0.1435% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 480% of the gross P&L (12% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against -0.42%).
- Against the market: long side -0.60% a year (Sharpe -0.40), short side 0.20% (Sharpe 0.07; positive = its names lagged the market); long share 149%. Raw: long 0.22%, short -0.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 395% | -1.67% | -1.47 | 0.33 |
| mid | -375% | 1.58% | 1.37 | 0.33 |
| high | 80% | -0.34% | -0.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.232% | 55.0% | 501 |
| TGTX@2013-05-30 | TGTX | -0.128% | 30.4% | 416 |
| MARA@2014-07-28 | MARA | -0.119% | 28.2% | 481 |
| IMGN@2004-01-02 | IMGN | -0.109% | 25.8% | 210 |
| RETA@2016-05-26 |  | 0.103% | -24.5% | 439 |
| BBBY@2004-01-02 | BBBY | -0.099% | 23.4% | 190 |
| GRPN@2011-11-04 | GRPN | 0.092% | -21.8% | 376 |
| PTON@2019-09-26 | PTON | 0.089% | -21.0% | 480 |
| PRTA@2012-12-21 | PRTA | -0.087% | 20.6% | 501 |
| JWS@2020-07-06 | CANO | 0.086% | -20.5% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00140 | 268.1% | -0.3764% | 44.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00158 | 135.8% | -0.2146% | 25.5% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00189 | 82.5% | -0.1560% | 18.6% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00121 | 118.4% | -0.1430% | 17.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00163 | 87.5% | -0.1428% | 17.0% |  |
| 2023-09-26 | ICPT@2004-01-02 | ICPT | -0.00179 | 79.2% | -0.1418% | 16.9% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00206 | 65.7% | -0.1351% | 16.1% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00168 | 69.4% | -0.1170% | 13.9% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00153 | 75.9% | -0.1161% | 13.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00041 | 259.7% | 0.1073% | -12.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.41 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
