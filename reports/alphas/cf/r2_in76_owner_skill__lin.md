# r2_in76_owner_skill__lin

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x clip(SZ, -3, 3) x size (owners with a bad record traded against); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 20% / -177% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | -0.15 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.18 | -0.17 |
| residual Sharpe after momentum and reversal | 0.07 | -0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | -0.18 |
| rank IC x 100 | -0.15 | 0.04 |
| IC t-stat | -0.68 | 0.13 |
| P&L t-stat, gross, unsmoothed | 0.27 | -0.26 |
| Sharpe, gross, best-net half-life | 0.14 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.52 |
| best-net half-life | 2 | 2 |
| style R² | 0.31 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.18 | **0.07** | 0.16 | 0.02 | 0.21 |
| unsmoothed (h0) | 0.18 | 0.07 | 0.16 | 0.02 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.13 | -0.03 | 0.09 | -0.07 | -0.24 | 0.45 | 0.04 | 0.22 | 0.12 | -0.15 | -0.13 | 0.06 | -0.03 | 0.15 | 0.31 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.18 | -0.73% | 0.79% | 6.3% |
| 2 | -0.34 | 0.14 | -0.61% | 0.61% | 4.9% |
| 5 | -0.37 | 0.07 | -0.66% | 0.54% | 4.2% |
| 10 | -0.47 | -0.06 | -0.83% | 0.48% | 3.8% |
| 20 | -0.61 | -0.22 | -1.04% | 0.42% | 3.3% |
| 40 | -0.61 | -0.25 | -1.02% | 0.36% | 2.9% |
| 60 | -0.51 | -0.15 | -0.84% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.20 | -0.24 | -0.23 | -0.24 | -0.25 | -0.24 | -0.23 | -0.22 | -0.24 | -0.28 | -0.38 | -0.39 | -0.46 | -0.50 | -0.52 | -0.45 | -0.43 | -0.34 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.05 | 0.81 | 0.23 | 0.81 | 0.23 | 0.66 | 0.17 |
| 2023 | -0.35 | -0.52 | -1.12 | -0.52 | -1.12 | -0.41 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.18

- Top 1% of name-days: 30% of the gross P&L (20% of the absolute contributions); top 10 names: -177%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.23% against 0.31%).
- Against the market: long side 0.46% a year (Sharpe 0.32), short side -0.15% (Sharpe -0.12; positive = its names lagged the market); long share 149%. Raw: long 1.37%, short -1.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.30% | 0.29 | 0.30 |
| mid | 120% | 0.37% | 0.37 | 0.31 |
| high | -117% | -0.36% | -0.32 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPG@2014-05-08 | LPG | 0.254% | 82.4% | 501 |
| AMBA@2012-10-10 | AMBA | -0.253% | -82.1% | 501 |
| ELF@2016-09-22 | ELF | 0.240% | 77.8% | 501 |
| W@2014-10-02 | W | 0.209% | 68.0% | 501 |
| SNAP@2017-03-02 | SNAP | -0.196% | -63.7% | 501 |
| BAND@2017-11-10 | BAND | -0.185% | -60.2% | 501 |
| KOD@2018-10-04 | KOD | -0.162% | -52.8% | 40 |
| RCII@2004-01-02 | UPBD | -0.158% | -51.3% | 501 |
| EPAM@2012-02-08 | EPAM | -0.147% | -47.8% | 501 |
| MARA@2014-07-28 | MARA | -0.147% | -47.8% | 481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00321 | -80.4% | -0.2581% | -42.2% | yes |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00256 | 97.0% | 0.2487% | 40.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00232 | -83.1% | -0.1929% | -31.5% | yes |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00270 | -60.9% | 0.1644% | 26.8% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00261 | 58.8% | 0.1536% | 25.1% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00274 | -53.4% | 0.1465% | 23.9% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00248 | 54.0% | -0.1338% | -21.8% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00244 | -54.8% | 0.1335% | 21.8% |  |
| 2022-11-02 | BAND@2017-11-10 | BAND | -0.00305 | 41.6% | -0.1270% | -20.7% |  |
| 2023-11-02 | CFLT@2021-06-24 | CFLT | 0.00280 | -42.1% | -0.1178% | -19.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.18 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **6,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
