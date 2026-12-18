# r2_fs42_bb_price_anchor__band

Leg: 1 where the close of t-1 is between 5% above and 15% below the anchor, 0 for other anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.70 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.43 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 13% / 27% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 65% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / -0.90% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.24 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.26 | 0.14 |
| residual Sharpe after momentum and reversal | 0.70 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.29 |
| rank IC x 100 | -0.01 | 0.09 |
| IC t-stat | -0.05 | 0.61 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.48 |
| Sharpe, gross, best-net half-life | 0.32 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.40 | **0.70** | -0.18 | -0.12 | 0.13 |
| unsmoothed (h0) | 0.26 | 0.52 | -0.16 | -0.11 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.00 | -0.11 | 0.01 | 0.01 | -0.00 | -0.41 | 0.12 | -0.22 | -0.08 | 0.21 | 0.15 | 0.14 | 0.12 | -0.16 | 0.21 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.26 | -2.85% | 3.26% | 25.9% |
| 2 | -0.45 | 0.27 | -1.16% | 1.60% | 12.7% |
| 5 | -0.13 | 0.40 | -0.34% | 1.12% | 8.9% |
| 10 | -0.15 | 0.28 | -0.39% | 0.85% | 6.8% |
| 20 | -0.18 | 0.22 | -0.45% | 0.72% | 5.7% |
| 40 | -0.02 | 0.32 | -0.05% | 0.56% | 4.4% |
| 60 | -0.24 | 0.10 | -0.53% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.08 | -0.12 | -0.16 | -0.05 | -0.07 | -0.01 | 0.01 | 0.10 | 0.01 | -0.03 | -0.03 | -0.01 | 0.09 | -0.03 | 0.04 | 0.02 | 0.11 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.49 | 2.43 | 1.73 | 2.08 | 0.34 | 1.61 | 1.17 |
| 2013 | -0.28 | 0.27 | -0.35 | 0.44 | -1.15 | -0.38 | -0.81 |
| 2014 | 0.15 | 0.62 | -0.07 | 0.18 | -1.55 | 1.10 | 0.68 |
| 2015 | -0.32 | -0.29 | -0.93 | -0.05 | -1.73 | -0.39 | -0.78 |
| 2016 | -0.68 | -0.22 | -0.98 | -0.77 | -2.75 | -0.38 | -0.80 |
| 2017 | -0.34 | -0.40 | -0.99 | -0.85 | -2.36 | 0.25 | -0.11 |
| 2018 | -1.17 | -1.21 | -1.78 | -2.15 | -3.63 | -1.15 | -1.47 |
| 2019 | 0.12 | 1.00 | 0.42 | 0.64 | -0.90 | 2.02 | 1.66 |
| 2020 | 0.49 | 0.62 | 0.22 | 0.65 | -0.42 | -0.00 | -0.28 |
| 2021 | 0.47 | 1.01 | 0.63 | 1.62 | 0.55 | 0.77 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.40

- Top 1% of name-days: 88% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.09% against 1.03%).
- Against the market: long side 1.58% a year (Sharpe 0.53), short side -0.54% (Sharpe -0.22; positive = its names lagged the market); long share 153%. Raw: long 9.46%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.13% | 0.10 | 0.22 |
| mid | 21% | 0.22% | 0.14 | 0.31 |
| high | 66% | 0.68% | 0.35 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QDEL@2004-01-02 | QDEL | 0.171% | 16.6% | 720 |
| ASIXw@2016-09-15 | ASIX | -0.144% | -13.9% | 501 |
| AMGN@2004-01-02 | AMGN | 0.120% | 11.6% | 2088 |
| AAWW@2006-05-31 | AAWW | 0.117% | 11.4% | 1754 |
| FDS@2004-01-02 | FDS | 0.111% | 10.8% | 2366 |
| TNET@2014-03-27 | TNET | -0.108% | -10.4% | 1488 |
| ILMN@2004-01-02 | ILMN | 0.107% | 10.4% | 481 |
| QLYS@2012-09-28 | QLYS | 0.106% | 10.3% | 492 |
| LOGM@2009-07-01 | LOGM | -0.103% | -9.9% | 1706 |
| NTGR@2004-01-02 | NTGR | -0.100% | -9.7% | 1303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00800 | 76.6% | -0.6124% | -5.9% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.01082 | 50.4% | -0.5459% | -5.3% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | -0.01490 | -35.2% | 0.5251% | 5.1% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01108 | 46.9% | -0.5195% | -5.0% |  |
| 2021-01-06 | WFSL@2004-01-02 | WAFD | 0.04853 | 9.5% | 0.4591% | 4.5% |  |
| 2021-01-25 | TR@2004-01-02 | TR | 0.02901 | 15.7% | 0.4542% | 4.4% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.00787 | 57.1% | -0.4496% | -4.4% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.01816 | -24.2% | -0.4388% | -4.3% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | 0.01329 | 32.3% | 0.4296% | 4.2% |  |
| 2020-03-24 | CRMT@2004-01-02 | CRMT | -0.01597 | 25.6% | -0.4090% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 123% of the gross P&L (13% of the absolute contributions); top 10 names: 94%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.69% against 0.66%).
- Against the market: long side 1.35% a year (Sharpe 0.42), short side -0.70% (Sharpe -0.27; positive = its names lagged the market); long share 207%. Raw: long 9.24%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.16% | -0.12 | 0.22 |
| mid | -71% | -0.47% | -0.30 | 0.30 |
| high | 196% | 1.29% | 0.68 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QDEL@2004-01-02 | QDEL | 0.158% | 24.1% | 670 |
| LH@2004-01-02 | LH | 0.125% | 19.0% | 1073 |
| ASIXw@2016-09-15 | ASIX | -0.124% | -18.9% | 451 |
| BKS@2004-01-02 | BKS | 0.096% | 14.7% | 1052 |
| WFSL@2004-01-02 | WAFD | 0.096% | 14.6% | 1488 |
| VRTS@2009-01-02 | VRTS | -0.095% | -14.5% | 1526 |
| FII@2004-01-02 | FHI | 0.095% | 14.5% | 1028 |
| WLP@2004-01-02 | ANTM | 0.092% | 14.0% | 1971 |
| ACOR@2006-02-10 | ACOR | 0.091% | 13.8% | 208 |
| ORCL@2004-01-02 | ORCL | 0.086% | 13.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | LCC@2005-09-27 | AAL | -0.01756 | 35.8% | -0.6286% | -9.6% |  |
| 2020-03-24 | SWKS@2004-01-02 | SWKS | 0.03688 | 16.5% | 0.6071% | 9.3% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.01072 | 50.4% | -0.5406% | -8.3% |  |
| 2020-12-18 | QLYS@2012-09-28 | QLYS | 0.02808 | 18.7% | 0.5242% | 8.0% |  |
| 2021-01-25 | TR@2004-01-02 | TR | 0.03101 | 15.7% | 0.4856% | 7.4% |  |
| 2017-02-09 | VSTO@2015-02-10 | VSTO | -0.02579 | -18.6% | 0.4799% | 7.3% |  |
| 2020-03-24 | MHP@2004-01-02 | SPGI | 0.03220 | 13.9% | 0.4461% | 6.8% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.01802 | -24.3% | -0.4386% | -6.7% |  |
| 2020-03-20 | SSD@2004-01-02 | SSD | 0.02730 | -15.7% | -0.4289% | -6.5% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.01754 | -24.2% | -0.4238% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.61 | -0.29 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **21,338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
