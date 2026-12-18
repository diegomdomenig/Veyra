# r2_xs18_ea_drift_news_silence__xern_silent

Releases with nothing beyond the earnings note in a, a+1 only, no multiplier.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.19 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.43 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -92% / 28% / -47% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.67 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.34 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.28 | 0.19 |
| residual Sharpe after momentum and reversal | 0.19 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.41 |
| rank IC x 100 | 0.27 | 0.29 |
| IC t-stat | 4.67 | 4.66 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.57 |
| Sharpe, gross, best-net half-life | 0.26 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.02 |
| best-net half-life | 60 | 10 |
| style R² | 0.50 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.37 | **0.19** | 0.35 | -0.00 | 0.32 |
| unsmoothed (h0) | 0.28 | 0.13 | 0.34 | -0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.08 | -0.00 | 0.02 | 0.03 | 0.55 | 0.01 | 0.32 | 0.10 | -0.29 | -0.35 | -0.12 | -0.22 | 0.47 | 0.50 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.28 | -1.82% | 2.53% | 20.1% |
| 2 | -0.28 | 0.29 | -0.89% | 1.54% | 12.2% |
| 5 | -0.08 | 0.37 | -0.23% | 1.00% | 8.0% |
| 10 | -0.00 | 0.35 | -0.00% | 0.70% | 5.6% |
| 20 | 0.00 | 0.30 | 0.01% | 0.53% | 4.2% |
| 40 | 0.00 | 0.26 | 0.01% | 0.42% | 3.3% |
| 60 | 0.01 | 0.26 | 0.03% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.27 | 0.29 | 0.28 | 0.24 | 0.21 | 0.24 | 0.21 | 0.24 | 0.26 | 0.26 | 0.25 | 0.22 | 0.24 | 0.23 | 0.27 | 0.24 | 0.24 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | -0.92 | -1.49 | -1.21 | -2.36 | 0.04 | -0.26 |
| 2013 | 0.16 | 0.08 | -0.59 | -0.26 | -1.46 | -0.67 | -1.04 |
| 2014 | 0.31 | -0.07 | -0.74 | 0.31 | -0.92 | 1.89 | 1.49 |
| 2015 | 0.57 | 1.24 | 0.79 | 1.03 | 0.17 | 0.93 | 0.69 |
| 2016 | 0.13 | -1.47 | -1.92 | -1.86 | -2.74 | -2.09 | -2.30 |
| 2017 | 0.50 | 0.67 | 0.18 | 0.54 | -0.31 | 0.36 | 0.03 |
| 2018 | 0.73 | 1.59 | 0.97 | 1.09 | 0.04 | 0.72 | 0.40 |
| 2019 | -0.07 | -0.46 | -1.02 | -0.69 | -1.66 | -0.90 | -1.20 |
| 2020 | 0.03 | 0.38 | 0.11 | 0.69 | 0.23 | 0.74 | 0.57 |
| 2021 | 0.36 | 2.14 | 1.75 | 1.70 | 1.10 | 1.77 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.37

- Top 1% of name-days: -92% of the gross P&L (28% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.16% against 1.02%).
- Against the market: long side 1.08% a year (Sharpe 0.52), short side -0.09% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 8.95%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 1.04% | 0.61 | 0.44 |
| mid | -26% | -0.26% | -0.16 | 0.35 |
| high | 23% | 0.24% | 0.19 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.177% | -17.4% | 556 |
| CVM@2004-01-02 | CVM | 0.164% | 16.0% | 512 |
| ASPS@2009-08-10 | ASPS | -0.152% | -14.9% | 2015 |
| APPY@2007-08-28 | RIOT | -0.119% | -11.7% | 293 |
| AXSM@2015-11-19 | AXSM | -0.112% | -11.0% | 603 |
| FLGT@2016-09-29 | FLGT | 0.088% | 8.6% | 285 |
| UNXLD@2010-12-10 | UNXL | -0.087% | -8.5% | 379 |
| KMRT@2004-01-02 | SHLD | -0.084% | -8.2% | 1490 |
| NVCR@2015-10-02 | NVCR | 0.083% | 8.2% | 1050 |
| ATI@2004-01-02 | ATI | -0.083% | -8.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00741 | 151.2% | -1.1205% | -11.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00704 | 108.0% | -0.7599% | -7.5% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02427 | 22.9% | 0.5566% | 5.5% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.01130 | -45.4% | -0.5136% | -5.0% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.01164 | 42.9% | -0.4996% | -4.9% |  |
| 2020-04-27 | AXSM@2015-11-19 | AXSM | -0.02005 | 24.3% | -0.4882% | -4.8% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.03445 | 14.1% | -0.4844% | -4.8% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | 0.01929 | -24.1% | -0.4642% | -4.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00375 | 121.7% | -0.4562% | -4.5% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00920 | 47.1% | -0.4335% | -4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -154% of the gross P&L (21% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.06% against 0.96%).
- Against the market: long side 1.59% a year (Sharpe 0.57), short side -0.69% (Sharpe -0.22; positive = its names lagged the market); long share 177%. Raw: long 9.45%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 0.94% | 0.39 | 0.45 |
| mid | -10% | -0.09% | -0.04 | 0.35 |
| high | 12% | 0.11% | 0.07 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | 0.625% | 65.3% | 281 |
| STRP@2013-08-01 | STRP | -0.222% | -23.2% | 272 |
| AXSM@2015-11-19 | AXSM | -0.197% | -20.6% | 200 |
| KNDI@2008-03-18 | KNDI | -0.193% | -20.2% | 467 |
| RIMM@2004-01-02 | BB | -0.171% | -17.8% | 40 |
| CHS@2004-01-02 | CHS | 0.166% | 17.4% | 1013 |
| PRGS@2004-01-02 | PRGS | -0.157% | -16.4% | 120 |
| APPY@2007-08-28 | RIOT | -0.143% | -14.9% | 139 |
| FIZ@2004-01-02 | FIZZ | 0.133% | 13.9% | 398 |
| RSC@2004-01-02 | REX | 0.133% | 13.9% | 950 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.11165 | 20.1% | 2.2388% | 23.4% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.08532 | 22.9% | 1.9564% | 20.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00958 | 151.2% | -1.4488% | -15.2% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.10124 | 14.1% | -1.4233% | -14.9% |  |
| 2014-07-14 | KNDI@2008-03-18 | KNDI | -0.03502 | 26.6% | -0.9325% | -9.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00848 | 108.0% | -0.9163% | -9.6% |  |
| 2020-01-22 | CVM@2004-01-02 | CVM | 0.07614 | 11.4% | 0.8706% | 9.1% |  |
| 2020-04-27 | AXSM@2015-11-19 | AXSM | -0.03563 | 24.3% | -0.8674% | -9.1% |  |
| 2021-07-20 | WGO@2004-01-02 | WGO | 0.09607 | 7.7% | 0.7359% | 7.7% |  |
| 2020-07-15 | GCO@2004-01-02 | GCO | 0.06198 | 11.3% | 0.7006% | 7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.16 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **28,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
