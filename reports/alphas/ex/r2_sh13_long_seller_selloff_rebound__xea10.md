# r2_sh13_long_seller_selloff_rebound__xea10

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3, names with an earnings release on t-9 .. t out (window plateau).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.61** |
| Sharpe, gross, unsmoothed | 1.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.51 / 1.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.69 / 1.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 21% / -4% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.07 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 10.7% |
| cost-model cost a year | 3.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.60% / 0.51% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.61 | 1.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.61 | 1.37 |
| residual Sharpe after momentum and reversal | 1.51 | 1.30 |
| Sharpe, gross, returns clipped at ±30% | 1.69 | 1.43 |
| rank IC x 100 | -0.08 | 0.26 |
| IC t-stat | -0.69 | 2.09 |
| P&L t-stat, gross, unsmoothed | 4.09 | 4.09 |
| Sharpe, gross, best-net half-life | 1.00 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.24 |
| best-net half-life | 20 | 20 |
| style R² | 0.42 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.61 | **1.51** | 0.01 | 0.54 | 0.52 |
| unsmoothed (h0) | 1.61 | 1.51 | 0.01 | 0.54 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.28 | 0.08 | -0.10 | 0.03 | 0.23 | -0.27 | -0.53 | -0.07 | -0.15 | 0.14 | 0.24 | 0.14 | 0.16 | -0.02 | 0.42 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | 1.61 | -5.81% | 10.08% | 80.0% |
| 2 | -0.83 | 1.36 | -1.96% | 4.93% | 39.1% |
| 5 | -0.06 | 1.27 | -0.13% | 2.56% | 20.3% |
| 10 | 0.18 | 1.18 | 0.36% | 1.82% | 14.4% |
| 20 | 0.24 | 1.00 | 0.50% | 1.35% | 10.7% |
| 40 | 0.20 | 0.80 | 0.45% | 1.06% | 8.4% |
| 60 | 0.15 | 0.67 | 0.34% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.22 | -0.18 | -0.05 | 0.12 | 0.06 | -0.06 | -0.03 | 0.08 | 0.07 | 0.12 | -0.07 | -0.17 | -0.00 | 0.05 | -0.02 | -0.10 | -0.18 | -0.22 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 3.63 | -1.25 | 3.63 | -1.25 | 2.52 | 1.69 |
| 2013 | -0.05 | 4.09 | -2.54 | 4.09 | -2.54 | 1.11 | -0.31 |
| 2014 | -0.48 | 0.68 | -4.03 | 0.68 | -4.03 | -0.07 | -0.85 |
| 2015 | 0.20 | 0.91 | -3.48 | 0.91 | -3.48 | -0.91 | -1.62 |
| 2016 | -0.08 | 1.03 | -4.01 | 1.03 | -4.01 | 1.68 | 0.69 |
| 2017 | 0.06 | 3.02 | -2.89 | 3.02 | -2.89 | 1.73 | 0.45 |
| 2018 | 0.10 | 1.10 | -4.10 | 1.10 | -4.10 | 0.22 | -0.83 |
| 2019 | -0.51 | 0.04 | -4.51 | 0.04 | -4.51 | 3.05 | 1.92 |
| 2020 | 0.07 | 2.64 | 0.83 | 2.64 | 0.83 | 1.20 | 0.77 |
| 2021 | -0.15 | 0.84 | -2.29 | 0.84 | -2.29 | 1.18 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.61

- Top 1% of name-days: 124% of the gross P&L (21% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.69 (return a year 4.50% against 4.52%).
- Against the market: long side 3.79% a year (Sharpe 1.33), short side 0.73% (Sharpe 0.64; positive = its names lagged the market); long share 84%. Raw: long 11.67%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.89% | 0.67 | 0.33 |
| mid | 38% | 1.73% | 1.21 | 0.34 |
| high | 42% | 1.90% | 1.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRAY@2016-03-31 | VRAY | -0.063% | -1.4% | 227 |
| LXU@2004-01-02 | LXU | -0.057% | -1.3% | 1352 |
| PCR@2004-01-02 | TPC | 0.057% | 1.3% | 2137 |
| SPWRA@2008-09-30 | SPWR | 0.052% | 1.1% | 1955 |
| AA@2016-11-01 | AA | -0.046% | -1.0% | 885 |
| MXWL@2004-01-02 | MXWL | -0.046% | -1.0% | 800 |
| AVAN@2008-04-07 | CLDX | -0.045% | -1.0% | 768 |
| HAL@2004-01-02 | HAL | -0.044% | -1.0% | 2117 |
| GEB@2004-01-02 | INO | 0.044% | 1.0% | 1089 |
| MM@2012-03-29 | MM | -0.043% | -1.0% | 220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00886 | -54.0% | -0.4784% | -1.1% |  |
| 2018-08-09 | MHLD@2008-05-06 | MHLD | 0.00985 | -41.3% | -0.4072% | -0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00353 | 99.8% | 0.3520% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00251 | 140.1% | 0.3517% | 0.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00432 | 77.5% | 0.3347% | 0.7% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00688 | -48.0% | -0.3303% | -0.7% |  |
| 2014-05-08 | MM@2012-03-29 | MM | 0.00886 | -37.2% | -0.3296% | -0.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00358 | -89.9% | -0.3215% | -0.7% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00316 | 101.1% | 0.3198% | 0.7% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | 0.00709 | 42.9% | 0.3039% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.02 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **43,486**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
