# r2_sh13_long_seller_selloff_rebound__lowa_xea_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: __lowa_ctrl with earnings windows (t-4 .. t) out.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.65** |
| Sharpe, gross, unsmoothed | 1.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.53 / 1.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.82 / 1.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.45 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 8.2% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.65 | 1.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.65 | 1.52 |
| residual Sharpe after momentum and reversal | 1.53 | 1.47 |
| Sharpe, gross, returns clipped at ±30% | 1.82 | 1.67 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 1.76 | 2.21 |
| P&L t-stat, gross, unsmoothed | 4.57 | 4.50 |
| Sharpe, gross, best-net half-life | 0.81 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.65 | **1.53** | 0.01 | 0.05 | 0.02 |
| unsmoothed (h0) | 1.65 | 1.53 | 0.01 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.18 | -0.13 | 0.05 | -0.04 | 0.00 | -0.09 | -0.13 | -0.09 | 0.20 | 0.04 | 0.03 | 0.07 | 0.03 | -0.04 | 0.12 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.45 | 1.65 | -5.29% | 7.00% | 55.5% |
| 2 | -2.48 | 1.11 | -2.83% | 3.84% | 30.5% |
| 5 | -1.24 | 0.96 | -1.44% | 2.31% | 18.3% |
| 10 | -0.74 | 0.92 | -0.88% | 1.72% | 13.7% |
| 20 | -0.40 | 0.87 | -0.50% | 1.36% | 10.8% |
| 40 | -0.14 | 0.85 | -0.20% | 1.13% | 9.0% |
| 60 | -0.04 | 0.81 | -0.06% | 1.04% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.01 | -0.09 | -0.08 | -0.05 | -0.02 | -0.05 | -0.09 | -0.04 | 0.01 | 0.06 | 0.06 | 0.01 | 0.05 | 0.02 | 0.05 | 0.01 | -0.01 | -0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.31 | -5.42 | 1.31 | -5.42 | 0.93 | -0.05 |
| 2013 | 0.06 | 2.81 | -5.42 | 2.81 | -5.42 | 0.90 | -0.24 |
| 2014 | 0.47 | 3.65 | -3.35 | 3.65 | -3.35 | 2.13 | 1.22 |
| 2015 | 0.49 | 2.61 | -3.96 | 2.61 | -3.96 | -0.77 | -1.73 |
| 2016 | 0.09 | 1.54 | -4.80 | 1.54 | -4.80 | 1.43 | 0.43 |
| 2017 | -0.08 | 2.55 | -5.40 | 2.55 | -5.40 | 0.65 | -0.43 |
| 2018 | 0.14 | 1.88 | -4.40 | 1.88 | -4.40 | 1.34 | 0.42 |
| 2019 | 0.24 | -0.35 | -6.56 | -0.35 | -6.56 | 0.17 | -0.75 |
| 2020 | 0.16 | 0.90 | -3.08 | 0.90 | -3.08 | -0.01 | -0.64 |
| 2021 | -0.19 | 1.02 | -4.14 | 1.02 | -4.14 | 1.56 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.65

- Top 1% of name-days: 106% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.82 (return a year 2.08% against 1.96%).
- Against the market: long side 1.32% a year (Sharpe 1.38), short side 0.64% (Sharpe 1.11; positive = its names lagged the market); long share 68%. Raw: long 9.20%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.09% | -0.11 | 0.33 |
| mid | 46% | 0.89% | 1.17 | 0.34 |
| high | 59% | 1.16% | 1.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.042% | 2.1% | 2120 |
| HP@2004-01-02 | HP | 0.035% | 1.8% | 2317 |
| ESPR@2013-06-26 | ESPR | -0.035% | -1.8% | 1622 |
| LXU@2004-01-02 | LXU | -0.033% | -1.7% | 1472 |
| YELL@2004-01-02 | YRCW | -0.031% | -1.6% | 1276 |
| SLCA@2012-02-01 | SLCA | 0.029% | 1.5% | 1598 |
| SNCR@2006-06-15 | SNCR | -0.029% | -1.5% | 1508 |
| DLPH@2017-12-05 |  | 0.028% | 1.4% | 428 |
| TCK@2006-06-29 | TECK | 0.027% | 1.4% | 2434 |
| ACV@2004-01-02 | SBH | 0.026% | 1.3% | 2317 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00202 | 101.1% | 0.2044% | 1.0% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00265 | -67.2% | -0.1780% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00194 | 91.1% | 0.1763% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00189 | -89.9% | -0.1698% | -0.9% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00118 | 140.1% | 0.1653% | 0.8% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00296 | -54.0% | -0.1597% | -0.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00240 | -62.3% | -0.1497% | -0.8% |  |
| 2015-07-27 | RJET@2004-05-27 | RJET | 0.00260 | -55.6% | -0.1446% | -0.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00181 | -74.4% | -0.1350% | -0.7% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00221 | 59.8% | 0.1319% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.24 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **43,584**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
