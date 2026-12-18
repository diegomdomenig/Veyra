# r2_ow1_skill_trade_follow__l8

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); track record L = 8 quarters (variant a).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 18% / -1% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 5.3% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.13 |
| residual Sharpe after momentum and reversal | 0.40 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.10 |
| rank IC x 100 | 0.05 | 0.01 |
| IC t-stat | 0.91 | 0.24 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.39 |
| Sharpe, gross, best-net half-life | 0.27 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.49 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.40** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.40 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | -0.09 | 0.07 | -0.03 | 0.02 | -0.06 | 0.08 | -0.06 | -0.01 | 0.02 | 0.03 | 0.03 | 0.06 | -0.12 | 0.04 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.32 | -0.68% | 0.91% | 7.2% |
| 2 | -0.33 | 0.27 | -0.50% | 0.67% | 5.3% |
| 5 | -0.36 | 0.17 | -0.55% | 0.57% | 4.5% |
| 10 | -0.49 | 0.01 | -0.75% | 0.51% | 4.0% |
| 20 | -0.62 | -0.16 | -0.94% | 0.45% | 3.6% |
| 40 | -0.64 | -0.21 | -0.97% | 0.40% | 3.2% |
| 60 | -0.62 | -0.21 | -0.95% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.03 | 0.03 | 0.02 | 0.01 | 0.03 | 0.02 | 0.01 | 0.00 | -0.01 | -0.03 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.21 | -0.82 | 0.21 | -0.82 | 0.20 | -0.60 |
| 2013 | 0.07 | 1.47 | 0.52 | 1.47 | 0.52 | 1.31 | 0.58 |
| 2014 | 0.28 | 0.70 | -0.18 | 0.70 | -0.18 | 0.66 | -0.01 |
| 2015 | 0.18 | -1.05 | -1.94 | -1.05 | -1.94 | -1.02 | -1.72 |
| 2016 | -0.16 | 0.05 | -0.76 | 0.05 | -0.76 | -0.13 | -0.78 |
| 2017 | -0.41 | -2.35 | -3.09 | -2.35 | -3.09 | -2.35 | -2.93 |
| 2018 | 0.20 | 1.26 | 0.46 | 1.26 | 0.46 | 1.41 | 0.76 |
| 2019 | 0.08 | 1.04 | 0.33 | 1.04 | 0.33 | 0.90 | 0.33 |
| 2020 | 0.17 | 0.88 | 0.29 | 0.88 | 0.29 | 0.67 | 0.19 |
| 2021 | 0.25 | 0.73 | 0.11 | 0.73 | 0.11 | 0.90 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 50% of the gross P&L (18% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.43% against 0.48%).
- Against the market: long side 0.25% a year (Sharpe 0.16), short side 0.22% (Sharpe 0.13; positive = its names lagged the market); long share 54%. Raw: long 8.10%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -81% | -0.39% | -0.39 | 0.34 |
| mid | 98% | 0.47% | 0.46 | 0.37 |
| high | 83% | 0.40% | 0.50 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.070% | 14.4% | 985 |
| GPAC@2015-10-29 | PRPL | -0.064% | -13.3% | 442 |
| DNJR@2018-03-20 | BTBT | -0.060% | -12.5% | 190 |
| CRC@2014-12-01 | CRC | 0.055% | 11.5% | 943 |
| INGN@2014-02-14 | INGN | 0.055% | 11.4% | 1616 |
| ZGNX@2010-11-23 | ZGNX | -0.053% | -11.0% | 1574 |
| LJPC@2004-01-02 | LJPC | -0.053% | -10.9% | 652 |
| GPRE@2006-03-15 | GPRE | -0.052% | -10.7% | 1869 |
| RUBI@2014-04-02 | MGNI | 0.049% | 10.2% | 944 |
| CD@2004-01-02 | CAR | 0.048% | 10.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00229 | 172.2% | -0.3951% | -8.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00251 | 103.9% | 0.2610% | 5.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00152 | 170.8% | -0.2599% | -5.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00237 | 109.7% | -0.2595% | -5.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00248 | 92.5% | -0.2292% | -4.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00237 | 95.9% | 0.2277% | 4.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00255 | 87.3% | 0.2230% | 4.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00249 | 87.7% | 0.2186% | 4.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00202 | 103.9% | 0.2096% | 4.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00233 | -85.4% | 0.1993% | 4.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.08 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **15,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
