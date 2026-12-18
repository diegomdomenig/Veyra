# r2_ow80_activist_sub5__a2_small_rise_hold5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, less liquid half, shares up >= 20% or NEW, first 5 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.27** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.26 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.31 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 51% / 77% |
| rank IC (1 session ahead), mean | 0.0300 |
| IC information ratio, annualised | 4.28 |
| IC t-stat (Newey-West, 10 lags) | 2.52 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.2849 / 5.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.10 |
| Sharpe, net, traded one session later | 1.34 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 6.01% |
| daily turnover | 6.3% |
| cost-model cost a year | 8.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 6.70% / 0.25% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.31 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.53 | 0.40 |
| residual Sharpe after momentum and reversal | 1.26 | 1.36 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.33 |
| rank IC x 100 | 3.00 | 1.68 |
| IC t-stat | 2.52 | 1.17 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.66 |
| Sharpe, gross, best-net half-life | 1.27 | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.10 | 1.19 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.27 | **1.26** | 0.03 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.53 | 0.51 | 0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.04 | 0.02 | 0.07 | -0.05 | 0.00 | -0.03 | -0.01 | 0.15 | -0.11 | -0.12 | -0.02 | -0.08 | 0.01 | 0.06 | 0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.53 | 1.20% | 0.87% | 6.9% |
| 2 | 0.73 | 0.91 | 3.17% | 0.73% | 5.8% |
| 5 | 0.93 | 1.10 | 4.40% | 0.75% | 6.0% |
| 10 | 1.10 | 1.27 | 6.01% | 0.80% | 6.3% |
| 20 | 0.59 | 0.74 | 4.41% | 0.90% | 7.2% |
| 40 | 0.39 | 0.60 | 1.12% | 0.38% | 3.0% |
| 60 | 0.28 | 0.51 | 0.78% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 3.00 | 1.50 | 1.26 | 1.18 | -0.25 | -0.43 | -1.15 | -1.49 | -0.76 | -0.25 | -0.47 | -0.47 | 0.48 | -0.24 | -0.03 | -0.61 | -0.82 | -1.69 | -0.69 | 1.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 5.18 | 1.20 | 1.05 | 0.95 | 0.78 | 1.20 | 1.05 |
| 2023 | 1.02 | 1.48 | 1.27 | -0.44 | -0.92 | 1.48 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.27

- Top 1% of name-days: 37% of the gross P&L (51% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 7.15% against 6.92%).
- Against the market: long side 6.70% a year (Sharpe 1.16), short side 0.25% (Sharpe 0.14; positive = its names lagged the market); long share 96%. Raw: long 5.03%, short 1.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 6.17% | 1.26 | 0.20 |
| mid | 4% | 0.28% | 0.09 | 0.17 |
| high | 7% | 0.48% | 0.39 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RADI@2020-10-05 |  | 4.467% | 64.5% | 153 |
| SVMK@2018-09-26 |  | -1.199% | -17.3% | 172 |
| WRBY@2021-09-29 | WRBY | 1.009% | 14.6% | 150 |
| FRG@2019-11-15 |  | 0.982% | 14.2% | 133 |
| ARNC@2020-04-01 |  | -0.605% | -8.7% | 185 |
| PTCT@2013-06-20 | PTCT | 0.583% | 8.4% | 230 |
| BLKB@2004-07-22 | BLKB | 0.573% | 8.3% | 230 |
| ALLO@2018-10-11 | ALLO | -0.530% | -7.7% | 145 |
| EXTR@2004-01-02 | EXTR | 0.524% | 7.6% | 230 |
| FTDRV@2018-09-13 | FTDR | -0.476% | -6.9% | 230 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-09 | RADI@2020-10-05 | RADI | 0.34262 | 12.3% | 4.2279% | 30.7% |  |
| 2022-11-10 | RADI@2020-10-05 | RADI | 0.34423 | 7.9% | 2.7110% | 19.7% |  |
| 2022-06-21 | ACAD@2004-05-27 | ACAD | 0.04164 | -33.3% | -1.3872% | -10.1% |  |
| 2022-11-15 | RADI@2020-10-05 | RADI | 0.32176 | 4.0% | 1.2969% | 9.4% |  |
| 2022-08-15 | FRG@2019-11-15 | FRG | 0.30907 | 4.1% | 1.2600% | 9.2% |  |
| 2023-02-27 | RADI@2020-10-05 | RADI | 0.06495 | 16.0% | 1.0419% | 7.6% |  |
| 2023-12-05 | EVH@2015-06-05 | EVH | 0.11086 | -9.1% | -1.0089% | -7.3% |  |
| 2023-03-27 | BLKB@2004-07-22 | BLKB | 0.09070 | 10.5% | 0.9567% | 7.0% |  |
| 2023-10-02 | AKRO@2019-06-20 | AKRO | 0.09714 | -9.5% | -0.9228% | -6.7% |  |
| 2022-11-30 | RADI@2020-10-05 | RADI | 0.03621 | 25.3% | 0.9179% | 6.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -70% of the gross P&L (52% of the absolute contributions); top 10 names: 117%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 2.08% against 2.11%).
- Against the market: long side 1.21% a year (Sharpe 0.29), short side 0.90% (Sharpe 0.99; positive = its names lagged the market); long share 58%. Raw: long 0.75%, short 1.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.03% | 0.01 | 0.06 |
| mid | 56% | 1.19% | 0.81 | 0.05 |
| high | 42% | 0.89% | 1.45 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RADI@2020-10-05 | RADI | 3.071% | 145.9% | 46 |
| FRG@2019-11-15 |  | 1.090% | 51.8% | 46 |
| MWA@2006-05-26 | MWA | -0.574% | -27.3% | 63 |
| PCVX@2020-06-12 | PCVX | 0.477% | 22.6% | 33 |
| GES@2004-01-02 | GES | -0.434% | -20.6% | 63 |
| WRBY@2021-09-29 | WRBY | -0.428% | -20.3% | 43 |
| CYBX@2004-01-02 | LIVN | 0.403% | 19.1% | 63 |
| SVMK@2018-09-26 | MNTV | -0.394% | -18.7% | 48 |
| FRSH@2021-09-22 | FRSH | -0.382% | -18.1% | 43 |
| APXT@2019-11-05 | AVPT | -0.365% | -17.3% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-09 | RADI@2020-10-05 | RADI | 0.34363 | 12.3% | 4.2404% | 101.3% |  |
| 2022-11-10 | RADI@2020-10-05 | RADI | 0.34567 | 7.9% | 2.7223% | 65.0% |  |
| 2022-08-15 | FRG@2019-11-15 | FRG | 0.30931 | 4.1% | 1.2610% | 30.1% |  |
| 2023-05-24 | MWA@2006-05-26 | MWA | 0.41354 | -2.9% | -1.2172% | -29.1% |  |
| 2023-02-23 | EVH@2015-06-05 | EVH | 0.10863 | 10.6% | 1.1489% | 27.4% |  |
| 2022-02-15 | CYBX@2004-01-02 | LIVN | 0.38082 | 2.2% | 0.8457% | 20.2% |  |
| 2023-02-28 | BLKB@2004-07-22 | BLKB | 0.32665 | -2.3% | -0.7563% | -18.1% |  |
| 2023-08-28 | AKRO@2019-06-20 | AKRO | 0.13200 | 4.2% | 0.5559% | 13.3% |  |
| 2023-11-21 | WRBY@2021-09-29 | WRBY | 0.11608 | -4.7% | -0.5402% | -12.9% |  |
| 2022-08-16 | FRG@2019-11-15 | FRG | 0.11820 | 4.5% | 0.5292% | 12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.98 | 3.65 | 3.84 |

## Trials

Trials in this window, every evaluation counted: **5,300**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
