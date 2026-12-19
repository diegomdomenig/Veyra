# r2_in76_owner_skill

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.28 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.31 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -185% / 23% / -149% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0045 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.34 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | -0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.24 | -0.49 |
| residual Sharpe after momentum and reversal | -0.28 | -0.58 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.60 |
| rank IC x 100 | 0.01 | -0.28 |
| IC t-stat | 0.02 | -1.03 |
| P&L t-stat, gross, unsmoothed | -0.34 | -0.71 |
| Sharpe, gross, best-net half-life | -0.24 | -0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.88 |
| best-net half-life | 2 | 2 |
| style R² | 0.11 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.24 | **-0.28** | 0.06 | 0.00 | 0.02 |
| unsmoothed (h0) | -0.24 | -0.28 | 0.06 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | -0.11 | -0.07 | 0.01 | -0.10 | 0.17 | 0.06 | 0.02 | 0.08 | 0.19 | 0.22 | 0.16 | 0.20 | -0.06 | 0.11 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.24 | -1.42% | 0.72% | 5.7% |
| 2 | -0.67 | -0.24 | -1.27% | 0.56% | 4.5% |
| 5 | -0.68 | -0.28 | -1.28% | 0.50% | 3.9% |
| 10 | -0.75 | -0.36 | -1.36% | 0.45% | 3.5% |
| 20 | -0.79 | -0.43 | -1.39% | 0.39% | 3.1% |
| 40 | -0.78 | -0.41 | -1.27% | 0.34% | 2.7% |
| 60 | -0.71 | -0.34 | -1.11% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.11 | -0.06 | -0.01 | -0.04 | -0.09 | -0.15 | -0.17 | -0.10 | -0.05 | -0.04 | -0.13 | -0.11 | -0.08 | -0.12 | -0.08 | 0.03 | 0.03 | 0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.13 | 0.80 | 0.32 | 0.80 | 0.32 | 0.67 | 0.25 |
| 2023 | 0.14 | -1.46 | -1.99 | -1.46 | -1.99 | -1.30 | -1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.24

- Top 1% of name-days: -185% of the gross P&L (23% of the absolute contributions); top 10 names: -149%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.59% against -0.45%).
- Against the market: long side 0.34% a year (Sharpe 0.27), short side -0.80% (Sharpe -0.42; positive = its names lagged the market); long share -75%. Raw: long 1.25%, short -1.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | 0.18% | 0.13 | 0.31 |
| mid | -7% | 0.03% | 0.03 | 0.32 |
| high | 148% | -0.67% | -0.58 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | 0.297% | -65.7% | 501 |
| BAND@2017-11-10 | BAND | -0.272% | 60.2% | 501 |
| KOD@2018-10-04 | KOD | -0.236% | 52.3% | 40 |
| UPST@2020-12-16 | UPST | -0.226% | 50.0% | 501 |
| EGHT@2004-01-02 | EGHT | 0.197% | -43.6% | 145 |
| TRHC@2016-09-29 | TRHC | 0.189% | -41.8% | 83 |
| CNAC@2017-08-10 | DMTK | 0.185% | -40.8% | 189 |
| CG@2012-05-03 | CG | 0.183% | -40.4% | 501 |
| CHWY@2019-06-14 | CHWY | 0.180% | -39.7% | 501 |
| QTRX@2017-12-07 | QTRX | 0.176% | -39.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00465 | -80.4% | -0.3736% | 41.5% | yes |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00385 | -60.9% | 0.2345% | -26.1% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00390 | -54.8% | 0.2135% | -23.7% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00362 | 54.0% | -0.1958% | 21.8% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.00401 | 45.4% | -0.1822% | 20.3% |  |
| 2022-11-02 | BAND@2017-11-10 | BAND | -0.00432 | 41.6% | -0.1798% | 20.0% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00302 | 53.7% | 0.1621% | -18.0% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | -0.00472 | 33.2% | -0.1571% | 17.5% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.00325 | -47.1% | 0.1531% | -17.0% |  |
| 2022-11-10 | PETQ@2017-07-21 | PETQ | 0.00415 | 36.4% | 0.1510% | -16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.18 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **6,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
