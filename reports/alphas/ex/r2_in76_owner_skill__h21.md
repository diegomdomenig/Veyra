# r2_in76_owner_skill__h21

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 21 (variant a); x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 346% / 23% / -84% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / -0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.31 |
| residual Sharpe after momentum and reversal | 0.31 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.26 |
| rank IC x 100 | 0.51 | 0.25 |
| IC t-stat | 3.84 | 2.41 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.99 |
| Sharpe, gross, best-net half-life | 0.13 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.16 |
| best-net half-life | 5 | 2 |
| style R² | 0.18 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.31** | -0.11 | 0.03 | 0.13 |
| unsmoothed (h0) | 0.21 | 0.31 | -0.11 | 0.03 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.08 | -0.01 | -0.07 | 0.02 | 0.08 | -0.34 | -0.08 | -0.23 | -0.08 | 0.22 | 0.20 | 0.13 | 0.20 | -0.10 | 0.18 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.21 | -0.60% | 0.66% | 5.2% |
| 2 | -0.36 | 0.17 | -0.52% | 0.51% | 4.0% |
| 5 | -0.35 | 0.13 | -0.51% | 0.44% | 3.5% |
| 10 | -0.39 | 0.06 | -0.56% | 0.40% | 3.1% |
| 20 | -0.51 | -0.08 | -0.71% | 0.35% | 2.8% |
| 40 | -0.66 | -0.25 | -0.89% | 0.30% | 2.4% |
| 60 | -0.75 | -0.35 | -0.98% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.52 | 0.53 | 0.54 | 0.56 | 0.56 | 0.56 | 0.56 | 0.56 | 0.57 | 0.59 | 0.58 | 0.59 | 0.59 | 0.58 | 0.59 | 0.59 | 0.61 | 0.60 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 1.51 | 0.79 | 1.51 | 0.79 | 1.44 | 0.89 |
| 2013 | 0.54 | 0.80 | 0.02 | 0.80 | 0.02 | 1.06 | 0.46 |
| 2014 | 0.87 | 0.96 | 0.12 | 0.96 | 0.12 | 0.89 | 0.24 |
| 2015 | 0.52 | -1.06 | -1.71 | -1.06 | -1.71 | -1.02 | -1.50 |
| 2016 | 0.13 | 1.14 | 0.56 | 1.14 | 0.56 | 1.15 | 0.70 |
| 2017 | 0.39 | 0.43 | -0.25 | 0.43 | -0.25 | 0.06 | -0.46 |
| 2018 | 0.35 | -0.88 | -1.59 | -0.88 | -1.59 | -0.86 | -1.41 |
| 2019 | 0.80 | 0.44 | -0.17 | 0.44 | -0.17 | 0.09 | -0.36 |
| 2020 | 0.52 | -0.15 | -0.64 | -0.15 | -0.64 | -0.36 | -0.75 |
| 2021 | 0.53 | -0.56 | -1.16 | -0.56 | -1.16 | -0.50 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: 346% of the gross P&L (23% of the absolute contributions); top 10 names: -84%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.27% against 0.31%).
- Against the market: long side 0.24% a year (Sharpe 0.24), short side 0.07% (Sharpe 0.05; positive = its names lagged the market); long share 77%. Raw: long 8.11%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.24% | 0.29 | 0.30 |
| mid | -94% | -0.29% | -0.29 | 0.33 |
| high | 116% | 0.36% | 0.42 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | -0.082% | -26.6% | 2517 |
| PANL@2004-01-02 | OLED | -0.067% | -21.7% | 2517 |
| SNAP@2017-03-02 | SNAP | -0.063% | -20.3% | 967 |
| KOD@2018-10-04 | KOD | 0.061% | 19.8% | 504 |
| KFRC@2004-01-02 | KFRC | -0.058% | -18.6% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.057% | 18.5% | 2517 |
| GPRE@2006-03-15 | GPRE | 0.056% | 18.2% | 1869 |
| CASH@2005-01-12 | CASH | -0.056% | -18.2% | 1258 |
| ALGT@2006-12-08 | ALGT | -0.056% | -18.1% | 2517 |
| FIVN@2014-04-04 | FIVN | -0.052% | -17.0% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00350 | 66.2% | 0.2319% | 7.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00259 | -87.3% | 0.2265% | 7.3% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00329 | -64.1% | -0.2110% | -6.8% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00298 | 69.1% | -0.2059% | -6.7% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00343 | 59.3% | 0.2033% | 6.6% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00385 | -52.5% | 0.2020% | 6.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00316 | -61.3% | -0.1938% | -6.3% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00460 | 38.4% | 0.1769% | 5.7% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00416 | 42.4% | 0.1764% | 5.7% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00394 | -44.4% | 0.1748% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.31 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **87,033**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
