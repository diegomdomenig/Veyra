# r2_in76_owner_skill__sell_unk

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); sales only; owners with fewer than 3 usable events at the average weight 0.4; score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 11% / -53% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.26% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.42 |
| residual Sharpe after momentum and reversal | 0.86 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.35 |
| rank IC x 100 | 0.03 | -0.12 |
| IC t-stat | 0.44 | -1.88 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.37 |
| Sharpe, gross, best-net half-life | 0.40 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.44 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.86** | -0.18 | 0.00 | 0.45 |
| unsmoothed (h0) | 0.40 | 0.86 | -0.18 | 0.00 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.09 | -0.07 | -0.02 | 0.02 | 0.04 | -0.61 | -0.01 | -0.31 | -0.19 | 0.29 | 0.29 | 0.18 | 0.21 | -0.22 | 0.44 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.40 | -0.37% | 0.60% | 4.7% |
| 2 | -0.35 | 0.25 | -0.43% | 0.48% | 3.8% |
| 5 | -0.37 | 0.17 | -0.46% | 0.43% | 3.4% |
| 10 | -0.38 | 0.11 | -0.50% | 0.40% | 3.2% |
| 20 | -0.43 | 0.02 | -0.59% | 0.36% | 2.9% |
| 40 | -0.49 | -0.10 | -0.73% | 0.33% | 2.6% |
| 60 | -0.55 | -0.18 | -0.83% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.01 | -0.02 | -0.02 | -0.01 | -0.02 | -0.04 | -0.03 | -0.03 | -0.02 | -0.01 | -0.01 | 0.01 | 0.01 | 0.02 | 0.03 | 0.03 | 0.04 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.85 | 0.95 | 1.85 | 0.95 | 1.85 | 0.95 |
| 2013 | 0.03 | 0.09 | -0.92 | 0.09 | -0.92 | 0.09 | -0.92 |
| 2014 | 0.19 | -0.42 | -1.32 | -0.42 | -1.32 | -0.42 | -1.32 |
| 2015 | 0.08 | -0.55 | -1.24 | -0.55 | -1.24 | -0.55 | -1.24 |
| 2016 | 0.05 | 2.39 | 1.61 | 2.39 | 1.61 | 2.39 | 1.61 |
| 2017 | -0.22 | 1.08 | 0.24 | 1.08 | 0.24 | 1.08 | 0.24 |
| 2018 | -0.05 | 0.40 | -0.39 | 0.40 | -0.39 | 0.40 | -0.39 |
| 2019 | 0.33 | 1.94 | 1.23 | 1.94 | 1.23 | 1.94 | 1.23 |
| 2020 | -0.02 | -0.38 | -0.84 | -0.38 | -0.84 | -0.38 | -0.84 |
| 2021 | -0.43 | -1.19 | -1.86 | -1.19 | -1.86 | -1.19 | -1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: -7% of the gross P&L (11% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.41% against 0.48%).
- Against the market: long side 0.23% a year (Sharpe 0.41), short side 0.26% (Sharpe 0.22; positive = its names lagged the market); long share 47%. Raw: long 8.09%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | 0.57% | 0.94 | 0.32 |
| mid | 4% | 0.02% | 0.03 | 0.33 |
| high | -24% | -0.11% | -0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -10.3% | 2285 |
| NVTA@2015-02-12 | NVTA | -0.031% | -6.6% | 819 |
| OIS@2004-01-02 | OIS | 0.030% | 6.3% | 2075 |
| Z@2011-07-20 | Z | -0.030% | -6.3% | 2391 |
| DXCM@2005-04-14 | DXCM | -0.030% | -6.2% | 2517 |
| CDLX@2018-02-09 | CDLX | -0.029% | -6.1% | 588 |
| YELP@2012-03-02 | YELP | -0.029% | -6.1% | 2226 |
| RUN@2015-08-05 | RUN | -0.028% | -6.0% | 1300 |
| RUBI@2014-04-02 | MGNI | -0.028% | -5.8% | 944 |
| ALGN@2004-01-02 | ALGN | -0.028% | -5.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2882% | -6.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00103 | 199.7% | -0.2054% | -4.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00128 | 134.8% | -0.1731% | -3.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00119 | 103.9% | -0.1233% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00129 | 92.7% | -0.1193% | -2.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00132 | 86.9% | -0.1145% | -2.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00121 | -87.3% | 0.1060% | 2.2% | yes |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00104 | 85.2% | -0.0888% | -1.9% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00127 | 69.1% | -0.0881% | -1.9% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00121 | -71.0% | 0.0858% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.03 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **87,901**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
