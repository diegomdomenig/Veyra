# r2_in76_owner_skill__buy

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); purchases only; score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11989% / 41% / 2222% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 6.5% |
| cost-model cost a year | 3.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | 0.21 |
| residual Sharpe after momentum and reversal | 0.06 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.33 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 0.66 | 0.75 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.70 |
| Sharpe, gross, best-net half-life | 0.02 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.12 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **0.06** | -0.11 | 0.03 | 0.04 |
| unsmoothed (h0) | 0.02 | 0.06 | -0.11 | 0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.09 | -0.09 | -0.02 | 0.02 | 0.00 | -0.18 | -0.05 | -0.14 | -0.03 | 0.12 | 0.13 | 0.13 | 0.18 | -0.07 | 0.08 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.02 | -1.02% | 0.82% | 6.5% |
| 2 | -0.45 | -0.12 | -1.15% | 0.59% | 4.7% |
| 5 | -0.49 | -0.20 | -1.27% | 0.50% | 4.0% |
| 10 | -0.54 | -0.26 | -1.36% | 0.44% | 3.5% |
| 20 | -0.60 | -0.34 | -1.45% | 0.39% | 3.1% |
| 40 | -0.66 | -0.40 | -1.48% | 0.33% | 2.6% |
| 60 | -0.67 | -0.41 | -1.43% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.07 | 0.10 | 0.13 | 0.11 | 0.14 | 0.15 | 0.11 | 0.08 | 0.07 | 0.05 | 0.07 | 0.05 | 0.03 | 0.07 | 0.06 | 0.08 | 0.10 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.13 | 0.62 | 1.13 | 0.62 | 1.13 | 0.62 |
| 2013 | 0.07 | 0.85 | 0.31 | 0.85 | 0.31 | 0.85 | 0.31 |
| 2014 | -0.07 | -1.05 | -1.55 | -1.05 | -1.55 | -1.05 | -1.55 |
| 2015 | 0.54 | -0.86 | -1.31 | -0.86 | -1.31 | -0.86 | -1.31 |
| 2016 | -0.73 | 1.68 | 1.32 | 1.68 | 1.32 | 1.68 | 1.32 |
| 2017 | 0.96 | -1.02 | -1.42 | -1.02 | -1.42 | -1.02 | -1.42 |
| 2018 | -0.04 | -0.42 | -0.80 | -0.42 | -0.80 | -0.42 | -0.80 |
| 2019 | 0.61 | -0.23 | -0.65 | -0.23 | -0.65 | -0.23 | -0.65 |
| 2020 | -0.05 | -0.17 | -0.55 | -0.17 | -0.55 | -0.17 | -0.55 |
| 2021 | -0.17 | 0.48 | 0.13 | 0.48 | 0.13 | 0.48 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: 11989% of the gross P&L (41% of the absolute contributions); top 10 names: 2222%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.39% against 0.05%).
- Against the market: long side 0.32% a year (Sharpe 0.10), short side -0.29% (Sharpe -0.15; positive = its names lagged the market); long share 995%. Raw: long 8.26%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 401% | 0.21% | 0.13 | 0.33 |
| mid | -385% | -0.20% | -0.11 | 0.32 |
| high | 84% | 0.04% | 0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.198% | -371.1% | 1293 |
| ENPH@2012-03-30 | ENPH | 0.190% | 355.6% | 989 |
| KOD@2018-10-04 | KOD | 0.176% | 329.3% | 504 |
| FFIN@2004-01-02 | FFIN | 0.173% | 324.2% | 2508 |
| VRX@2004-01-02 | BHC | 0.157% | 294.9% | 2508 |
| CADE@2017-04-13 | CADE | 0.156% | 293.3% | 775 |
| ACV@2004-01-02 | SBH | 0.144% | 269.8% | 2508 |
| PODD@2007-05-15 | PODD | 0.131% | 245.2% | 2508 |
| ZOLT@2004-01-02 |  | 0.130% | 243.4% | 543 |
| SGEN@2004-01-02 | SGEN | 0.127% | 237.7% | 2508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.01986 | -54.9% | -1.0899% | -204.7% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.01737 | -42.0% | -0.7298% | -137.1% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.01535 | 42.4% | 0.6515% | 122.4% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | 0.01370 | -46.5% | -0.6372% | -119.7% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | 0.01816 | -32.2% | -0.5851% | -109.9% |  |
| 2021-02-09 | HBI@2006-09-06 | HBI | 0.02193 | 24.9% | 0.5462% | 102.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00818 | -64.1% | -0.5244% | -98.5% |  |
| 2021-02-26 | VST@2017-05-10 | VST | 0.01998 | -24.2% | -0.4838% | -90.9% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.01197 | 38.4% | 0.4602% | 86.4% |  |
| 2017-08-08 | DEPO@2004-01-02 | DEPO | 0.01354 | -33.4% | -0.4526% | -85.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.04 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **87,467**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
