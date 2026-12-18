# r2_nw1_nonews_reversal__z1

Main, only |z| >= 1 (catalogue variant b).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.49 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.96 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 16% / 4% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.44 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 16.1% |
| cost-model cost a year | 6.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 1.19% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.73 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.35 | 0.12 |
| residual Sharpe after momentum and reversal | 0.49 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.77 |
| rank IC x 100 | 0.01 | 0.04 |
| IC t-stat | 0.12 | 0.30 |
| P&L t-stat, gross, unsmoothed | 1.00 | 0.39 |
| Sharpe, gross, best-net half-life | 0.78 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.92 | **0.49** | 0.00 | 0.72 | 0.74 |
| unsmoothed (h0) | 0.35 | -0.11 | 0.04 | 0.64 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.30 | 0.06 | -0.11 | 0.07 | 0.24 | -0.21 | -0.67 | -0.01 | -0.25 | 0.12 | 0.22 | 0.18 | 0.14 | 0.03 | 0.58 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.07 | 0.35 | -21.97% | 23.25% | 184.5% |
| 2 | -1.67 | 0.87 | -5.54% | 8.17% | 64.8% |
| 5 | -0.60 | 0.92 | -1.87% | 4.50% | 35.7% |
| 10 | -0.15 | 0.91 | -0.46% | 2.95% | 23.4% |
| 20 | 0.01 | 0.78 | 0.04% | 2.03% | 16.1% |
| 40 | -0.00 | 0.58 | -0.01% | 1.51% | 12.0% |
| 60 | -0.05 | 0.47 | -0.15% | 1.33% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.07 | 0.22 | -0.03 | -0.01 | 0.05 | 0.04 | 0.01 | -0.11 | -0.06 | -0.01 | 0.11 | 0.11 | -0.08 | -0.08 | 0.07 | 0.01 | 0.11 | -0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 2.12 | -0.76 | 2.48 | -5.38 | 2.16 | 0.89 |
| 2013 | 0.06 | 1.46 | -1.91 | 0.52 | -8.31 | 0.31 | -1.13 |
| 2014 | -0.51 | -0.59 | -2.61 | -1.88 | -8.90 | -0.65 | -1.49 |
| 2015 | -0.05 | 1.05 | -0.92 | 0.84 | -5.31 | 0.06 | -0.77 |
| 2016 | -0.03 | -0.20 | -2.30 | -0.01 | -6.57 | 0.36 | -0.65 |
| 2017 | 0.07 | 2.20 | -0.17 | 1.53 | -5.66 | 1.97 | 0.82 |
| 2018 | 0.32 | 1.23 | -1.38 | 2.38 | -4.89 | 0.25 | -0.92 |
| 2019 | -0.41 | -0.12 | -2.39 | -2.46 | -8.81 | 0.91 | -0.17 |
| 2020 | 0.28 | 1.69 | 1.02 | 0.65 | -2.31 | 1.41 | 1.05 |
| 2021 | -0.11 | 1.10 | -0.20 | 0.16 | -3.88 | 1.32 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.92

- Top 1% of name-days: 63% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.91% against 2.88%).
- Against the market: long side 1.34% a year (Sharpe 0.75), short side 1.55% (Sharpe 0.93; positive = its names lagged the market); long share 46%. Raw: long 9.21%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.75% | 0.54 | 0.38 |
| mid | 44% | 1.27% | 0.91 | 0.35 |
| high | 30% | 0.86% | 0.77 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.059% | -2.0% | 1340 |
| ICPT@2012-10-11 | ICPT | -0.054% | -1.9% | 2010 |
| ALLK@2018-07-19 | ALLK | 0.041% | 1.4% | 609 |
| CHRS@2014-11-06 | CHRS | 0.040% | 1.4% | 1486 |
| WATT@2014-03-28 | WATT | 0.039% | 1.3% | 668 |
| ARVN@2018-09-27 | ARVN | -0.038% | -1.3% | 509 |
| INSM@2004-01-02 | INSM | 0.036% | 1.2% | 2033 |
| SIG@2004-11-16 | SIG | 0.035% | 1.2% | 2517 |
| RETA@2016-05-26 | RETA | 0.034% | 1.2% | 798 |
| MCRB@2015-06-26 | MCRB | 0.034% | 1.2% | 644 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00154 | 281.1% | -0.4332% | -1.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00352 | 110.5% | 0.3887% | 1.4% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00548 | 53.2% | -0.2916% | -1.0% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00389 | -61.8% | 0.2407% | 0.8% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00348 | -65.9% | -0.2294% | -0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00218 | 95.1% | -0.2072% | -0.7% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | 0.01025 | 20.1% | 0.2056% | 0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00273 | 71.5% | 0.1953% | 0.7% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00297 | 65.5% | -0.1946% | -0.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00326 | -58.4% | -0.1903% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 10% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.29% against 1.52%).
- Against the market: long side 0.66% a year (Sharpe 0.24), short side 0.89% (Sharpe 0.33; positive = its names lagged the market); long share 43%. Raw: long 8.54%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.26% | 0.51 | 0.40 |
| mid | 27% | 0.41% | 0.17 | 0.35 |
| high | -9% | -0.14% | -0.09 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.143% | 9.4% | 83 |
| ITCI@2014-01-31 | ITCI | 0.133% | 8.7% | 240 |
| CWEI@2004-01-02 |  | -0.097% | -6.3% | 270 |
| BAS@2005-12-09 | BAS | 0.095% | 6.2% | 258 |
| ICPT@2012-10-11 | ICPT | -0.081% | -5.3% | 231 |
| OYOG@2004-01-02 | GEOS | -0.081% | -5.3% | 276 |
| HAYN@2007-03-20 | HAYN | -0.079% | -5.2% | 500 |
| STMP@2004-01-02 | STMP | -0.077% | -5.0% | 286 |
| BBIO@2019-06-27 | BBIO | -0.075% | -4.9% | 54 |
| USCR@2011-02-01 | USCR | 0.074% | 4.8% | 270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00671 | 193.5% | 1.2983% | 8.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00677 | 168.1% | 1.1382% | 7.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.01063 | -72.0% | -0.7651% | -5.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00264 | 281.1% | -0.7432% | -4.9% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.01223 | -46.8% | -0.5725% | -3.8% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.01531 | 36.8% | 0.5630% | 3.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00694 | 74.1% | 0.5143% | 3.4% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.01033 | -48.9% | 0.5049% | 3.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00594 | 84.4% | 0.5015% | 3.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00659 | 74.3% | 0.4900% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.00 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **15,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
