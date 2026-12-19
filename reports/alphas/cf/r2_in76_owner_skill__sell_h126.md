# r2_in76_owner_skill__sell_h126

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 126; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); sales only; score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.55** |
| Sharpe, gross, unsmoothed | -0.83 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.57 / -0.87 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.79 / -1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 159% / 20% / -37% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -0.59 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0074 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / -0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.55 | -0.98 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.83 | -1.13 |
| residual Sharpe after momentum and reversal | -0.57 | -1.19 |
| Sharpe, gross, returns clipped at ±30% | -0.79 | -1.21 |
| rank IC x 100 | -0.19 | -0.43 |
| IC t-stat | -0.59 | -1.66 |
| P&L t-stat, gross, unsmoothed | -1.11 | -1.55 |
| Sharpe, gross, best-net half-life | -0.55 | -0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -1.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.55 | **-0.57** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.83 | -0.87 | 0.05 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.04 | 0.00 | -0.05 | 0.04 | 0.09 | -0.05 | 0.08 | -0.06 | 0.16 | 0.21 | 0.11 | 0.12 | 0.01 | 0.10 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | -0.83 | -2.46% | 0.66% | 5.3% |
| 2 | -1.19 | -0.78 | -2.24% | 0.52% | 4.1% |
| 5 | -1.16 | -0.78 | -2.17% | 0.46% | 3.6% |
| 10 | -1.16 | -0.80 | -2.13% | 0.42% | 3.3% |
| 20 | -1.08 | -0.72 | -1.88% | 0.37% | 2.9% |
| 40 | -0.97 | -0.61 | -1.57% | 0.33% | 2.6% |
| 60 | -0.91 | -0.55 | -1.40% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.24 | -0.24 | -0.27 | -0.30 | -0.26 | -0.20 | -0.27 | -0.33 | -0.28 | -0.38 | -0.42 | -0.38 | -0.40 | -0.45 | -0.42 | -0.34 | -0.35 | -0.31 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.13 | -0.25 | -0.63 | 0.09 | -0.39 | -0.25 | -0.63 |
| 2023 | -0.26 | -0.84 | -1.19 | -1.81 | -2.30 | -0.84 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.55

- Top 1% of name-days: 159% of the gross P&L (20% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe -0.79 (return a year -1.18% against -0.84%).
- Against the market: long side -0.19% a year (Sharpe -0.20), short side -0.65% (Sharpe -0.38; positive = its names lagged the market); long share 23%. Raw: long 0.71%, short -1.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | 0.15% | 0.14 | 0.32 |
| mid | -3% | 0.03% | 0.03 | 0.33 |
| high | 121% | -1.02% | -1.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EGHT@2004-01-02 | EGHT | 0.224% | -26.8% | 145 |
| MYOV@2016-10-27 |  | -0.220% | 26.3% | 314 |
| REAL@2019-06-28 | REAL | 0.207% | -24.7% | 104 |
| ACLS@2004-01-02 | ACLS | -0.205% | 24.5% | 501 |
| SNAP@2017-03-02 | SNAP | -0.173% | 20.7% | 501 |
| TXG@2019-09-12 | TXG | -0.172% | 20.6% | 501 |
| NKTR@2004-01-02 | NKTR | 0.170% | -20.3% | 83 |
| SMTC@2004-01-02 | SMTC | 0.167% | -20.0% | 501 |
| TRHC@2016-09-29 | TRHC | 0.158% | -18.9% | 83 |
| CDLX@2018-02-09 | CDLX | 0.156% | -18.6% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00505 | -60.9% | 0.3077% | -18.5% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00496 | -54.8% | 0.2718% | -16.3% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00325 | 68.5% | -0.2225% | 13.4% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00399 | -53.4% | 0.2132% | -12.8% |  |
| 2023-06-21 | QURE@2014-02-05 | QURE | -0.00475 | -40.2% | 0.1910% | -11.5% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.00388 | 45.4% | -0.1762% | 10.6% |  |
| 2022-10-03 | MYOV@2016-10-27 | MYOV | -0.00452 | 36.1% | -0.1630% | 9.8% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | -0.00363 | -43.0% | 0.1562% | -9.4% |  |
| 2023-02-13 | FSLY@2019-05-17 | FSLY | -0.00549 | 27.7% | -0.1518% | 9.1% |  |
| 2022-09-28 | QTRX@2017-12-07 | QTRX | -0.00512 | 29.2% | -0.1492% | 9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.83

- Top 1% of name-days: 191% of the gross P&L (25% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe -1.02 (return a year -1.88% against -1.55%).
- Against the market: long side -0.32% a year (Sharpe -0.25), short side -1.23% (Sharpe -0.56; positive = its names lagged the market); long share 21%. Raw: long 0.58%, short -2.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | -0.24% | -0.18 | 0.31 |
| mid | -9% | 0.13% | 0.10 | 0.33 |
| high | 93% | -1.45% | -1.32 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | 0.359% | -23.2% | 501 |
| MYOV@2016-10-27 |  | -0.281% | 18.1% | 314 |
| CDLX@2018-02-09 | CDLX | 0.254% | -16.4% | 293 |
| EGHT@2004-01-02 | EGHT | 0.250% | -16.2% | 145 |
| TRHC@2016-09-29 | TRHC | 0.240% | -15.5% | 83 |
| TXG@2019-09-12 | TXG | -0.240% | 15.5% | 501 |
| REAL@2019-06-28 | REAL | 0.218% | -14.1% | 104 |
| QTRX@2017-12-07 | QTRX | 0.218% | -14.1% | 501 |
| BLUE@2013-06-19 | BLUE | 0.216% | -13.9% | 209 |
| DDOG@2019-09-19 | DDOG | -0.207% | 13.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00486 | -60.9% | 0.2961% | -9.6% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00519 | -54.8% | 0.2843% | -9.2% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00518 | -53.4% | 0.2768% | -9.0% |  |
| 2022-11-02 | BAND@2017-11-10 | BAND | -0.00572 | 41.6% | -0.2383% | 7.7% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.00465 | 45.4% | -0.2111% | 6.8% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | -0.00618 | 33.2% | -0.2056% | 6.7% |  |
| 2022-11-04 | TWLO@2016-06-23 | TWLO | -0.00590 | -34.6% | 0.2043% | -6.6% |  |
| 2022-10-03 | MYOV@2016-10-27 | MYOV | -0.00501 | 36.1% | -0.1807% | 5.9% |  |
| 2022-12-07 | MRTX@2013-07-15 | MRTX | -0.00572 | -30.7% | 0.1754% | -5.7% |  |
| 2022-05-10 | APPN@2017-05-25 | APPN | -0.00444 | 38.6% | -0.1714% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.33 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **6,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
