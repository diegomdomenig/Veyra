# r2_in76_owner_skill__z

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 60), winsorised z transform (the skill weights size the bet).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.34 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.28 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 28% / -12% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 3.20 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.35 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.23 | 0.25 |
| residual Sharpe after momentum and reversal | 0.34 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.30 |
| rank IC x 100 | 0.43 | 0.27 |
| IC t-stat | 3.20 | 2.31 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.84 |
| Sharpe, gross, best-net half-life | 0.30 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.30 | **0.34** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.23 | 0.23 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.06 | -0.03 | 0.01 | 0.02 | -0.04 | 0.01 | 0.00 | -0.05 | 0.05 | 0.04 | 0.02 | 0.09 | 0.00 | 0.02 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.23 | -0.67% | 0.85% | 6.8% |
| 2 | -0.33 | 0.16 | -0.60% | 0.63% | 5.0% |
| 5 | -0.23 | 0.21 | -0.41% | 0.54% | 4.3% |
| 10 | -0.13 | 0.28 | -0.23% | 0.46% | 3.6% |
| 20 | -0.08 | 0.30 | -0.13% | 0.38% | 3.0% |
| 40 | -0.11 | 0.26 | -0.17% | 0.32% | 2.5% |
| 60 | -0.18 | 0.19 | -0.27% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.42 | 0.40 | 0.41 | 0.42 | 0.39 | 0.40 | 0.40 | 0.41 | 0.42 | 0.44 | 0.43 | 0.46 | 0.45 | 0.44 | 0.43 | 0.44 | 0.50 | 0.51 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 0.64 | 0.25 | 1.07 | 0.45 | 0.64 | 0.25 |
| 2013 | 0.28 | 0.63 | 0.20 | -0.05 | -0.76 | 0.63 | 0.20 |
| 2014 | 0.91 | -0.33 | -0.72 | -0.02 | -0.72 | -0.33 | -0.72 |
| 2015 | 0.71 | -0.98 | -1.37 | -0.21 | -0.87 | -0.98 | -1.37 |
| 2016 | 0.49 | 1.73 | 1.36 | 1.50 | 0.92 | 1.73 | 1.36 |
| 2017 | -0.20 | 1.01 | 0.62 | 0.71 | 0.03 | 1.01 | 0.62 |
| 2018 | 0.27 | -1.44 | -1.84 | -1.94 | -2.57 | -1.44 | -1.84 |
| 2019 | 0.61 | 0.43 | 0.02 | 0.66 | 0.02 | 0.43 | 0.02 |
| 2020 | 0.64 | 1.06 | 0.71 | 0.89 | 0.42 | 1.06 | 0.71 |
| 2021 | 0.17 | -0.08 | -0.47 | -0.73 | -1.30 | -0.08 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.30

- Top 1% of name-days: 51% of the gross P&L (28% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.46% against 0.50%).
- Against the market: long side 0.71% a year (Sharpe 0.64), short side -0.21% (Sharpe -0.14; positive = its names lagged the market); long share 143%. Raw: long 8.59%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.29% | 0.26 | 0.34 |
| mid | 46% | 0.23% | 0.20 | 0.33 |
| high | -5% | -0.03% | -0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BYD@2004-01-02 | BYD | -0.126% | -25.2% | 2517 |
| CASH@2005-01-12 | CASH | -0.102% | -20.5% | 1258 |
| ALGN@2004-01-02 | ALGN | -0.101% | -20.2% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.101% | 20.1% | 2517 |
| MDCO@2004-01-02 |  | 0.089% | 17.7% | 2034 |
| CADE@2017-04-13 | CADE | 0.087% | 17.4% | 775 |
| SNAP@2017-03-02 | SNAP | -0.084% | -16.8% | 967 |
| POWI@2004-01-02 | POWI | -0.083% | -16.5% | 2517 |
| LQDT@2006-02-23 | LQDT | 0.081% | 16.2% | 1046 |
| KOD@2018-10-04 | KOD | 0.081% | 16.1% | 504 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00463 | -87.3% | 0.4047% | 8.1% | yes |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00470 | 81.1% | -0.3807% | -7.6% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.00795 | -43.2% | 0.3430% | 6.9% |  |
| 2020-10-22 | ALGN@2004-01-02 | ALGN | -0.00938 | 35.0% | -0.3279% | -6.6% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00602 | -52.5% | 0.3161% | 6.3% |  |
| 2021-02-16 | BLUE@2013-06-19 | BLUE | -0.00804 | -37.8% | 0.3043% | 6.1% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00685 | -44.4% | 0.3041% | 6.1% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00504 | 59.1% | 0.2977% | 6.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00249 | 112.2% | 0.2789% | 5.6% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00792 | -32.9% | 0.2604% | 5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -153% of the gross P&L (32% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.36% against 0.43%).
- Against the market: long side 0.77% a year (Sharpe 0.54), short side -0.35% (Sharpe -0.19; positive = its names lagged the market); long share 182%. Raw: long 8.64%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 147% | 0.63% | 0.50 | 0.34 |
| mid | -10% | -0.04% | -0.03 | 0.33 |
| high | -36% | -0.16% | -0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOD@2018-10-04 | KOD | 0.140% | 32.7% | 504 |
| BYD@2004-01-02 | BYD | -0.127% | -29.7% | 2517 |
| SNAP@2017-03-02 | SNAP | -0.115% | -26.8% | 967 |
| FFIN@2004-01-02 | FFIN | 0.109% | 25.5% | 2517 |
| CASH@2005-01-12 | CASH | -0.108% | -25.3% | 1258 |
| CD@2004-01-02 | CAR | 0.108% | 25.1% | 2517 |
| ASF@2004-01-02 | NSP | -0.100% | -23.4% | 2517 |
| Z@2011-07-20 | Z | -0.100% | -23.4% | 2391 |
| ALGN@2004-01-02 | ALGN | -0.095% | -22.2% | 2517 |
| LQDT@2006-02-23 | LQDT | 0.093% | 21.6% | 1046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00697 | -87.3% | 0.6083% | 14.2% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00743 | -64.1% | -0.4763% | -11.1% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00783 | 59.3% | 0.4645% | 10.9% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01003 | -44.4% | 0.4449% | 10.4% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00705 | 59.1% | 0.4169% | 9.7% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | -0.00816 | -46.3% | 0.3780% | 8.8% |  |
| 2021-02-16 | BLUE@2013-06-19 | BLUE | -0.00998 | -37.8% | 0.3776% | 8.8% |  |
| 2020-10-22 | ALGN@2004-01-02 | ALGN | -0.01049 | 35.0% | -0.3670% | -8.6% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.00889 | 37.7% | -0.3350% | -7.8% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.00712 | 46.6% | -0.3320% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.28 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **87,355**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
