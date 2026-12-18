# r2_sh13_long_seller_selloff_rebound__rank

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3, rank transform in place of z.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 116% / 12% / 5% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.30 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 10.8% |
| cost-model cost a year | 3.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 0.93 |
| residual Sharpe after momentum and reversal | 0.86 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 0.99 |
| rank IC x 100 | -0.05 | 0.22 |
| IC t-stat | -0.46 | 1.85 |
| P&L t-stat, gross, unsmoothed | 3.08 | 2.87 |
| Sharpe, gross, best-net half-life | 0.64 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **0.86** | 0.01 | 0.40 | 0.61 |
| unsmoothed (h0) | 1.15 | 0.86 | 0.01 | 0.40 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.21 | -0.06 | -0.07 | 0.05 | 0.15 | -0.54 | -0.40 | -0.19 | -0.21 | 0.23 | 0.28 | 0.21 | 0.21 | -0.13 | 0.51 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.30 | 1.15 | -6.35% | 8.32% | 66.0% |
| 2 | -1.52 | 1.05 | -3.13% | 5.04% | 40.0% |
| 5 | -0.81 | 0.99 | -1.67% | 3.44% | 27.3% |
| 10 | -0.39 | 0.99 | -0.78% | 2.55% | 20.2% |
| 20 | -0.16 | 0.89 | -0.33% | 1.94% | 15.4% |
| 40 | -0.06 | 0.74 | -0.12% | 1.54% | 12.2% |
| 60 | -0.03 | 0.64 | -0.07% | 1.37% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.09 | -0.18 | -0.12 | 0.03 | 0.03 | -0.04 | -0.14 | 0.08 | 0.14 | 0.07 | -0.05 | -0.05 | 0.07 | 0.09 | 0.03 | -0.08 | -0.11 | -0.08 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 3.84 | -3.15 | 3.84 | -3.15 | 2.59 | 1.92 |
| 2013 | -0.00 | 3.15 | -5.40 | 3.15 | -5.40 | 0.73 | -0.57 |
| 2014 | -0.06 | 1.10 | -5.23 | 1.10 | -5.23 | 0.42 | -0.42 |
| 2015 | 0.24 | 1.15 | -4.67 | 1.15 | -4.67 | -1.58 | -2.17 |
| 2016 | -0.35 | 0.30 | -5.76 | 0.30 | -5.76 | 1.52 | 0.57 |
| 2017 | 0.19 | 2.45 | -5.24 | 2.45 | -5.24 | 1.00 | -0.04 |
| 2018 | 0.02 | 1.21 | -5.29 | 1.21 | -5.29 | -0.07 | -0.94 |
| 2019 | -0.49 | -1.07 | -7.56 | -1.07 | -7.56 | 2.79 | 1.87 |
| 2020 | -0.08 | 1.90 | -0.17 | 1.90 | -0.17 | 0.26 | -0.10 |
| 2021 | -0.34 | -0.01 | -3.52 | -0.01 | -3.52 | 0.59 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 116% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.30% against 2.22%).
- Against the market: long side 1.78% a year (Sharpe 1.03), short side 0.45% (Sharpe 0.65; positive = its names lagged the market); long share 80%. Raw: long 9.66%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.37% | 0.44 | 0.33 |
| mid | 42% | 0.93% | 0.99 | 0.34 |
| high | 42% | 0.93% | 1.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.029% | 1.3% | 1734 |
| SGMS@2004-01-02 | SGMS | -0.028% | -1.2% | 2517 |
| VRX@2004-01-02 | BHC | 0.028% | 1.2% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.026% | 1.2% | 1904 |
| NWL@2004-01-02 | NWL | 0.025% | 1.1% | 2517 |
| GES@2004-01-02 | GES | 0.024% | 1.1% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.024% | -1.1% | 542 |
| FTI@2004-01-02 | FTI | 0.024% | 1.1% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.024% | -1.1% | 2204 |
| MUR@2004-01-02 | MUR | 0.024% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00094 | 295.4% | 0.2790% | 1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00136 | 140.1% | 0.1900% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00118 | 124.5% | 0.1470% | 0.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00144 | 101.1% | 0.1459% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00140 | 99.8% | 0.1393% | 0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00141 | -89.9% | -0.1271% | -0.6% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1234% | -0.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00128 | 87.3% | 0.1114% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00070 | 151.2% | -0.1063% | -0.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00116 | 87.7% | 0.1020% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.09 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **41,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
