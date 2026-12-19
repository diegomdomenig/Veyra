# r2_in76_owner_skill__sell

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); sales only; score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -224% / 22% / -81% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.42 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.49 |
| residual Sharpe after momentum and reversal | 0.57 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.36 |
| rank IC x 100 | 0.58 | 0.37 |
| IC t-stat | 4.42 | 3.36 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.65 |
| Sharpe, gross, best-net half-life | 0.45 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.01 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.57** | -0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.57 | -0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.09 | -0.01 | -0.01 | 0.04 | -0.06 | 0.06 | -0.03 | -0.04 | 0.06 | 0.07 | -0.01 | 0.07 | -0.01 | 0.03 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.50 | -0.20% | 0.60% | 4.8% |
| 2 | -0.10 | 0.45 | -0.13% | 0.46% | 3.7% |
| 5 | -0.08 | 0.45 | -0.10% | 0.41% | 3.2% |
| 10 | -0.09 | 0.41 | -0.11% | 0.37% | 2.9% |
| 20 | -0.17 | 0.32 | -0.20% | 0.33% | 2.6% |
| 40 | -0.30 | 0.17 | -0.34% | 0.28% | 2.3% |
| 60 | -0.41 | 0.06 | -0.45% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.56 | 0.57 | 0.57 | 0.60 | 0.59 | 0.60 | 0.57 | 0.59 | 0.61 | 0.61 | 0.61 | 0.63 | 0.62 | 0.61 | 0.63 | 0.64 | 0.67 | 0.66 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 1.30 | 0.62 | 1.30 | 0.62 | 1.01 | 0.49 |
| 2013 | 0.72 | 0.72 | -0.08 | 0.72 | -0.08 | 0.94 | 0.32 |
| 2014 | 0.98 | 0.70 | -0.06 | 0.70 | -0.06 | 0.76 | 0.18 |
| 2015 | 1.24 | -0.82 | -1.49 | -0.82 | -1.49 | -0.98 | -1.48 |
| 2016 | 0.33 | 1.55 | 0.92 | 1.55 | 0.92 | 1.26 | 0.75 |
| 2017 | 0.07 | 1.62 | 0.89 | 1.62 | 0.89 | 1.22 | 0.67 |
| 2018 | 0.57 | -1.57 | -2.24 | -1.57 | -2.24 | -1.43 | -1.98 |
| 2019 | 0.48 | 1.41 | 0.76 | 1.41 | 0.76 | 1.37 | 0.85 |
| 2020 | 0.17 | 0.62 | 0.08 | 0.62 | 0.08 | 0.30 | -0.17 |
| 2021 | 0.41 | -0.35 | -0.96 | -0.35 | -0.96 | 0.18 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -224% of the gross P&L (22% of the absolute contributions); top 10 names: -81%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.51% against 0.65%).
- Against the market: long side 0.31% a year (Sharpe 0.32), short side 0.36% (Sharpe 0.23; positive = its names lagged the market); long share 46%. Raw: long 8.17%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.28% | 0.32 | 0.32 |
| mid | 18% | 0.11% | 0.13 | 0.33 |
| high | 39% | 0.26% | 0.32 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | -0.118% | -18.1% | 967 |
| Z@2011-07-20 | Z | -0.099% | -15.1% | 2391 |
| ASF@2004-01-02 | NSP | -0.085% | -13.0% | 2517 |
| KFRC@2004-01-02 | KFRC | -0.080% | -12.3% | 2517 |
| BYD@2004-01-02 | BYD | -0.076% | -11.6% | 2517 |
| PANL@2004-01-02 | OLED | -0.073% | -11.1% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.071% | 10.9% | 1868 |
| EPAY@2004-01-02 | EPAY | -0.067% | -10.3% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.064% | -9.8% | 2517 |
| GPRE@2006-03-15 | GPRE | 0.060% | 9.1% | 1869 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00479 | 69.1% | -0.3308% | -5.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00309 | -87.3% | 0.2694% | 4.1% | yes |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00428 | -57.0% | 0.2438% | 3.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00456 | -52.5% | 0.2397% | 3.7% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00438 | -49.4% | 0.2166% | 3.3% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.00458 | -43.2% | 0.1978% | 3.0% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | -0.00538 | 36.7% | -0.1976% | -3.0% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00442 | -44.4% | 0.1960% | 3.0% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | -0.00433 | -43.6% | 0.1888% | 2.9% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.00393 | -47.5% | 0.1864% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.43 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **87,509**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
