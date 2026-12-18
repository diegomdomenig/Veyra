# r2_sh13_long_seller_selloff_rebound__xea

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3, names with an earnings release on t-4 .. t out (no position; XS19: around releases off-exchange shorting behaves like buying).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.44** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.27 / 1.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.52 / 1.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 138% / 20% / 2% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.16 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.36 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 11.4% |
| cost-model cost a year | 3.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 0.52% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.44 | 1.21 |
| residual Sharpe after momentum and reversal | 1.27 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 1.52 | 1.27 |
| rank IC x 100 | -0.14 | 0.23 |
| IC t-stat | -1.16 | 1.88 |
| P&L t-stat, gross, unsmoothed | 3.65 | 3.61 |
| Sharpe, gross, best-net half-life | 0.99 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.44 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.44 | **1.27** | 0.03 | 0.54 | 0.56 |
| unsmoothed (h0) | 1.44 | 1.27 | 0.03 | 0.54 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.28 | 0.08 | -0.10 | 0.03 | 0.24 | -0.23 | -0.55 | -0.06 | -0.15 | 0.12 | 0.23 | 0.14 | 0.16 | -0.00 | 0.44 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.36 | 1.44 | -6.33% | 9.96% | 79.0% |
| 2 | -0.99 | 1.18 | -2.34% | 4.86% | 38.5% |
| 5 | -0.19 | 1.17 | -0.43% | 2.73% | 21.7% |
| 10 | 0.10 | 1.12 | 0.20% | 1.93% | 15.3% |
| 20 | 0.20 | 0.99 | 0.43% | 1.43% | 11.4% |
| 40 | 0.19 | 0.80 | 0.43% | 1.12% | 8.9% |
| 60 | 0.16 | 0.69 | 0.37% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.24 | -0.23 | -0.11 | 0.07 | 0.02 | -0.06 | -0.06 | 0.07 | 0.08 | 0.11 | -0.06 | -0.12 | 0.03 | 0.07 | 0.01 | -0.09 | -0.22 | -0.26 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 3.25 | -2.00 | 3.25 | -2.00 | 2.18 | 1.33 |
| 2013 | -0.04 | 4.25 | -2.95 | 4.25 | -2.95 | 1.22 | -0.30 |
| 2014 | -0.53 | 0.75 | -4.33 | 0.75 | -4.33 | 0.09 | -0.76 |
| 2015 | 0.11 | 1.06 | -3.60 | 1.06 | -3.60 | -0.92 | -1.68 |
| 2016 | -0.13 | 0.63 | -4.53 | 0.63 | -4.53 | 1.69 | 0.64 |
| 2017 | 0.05 | 2.66 | -3.49 | 2.66 | -3.49 | 1.84 | 0.53 |
| 2018 | -0.11 | 1.06 | -4.33 | 1.06 | -4.33 | 0.48 | -0.58 |
| 2019 | -0.47 | -0.31 | -5.54 | -0.31 | -5.54 | 2.88 | 1.71 |
| 2020 | 0.08 | 2.47 | 0.66 | 2.47 | 0.66 | 1.05 | 0.63 |
| 2021 | -0.28 | 0.48 | -2.67 | 0.48 | -2.67 | 1.19 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.44

- Top 1% of name-days: 138% of the gross P&L (20% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 3.87% against 3.87%).
- Against the market: long side 3.42% a year (Sharpe 1.27), short side 0.45% (Sharpe 0.44; positive = its names lagged the market); long share 88%. Raw: long 11.30%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.56% | 0.47 | 0.33 |
| mid | 43% | 1.66% | 1.23 | 0.34 |
| high | 43% | 1.65% | 1.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.050% | 1.3% | 2317 |
| PCR@2004-01-02 | TPC | 0.046% | 1.2% | 2327 |
| SPWRA@2008-09-30 | SPWR | 0.046% | 1.2% | 2140 |
| LXU@2004-01-02 | LXU | -0.045% | -1.2% | 1472 |
| MXWL@2004-01-02 | MXWL | -0.043% | -1.1% | 850 |
| SLCA@2012-02-01 | SLCA | 0.042% | 1.1% | 1592 |
| VRX@2004-01-02 | BHC | 0.040% | 1.0% | 2317 |
| AA@2016-11-01 | AA | -0.039% | -1.0% | 965 |
| VRAY@2016-03-31 | VRAY | -0.038% | -1.0% | 247 |
| VKTX@2015-04-29 | VKTX | 0.036% | 0.9% | 381 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00251 | 140.1% | 0.3514% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00350 | 99.8% | 0.3491% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00353 | -89.9% | -0.3176% | -0.8% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00312 | 101.1% | 0.3156% | 0.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00394 | 77.5% | 0.3058% | 0.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00330 | 86.9% | 0.2870% | 0.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00321 | 87.3% | 0.2802% | 0.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00511 | -54.0% | -0.2762% | -0.7% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00403 | -65.9% | -0.2651% | -0.7% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00484 | 52.9% | 0.2563% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.02 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **42,982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
