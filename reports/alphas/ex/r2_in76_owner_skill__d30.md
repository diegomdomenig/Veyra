# r2_in76_owner_skill__d30

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 30) (short hold).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 32% / -25% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0026 / -1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.17% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.33 |
| residual Sharpe after momentum and reversal | 0.27 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.27 |
| rank IC x 100 | 0.51 | 0.41 |
| IC t-stat | 3.36 | 3.16 |
| P&L t-stat, gross, unsmoothed | 0.85 | 1.04 |
| Sharpe, gross, best-net half-life | 0.17 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.07 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.27** | -0.03 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.27 | -0.03 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | 0.03 | -0.02 | 0.00 | 0.04 | -0.17 | -0.02 | -0.10 | -0.07 | 0.14 | 0.14 | 0.10 | 0.16 | -0.05 | 0.07 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.27 | -1.25% | 1.48% | 11.7% |
| 2 | -0.66 | 0.08 | -1.14% | 1.04% | 8.2% |
| 5 | -0.55 | 0.08 | -0.91% | 0.80% | 6.4% |
| 10 | -0.41 | 0.15 | -0.63% | 0.62% | 4.9% |
| 20 | -0.32 | 0.17 | -0.46% | 0.47% | 3.7% |
| 40 | -0.41 | 0.04 | -0.55% | 0.36% | 2.8% |
| 60 | -0.49 | -0.06 | -0.65% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.47 | 0.49 | 0.45 | 0.47 | 0.43 | 0.44 | 0.46 | 0.43 | 0.47 | 0.48 | 0.50 | 0.54 | 0.53 | 0.46 | 0.44 | 0.44 | 0.49 | 0.53 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.06 | 1.17 | 2.06 | 1.17 | 1.20 | 0.73 |
| 2013 | 0.39 | 0.04 | -1.14 | 0.04 | -1.14 | 0.43 | -0.17 |
| 2014 | 0.70 | 0.22 | -1.04 | 0.22 | -1.04 | -0.03 | -0.64 |
| 2015 | 0.93 | 1.00 | -0.06 | 1.00 | -0.06 | -1.09 | -1.63 |
| 2016 | 0.34 | 0.24 | -0.70 | 0.24 | -0.70 | 1.97 | 1.51 |
| 2017 | 0.61 | -0.21 | -1.27 | -0.21 | -1.27 | -0.34 | -0.87 |
| 2018 | 0.62 | -2.32 | -3.35 | -2.32 | -3.35 | -1.75 | -2.22 |
| 2019 | 0.93 | 0.79 | -0.09 | 0.79 | -0.09 | 0.67 | 0.17 |
| 2020 | 0.30 | 0.55 | -0.24 | 0.55 | -0.24 | 0.19 | -0.23 |
| 2021 | 0.02 | -0.14 | -1.03 | -0.14 | -1.03 | 0.23 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: -17% of the gross P&L (32% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.39% against 0.48%).
- Against the market: long side 0.59% a year (Sharpe 0.42), short side -0.11% (Sharpe -0.06; positive = its names lagged the market); long share 124%. Raw: long 8.46%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 127% | 0.61% | 0.49 | 0.32 |
| mid | -32% | -0.16% | -0.11 | 0.33 |
| high | 5% | 0.03% | 0.02 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.158% | -32.9% | 2517 |
| SNAP@2017-03-02 | SNAP | -0.127% | -26.5% | 967 |
| ZION@2004-01-02 | ZION | -0.096% | -20.0% | 2517 |
| ZOLT@2004-01-02 |  | 0.094% | 19.6% | 543 |
| KOD@2018-10-04 | KOD | 0.094% | 19.6% | 504 |
| ACIA@2016-05-13 |  | -0.093% | -19.4% | 987 |
| CADE@2017-04-13 | CADE | 0.086% | 17.9% | 775 |
| CD@2004-01-02 | CAR | 0.082% | 17.0% | 2517 |
| SHAK@2015-01-30 | SHAK | -0.080% | -16.8% | 1491 |
| BLUE@2013-06-19 | BLUE | 0.079% | 16.4% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00669 | -87.3% | 0.5838% | 12.2% | yes |
| 2019-08-08 | GTT@2013-06-17 | GTT | -0.01209 | -46.3% | 0.5604% | 11.7% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01441 | 37.7% | -0.5427% | -11.3% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.01186 | 38.4% | 0.4559% | 9.5% |  |
| 2019-02-06 | SNAP@2017-03-02 | SNAP | -0.02041 | 22.0% | -0.4495% | -9.4% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | -0.01415 | 31.6% | -0.4471% | -9.3% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.01176 | -32.9% | 0.3865% | 8.1% |  |
| 2021-02-16 | BLUE@2013-06-19 | BLUE | -0.00942 | -37.8% | 0.3564% | 7.4% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.00704 | -47.5% | 0.3340% | 7.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00504 | -64.1% | -0.3234% | -6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.41 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **87,551**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
