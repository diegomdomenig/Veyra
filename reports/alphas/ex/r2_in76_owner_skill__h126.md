# r2_in76_owner_skill__h126

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 126 (variant a); x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 146% / 26% / 12% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.54 |
| residual Sharpe after momentum and reversal | 0.47 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.52 |
| rank IC x 100 | 0.47 | 0.28 |
| IC t-stat | 3.21 | 2.27 |
| P&L t-stat, gross, unsmoothed | 1.45 | 1.69 |
| Sharpe, gross, best-net half-life | 0.45 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.05 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.47** | -0.04 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.46 | 0.47 | -0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.11 | 0.04 | -0.01 | 0.00 | 0.08 | -0.11 | -0.03 | 0.02 | -0.04 | 0.06 | 0.09 | 0.01 | 0.13 | 0.00 | 0.05 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.46 | -0.25% | 0.69% | 5.5% |
| 2 | -0.12 | 0.40 | -0.18% | 0.53% | 4.2% |
| 5 | -0.04 | 0.43 | -0.07% | 0.46% | 3.6% |
| 10 | -0.00 | 0.45 | -0.01% | 0.41% | 3.3% |
| 20 | -0.07 | 0.36 | -0.09% | 0.36% | 2.8% |
| 40 | -0.21 | 0.21 | -0.28% | 0.30% | 2.4% |
| 60 | -0.31 | 0.10 | -0.40% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.46 | 0.47 | 0.47 | 0.48 | 0.48 | 0.51 | 0.48 | 0.49 | 0.50 | 0.50 | 0.51 | 0.53 | 0.52 | 0.49 | 0.51 | 0.51 | 0.54 | 0.55 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.41 | 0.83 | 1.41 | 0.83 | 1.54 | 1.14 |
| 2013 | 0.59 | 1.66 | 0.90 | 1.66 | 0.90 | 1.48 | 0.93 |
| 2014 | 0.74 | -0.82 | -1.56 | -0.82 | -1.56 | -0.90 | -1.42 |
| 2015 | 0.91 | -0.56 | -1.25 | -0.56 | -1.25 | -0.73 | -1.18 |
| 2016 | 0.20 | 2.55 | 1.91 | 2.55 | 1.91 | 1.72 | 1.26 |
| 2017 | -0.05 | 0.73 | 0.06 | 0.73 | 0.06 | 0.59 | 0.12 |
| 2018 | 0.42 | -0.89 | -1.53 | -0.89 | -1.53 | -0.71 | -1.19 |
| 2019 | 0.34 | 1.17 | 0.48 | 1.17 | 0.48 | 0.88 | 0.42 |
| 2020 | 0.54 | 0.24 | -0.26 | 0.24 | -0.26 | 0.74 | 0.36 |
| 2021 | 0.76 | -0.77 | -1.36 | -0.77 | -1.36 | -0.43 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 146% of the gross P&L (26% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.71% against 0.70%).
- Against the market: long side 0.43% a year (Sharpe 0.32), short side 0.26% (Sharpe 0.18; positive = its names lagged the market); long share 62%. Raw: long 8.30%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.39% | 0.41 | 0.32 |
| mid | 15% | 0.11% | 0.10 | 0.32 |
| high | 28% | 0.19% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASF@2004-01-02 | NSP | -0.114% | -16.4% | 2517 |
| KOD@2018-10-04 | KOD | 0.078% | 11.2% | 504 |
| CLR@2007-05-15 | CLR | 0.076% | 11.0% | 2517 |
| DALw@2007-04-26 | DAL | -0.067% | -9.7% | 2517 |
| CASH@2005-01-12 | CASH | -0.067% | -9.6% | 1258 |
| CRVL@2004-01-02 | CRVL | -0.062% | -8.9% | 2517 |
| CCw@2015-06-19 | CC | 0.061% | 8.7% | 1385 |
| IMAX@2004-01-02 | IMAX | 0.061% | 8.7% | 2517 |
| GPRE@2006-03-15 | GPRE | 0.060% | 8.6% | 1869 |
| CWH@2016-10-07 | CWH | 0.058% | 8.3% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00449 | -64.1% | -0.2876% | -4.1% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00539 | -52.5% | 0.2832% | 4.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00424 | -61.3% | -0.2595% | -3.7% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00371 | 69.1% | -0.2567% | -3.7% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00410 | 59.3% | 0.2432% | 3.5% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00410 | -57.0% | 0.2336% | 3.4% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00422 | -50.5% | -0.2132% | -3.1% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.00488 | -43.2% | 0.2104% | 3.0% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00472 | -44.4% | 0.2095% | 3.0% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00476 | 42.4% | 0.2022% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.29 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **87,061**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
