# r2_in76_owner_skill__unk

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); owners with fewer than 3 usable events at the average weight 0.4 instead of 0 (variant c); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 193% / 12% / -36% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.44 |
| residual Sharpe after momentum and reversal | 0.80 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.42 |
| rank IC x 100 | -0.03 | -0.17 |
| IC t-stat | -0.48 | -2.20 |
| P&L t-stat, gross, unsmoothed | 1.17 | 1.41 |
| Sharpe, gross, best-net half-life | 0.17 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | 0.05 |
| best-net half-life | 10 | 0 |
| style R² | 0.54 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.80** | -0.22 | 0.03 | 0.48 |
| unsmoothed (h0) | 0.38 | 0.80 | -0.22 | 0.03 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.17 | -0.13 | -0.05 | 0.04 | 0.06 | -0.66 | -0.08 | -0.35 | -0.18 | 0.35 | 0.36 | 0.25 | 0.31 | -0.26 | 0.54 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.38 | -0.37% | 0.68% | 5.4% |
| 2 | -0.28 | 0.24 | -0.42% | 0.53% | 4.2% |
| 5 | -0.27 | 0.20 | -0.41% | 0.47% | 3.8% |
| 10 | -0.25 | 0.17 | -0.40% | 0.43% | 3.4% |
| 20 | -0.26 | 0.12 | -0.43% | 0.38% | 3.0% |
| 40 | -0.29 | 0.04 | -0.51% | 0.34% | 2.7% |
| 60 | -0.34 | -0.02 | -0.60% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.06 | -0.08 | -0.07 | -0.07 | -0.08 | -0.09 | -0.09 | -0.09 | -0.09 | -0.07 | -0.07 | -0.05 | -0.05 | -0.05 | -0.05 | -0.06 | -0.05 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.91 | 1.03 | 1.91 | 1.03 | 1.44 | 0.86 |
| 2013 | 0.06 | 0.62 | -0.41 | 0.62 | -0.41 | 0.88 | 0.18 |
| 2014 | -0.01 | -0.85 | -1.75 | -0.85 | -1.75 | -1.29 | -1.92 |
| 2015 | -0.18 | -0.55 | -1.15 | -0.55 | -1.15 | -0.77 | -1.18 |
| 2016 | 0.11 | 2.26 | 1.58 | 2.26 | 1.58 | 2.20 | 1.72 |
| 2017 | -0.26 | 0.96 | 0.15 | 0.96 | 0.15 | 0.56 | 0.00 |
| 2018 | -0.15 | 0.39 | -0.34 | 0.39 | -0.34 | 0.09 | -0.39 |
| 2019 | 0.49 | 1.95 | 1.37 | 1.95 | 1.37 | 1.41 | 1.03 |
| 2020 | -0.12 | -0.55 | -0.95 | -0.55 | -0.95 | -0.68 | -0.96 |
| 2021 | -0.37 | -1.08 | -1.70 | -1.08 | -1.70 | -0.88 | -1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 193% of the gross P&L (12% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.58% against 0.55%).
- Against the market: long side 0.45% a year (Sharpe 0.57), short side 0.11% (Sharpe 0.11; positive = its names lagged the market); long share 80%. Raw: long 8.31%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 0.68% | 0.93 | 0.32 |
| mid | 4% | 0.02% | 0.03 | 0.33 |
| high | -26% | -0.14% | -0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.051% | -9.3% | 2285 |
| CDLX@2018-02-09 | CDLX | -0.035% | -6.3% | 588 |
| Z@2011-07-20 | Z | -0.030% | -5.3% | 2391 |
| ARWR@2004-09-03 | ARWR | -0.029% | -5.3% | 1429 |
| YELP@2012-03-02 | YELP | -0.029% | -5.2% | 2226 |
| FFIN@2004-01-02 | FFIN | 0.029% | 5.2% | 2517 |
| NVTA@2015-02-12 | NVTA | -0.028% | -5.0% | 819 |
| ALGN@2004-01-02 | ALGN | -0.028% | -5.0% | 2517 |
| RUN@2015-08-05 | RUN | -0.028% | -5.0% | 1300 |
| IMAX@2004-01-02 | IMAX | 0.027% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00107 | 281.1% | -0.2994% | -5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00138 | 134.8% | -0.1857% | -3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00087 | 199.7% | 0.1748% | 3.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00138 | 92.7% | -0.1281% | -2.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00143 | 86.9% | -0.1239% | -2.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00117 | 103.9% | -0.1211% | -2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00122 | -87.3% | 0.1069% | 1.9% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00106 | 95.1% | 0.1007% | 1.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00106 | 87.7% | 0.0928% | 1.7% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00133 | 68.7% | -0.0913% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.06 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **87,103**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
