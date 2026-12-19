# r2_in76_owner_skill__mkt

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 60); market + style neutral (insiders' records are not an industry story).

Family IN, catalogue idea IN76; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 406% / 27% / -119% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.84.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.22 |
| residual Sharpe after momentum and reversal | 0.31 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.17 |
| rank IC x 100 | 0.83 | -0.19 |
| IC t-stat | 3.07 | -3.22 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.75 |
| Sharpe, gross, best-net half-life | 0.14 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.17 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.31** | -0.12 | 0.02 | 0.14 |
| unsmoothed (h0) | 0.14 | 0.31 | -0.12 | 0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.13 | 0.04 | -0.05 | 0.01 | 0.04 | -0.29 | -0.07 | -0.23 | -0.10 | 0.25 | 0.23 | 0.11 | 0.20 | -0.10 | 0.17 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.14 | -0.54% | 0.56% | 4.5% |
| 2 | -0.31 | 0.06 | -0.59% | 0.45% | 3.6% |
| 5 | -0.31 | 0.04 | -0.59% | 0.41% | 3.3% |
| 10 | -0.33 | 0.01 | -0.62% | 0.38% | 3.0% |
| 20 | -0.42 | -0.10 | -0.76% | 0.33% | 2.7% |
| 40 | -0.57 | -0.26 | -0.99% | 0.29% | 2.3% |
| 60 | -0.66 | -0.35 | -1.11% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.82 | 0.81 | 0.81 | 0.80 | 0.79 | 0.76 | 0.72 | 0.69 | 0.65 | 0.65 | 0.65 | 0.68 | 0.63 | 0.62 | 0.61 | 0.62 | 0.65 | 0.66 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.68 | 1.58 | 1.09 | 1.58 | 1.09 | 1.58 | 1.09 |
| 2013 | 0.43 | 0.15 | -0.49 | 0.15 | -0.49 | 0.15 | -0.49 |
| 2014 | 1.75 | -0.28 | -0.82 | -0.28 | -0.82 | -0.28 | -0.82 |
| 2015 | 1.79 | -1.78 | -2.21 | -1.78 | -2.21 | -1.78 | -2.21 |
| 2016 | -0.02 | 2.44 | 2.01 | 2.44 | 2.01 | 2.44 | 2.01 |
| 2017 | 1.02 | 0.93 | 0.44 | 0.93 | 0.44 | 0.93 | 0.44 |
| 2018 | 0.46 | -1.44 | -1.85 | -1.44 | -1.85 | -1.44 | -1.85 |
| 2019 | 0.80 | 1.26 | 0.81 | 1.26 | 0.81 | 1.26 | 0.81 |
| 2020 | -1.00 | -0.74 | -1.05 | -0.74 | -1.05 | -0.74 | -1.05 |
| 2021 | 1.38 | 0.27 | -0.18 | 0.27 | -0.18 | 0.27 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 406% of the gross P&L (27% of the absolute contributions); top 10 names: -119%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.20% against 0.27%).
- Against the market: long side 0.32% a year (Sharpe 0.25), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 114%. Raw: long 8.19%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.01% | 0.01 | 0.32 |
| mid | 92% | 0.25% | 0.20 | 0.33 |
| high | 4% | 0.01% | 0.01 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | -0.107% | -38.8% | 967 |
| ASF@2004-01-02 | NSP | -0.090% | -32.9% | 2517 |
| KFRC@2004-01-02 | KFRC | -0.079% | -28.9% | 2517 |
| KOD@2018-10-04 | KOD | 0.078% | 28.3% | 504 |
| FFIN@2004-01-02 | FFIN | 0.075% | 27.4% | 2517 |
| MNK@2013-07-01 | MNK | -0.070% | -25.5% | 1302 |
| PANL@2004-01-02 | OLED | -0.070% | -25.5% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.067% | 24.4% | 1868 |
| Z@2011-07-20 | Z | -0.066% | -24.1% | 2391 |
| ALGN@2004-01-02 | ALGN | -0.065% | -23.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00447 | 69.1% | -0.3091% | -11.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00343 | -87.3% | 0.2992% | 10.9% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00463 | -64.1% | -0.2968% | -10.8% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00454 | 59.3% | 0.2693% | 9.8% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00428 | 59.1% | 0.2528% | 9.2% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00439 | -57.0% | 0.2500% | 9.1% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00448 | -52.5% | 0.2351% | 8.6% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00444 | -50.5% | -0.2242% | -8.2% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00449 | -49.4% | 0.2221% | 8.1% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00397 | -54.9% | -0.2178% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 0.71 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **87,593**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
