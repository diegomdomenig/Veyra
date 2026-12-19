# r2_nw78_same_article_laggard__wide_z0

As __wide without thresholds (every name below its largest co-tagged mover).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 192% / 22% / 132% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | -0.15 |
| residual Sharpe after momentum and reversal | 0.47 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.04 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 0.80 | 1.06 |
| P&L t-stat, gross, unsmoothed | 0.16 | -0.46 |
| Sharpe, gross, best-net half-life | 0.36 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.47** | -0.03 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.05 | 0.01 | -0.04 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.03 | -0.08 | 0.11 | -0.02 | -0.05 | 0.14 | -0.02 | -0.05 | 0.01 | 0.02 | -0.05 | -0.02 | -0.00 | 0.05 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.28 | 0.05 | -10.60% | 10.51% | 83.4% |
| 2 | -1.87 | 0.25 | -5.08% | 5.50% | 43.7% |
| 5 | -1.25 | 0.31 | -2.83% | 3.29% | 26.1% |
| 10 | -0.88 | 0.31 | -1.75% | 2.12% | 16.8% |
| 20 | -0.60 | 0.30 | -1.08% | 1.38% | 10.9% |
| 40 | -0.35 | 0.33 | -0.61% | 0.94% | 7.5% |
| 60 | -0.23 | 0.36 | -0.40% | 0.79% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.16 | 0.25 | 0.19 | -0.11 | 0.02 | -0.27 | -0.22 | -0.34 | -0.14 | 0.01 | 0.04 | -0.11 | 0.05 | 0.02 | 0.12 | 0.07 | 0.01 | 0.13 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.67 | 0.46 | -0.32 | -0.65 | -4.37 | 0.46 | -0.32 |
| 2013 | 0.23 | 0.05 | -0.72 | 0.14 | -4.45 | 0.05 | -0.72 |
| 2014 | -0.29 | -0.52 | -1.54 | -0.50 | -5.13 | -0.52 | -1.54 |
| 2015 | 0.06 | 0.91 | 0.26 | -0.18 | -3.70 | 0.91 | 0.26 |
| 2016 | -0.36 | -0.08 | -0.75 | 1.04 | -2.18 | -0.08 | -0.75 |
| 2017 | 0.26 | 0.66 | 0.03 | 0.12 | -3.88 | 0.66 | 0.03 |
| 2018 | -0.32 | -0.12 | -0.74 | -0.86 | -4.07 | -0.12 | -0.74 |
| 2019 | 0.02 | -0.87 | -1.48 | 0.03 | -3.01 | -0.87 | -1.48 |
| 2020 | 1.68 | 1.24 | 0.82 | 0.37 | -2.22 | 1.24 | 0.82 |
| 2021 | 0.75 | 0.84 | 0.33 | 0.54 | -2.11 | 0.84 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: 192% of the gross P&L (22% of the absolute contributions); top 10 names: 132%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.42% against 0.63%).
- Against the market: long side 0.51% a year (Sharpe 0.29), short side 0.15% (Sharpe 0.09; positive = its names lagged the market); long share 77%. Raw: long 8.34%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | 0.75% | 0.81 | 0.18 |
| mid | -33% | -0.21% | -0.22 | 0.25 |
| high | 13% | 0.09% | 0.06 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.249% | 39.4% | 985 |
| LYFT@2019-03-29 | LYFT | 0.200% | 31.5% | 442 |
| GME@2004-01-02 | GME | 0.157% | 24.8% | 2285 |
| GEB@2004-01-02 | INO | -0.138% | -21.8% | 1305 |
| FD@2004-01-02 | M | -0.099% | -15.6% | 2496 |
| GOOGL@2014-04-03 | GOOGL | 0.098% | 15.5% | 1534 |
| CLF@2004-01-02 | CLF | 0.098% | 15.5% | 2223 |
| NFLX@2004-01-02 | NFLX | 0.097% | 15.3% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.086% | 13.7% | 2517 |
| IMMU@2004-01-02 |  | 0.085% | 13.4% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00543 | 134.8% | 0.7317% | 11.6% |  |
| 2020-04-06 | LYFT@2019-03-29 | LYFT | 0.04294 | 17.0% | 0.7280% | 11.5% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.01703 | 41.0% | -0.6977% | -11.0% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00988 | 62.5% | 0.6175% | 9.8% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01593 | 37.5% | 0.5969% | 9.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00759 | 68.6% | 0.5209% | 8.2% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | -0.01635 | 30.9% | -0.5056% | -8.0% |  |
| 2017-03-09 | IMMU@2004-01-02 | IMMU | 0.02500 | 19.5% | 0.4870% | 7.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00473 | 92.7% | 0.4387% | 6.9% |  |
| 2020-07-01 | GEB@2004-01-02 | INO | -0.01595 | -26.8% | 0.4273% | 6.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -340% of the gross P&L (45% of the absolute contributions); top 10 names: 345%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.18% against 0.17%).
- Against the market: long side -0.13% a year (Sharpe -0.04), short side 0.29% (Sharpe 0.11; positive = its names lagged the market); long share -77%. Raw: long 7.74%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 158% | 0.26% | 0.18 | 0.18 |
| mid | -154% | -0.26% | -0.15 | 0.22 |
| high | 96% | 0.16% | 0.05 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.399% | 241.3% | 2285 |
| VRX@2004-01-02 | BHC | 0.218% | 131.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.188% | -113.7% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.174% | -104.9% | 525 |
| DALw@2007-04-26 | DAL | 0.157% | 94.7% | 2517 |
| WYNN@2004-01-02 | WYNN | 0.153% | 92.6% | 2517 |
| LYFT@2019-03-29 | LYFT | 0.150% | 90.8% | 442 |
| SAVE@2011-05-26 | SAVE | 0.146% | 88.4% | 2412 |
| GM@2010-11-18 | GM | -0.146% | -88.1% | 2517 |
| ZM@2019-04-18 | ZM | -0.145% | -87.5% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | GME@2004-01-02 | GME | 0.01461 | 92.7% | 1.3542% | 82.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02564 | -51.5% | 1.3197% | 79.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00949 | 134.8% | 1.2792% | 77.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01428 | 87.0% | -1.2425% | -75.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.01334 | 92.6% | -1.2355% | -74.8% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.02064 | -48.7% | -1.0052% | -60.8% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.02388 | 37.3% | -0.8917% | -54.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.01286 | 68.6% | 0.8825% | 53.4% |  |
| 2020-03-24 | UAUA@2006-02-02 | UAL | -0.03310 | 25.7% | -0.8511% | -51.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01360 | -60.0% | 0.8159% | 49.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.16 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **86,753**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
