# r2_sh13_long_seller_selloff_rebound__lowa1_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: max(-a of d, 0) alone (the latest file's low-shorting half, no price condition), z transform.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.02** |
| Sharpe, gross, unsmoothed | 2.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.91 / 1.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.16 / 2.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 115% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.73 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.79 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 11.3% |
| cost-model cost a year | 4.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.02 | 1.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.02 | 1.88 |
| residual Sharpe after momentum and reversal | 1.91 | 1.82 |
| Sharpe, gross, returns clipped at ±30% | 2.16 | 1.98 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 1.90 | 2.26 |
| P&L t-stat, gross, unsmoothed | 5.01 | 5.21 |
| Sharpe, gross, best-net half-life | 0.91 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.02 | **1.91** | -0.00 | 0.05 | 0.03 |
| unsmoothed (h0) | 2.02 | 1.91 | -0.00 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.22 | -0.19 | 0.09 | -0.06 | -0.04 | -0.02 | -0.16 | -0.03 | 0.24 | -0.01 | -0.02 | 0.08 | 0.03 | -0.01 | 0.16 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.73 | 2.02 | -10.80% | 12.79% | 101.5% |
| 2 | -3.66 | 1.62 | -4.18% | 5.78% | 45.9% |
| 5 | -2.01 | 1.24 | -2.35% | 3.55% | 28.2% |
| 10 | -1.21 | 1.06 | -1.47% | 2.52% | 20.0% |
| 20 | -0.70 | 0.96 | -0.91% | 1.91% | 15.2% |
| 40 | -0.31 | 0.92 | -0.45% | 1.56% | 12.4% |
| 60 | -0.12 | 0.91 | -0.20% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | -0.00 | -0.09 | -0.13 | -0.05 | 0.00 | -0.00 | -0.07 | -0.10 | 0.08 | -0.04 | 0.06 | 0.05 | -0.03 | 0.03 | 0.04 | -0.01 | 0.03 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 3.54 | -9.50 | 3.54 | -9.50 | 1.44 | 0.36 |
| 2013 | 0.05 | 3.07 | -12.13 | 3.07 | -12.13 | 0.97 | -0.47 |
| 2014 | 0.23 | 2.85 | -11.26 | 2.85 | -11.26 | 2.15 | 0.99 |
| 2015 | 0.73 | 3.61 | -9.25 | 3.61 | -9.25 | -0.52 | -1.80 |
| 2016 | 0.12 | 3.18 | -8.84 | 3.18 | -8.84 | 1.49 | 0.27 |
| 2017 | 0.22 | 3.34 | -10.14 | 3.34 | -10.14 | 1.11 | -0.26 |
| 2018 | -0.02 | 0.71 | -12.73 | 0.71 | -12.73 | 1.14 | -0.02 |
| 2019 | -0.10 | 0.10 | -12.00 | 0.10 | -12.00 | 0.02 | -1.06 |
| 2020 | 0.24 | 1.40 | -6.07 | 1.40 | -6.07 | -0.17 | -0.88 |
| 2021 | -0.28 | -0.09 | -10.75 | -0.09 | -10.75 | 1.83 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.02

- Top 1% of name-days: 115% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 2.16 (return a year 2.30% against 2.24%).
- Against the market: long side 1.67% a year (Sharpe 1.85), short side 0.57% (Sharpe 1.19; positive = its names lagged the market); long share 75%. Raw: long 9.55%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.13% | 0.18 | 0.33 |
| mid | 52% | 1.16% | 1.58 | 0.34 |
| high | 42% | 0.95% | 1.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.045% | 2.0% | 1951 |
| TCK@2006-06-29 | TECK | 0.035% | 1.6% | 2434 |
| HP@2004-01-02 | HP | 0.033% | 1.5% | 2517 |
| TGI@2004-01-02 | TGI | -0.031% | -1.4% | 2517 |
| KPTI@2013-11-06 | KPTI | -0.028% | -1.3% | 1699 |
| TTMI@2004-01-02 | TTMI | -0.028% | -1.3% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.028% | 1.3% | 984 |
| YELL@2004-01-02 | YRCW | -0.028% | -1.2% | 1386 |
| EHTH@2006-10-13 | EHTH | -0.027% | -1.2% | 1804 |
| GB@2004-01-02 | ITGR | 0.027% | 1.2% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00062 | 295.4% | 0.1841% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00125 | 140.1% | 0.1751% | 0.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00177 | 86.9% | 0.1537% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00149 | 99.8% | 0.1486% | 0.7% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00196 | 72.7% | 0.1421% | 0.6% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00206 | -67.2% | -0.1382% | -0.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00222 | 59.8% | 0.1330% | 0.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00161 | -74.4% | -0.1198% | -0.5% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | 0.00182 | -64.1% | -0.1167% | -0.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00215 | -54.0% | -0.1158% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.18 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **42,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
