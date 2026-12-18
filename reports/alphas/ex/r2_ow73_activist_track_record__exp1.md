# r2_ow73_activist_track_record__exp1

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; experience only: v if n >= 1.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.36** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.37 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.36 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -244% / 50% / -13% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0135 / 2.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -2.65% |
| daily turnover | 5.6% |
| cost-model cost a year | 3.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.95% / -0.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.36 | -0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.36 | -0.24 |
| residual Sharpe after momentum and reversal | -0.37 | -0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.36 | -0.26 |
| rank IC x 100 | 0.07 | -0.19 |
| IC t-stat | 0.42 | -1.17 |
| P&L t-stat, gross, unsmoothed | -1.16 | -0.78 |
| Sharpe, gross, best-net half-life | -0.36 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.38 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.36 | **-0.37** | -0.14 | 0.09 | 0.02 |
| unsmoothed (h0) | -0.36 | -0.37 | -0.14 | 0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.08 | 0.02 | -0.02 | 0.06 | -0.13 | -0.09 | -0.06 | 0.03 | 0.04 | 0.09 | 0.07 | 0.13 | -0.03 | 0.04 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.36 | -2.65% | 0.71% | 5.6% |
| 2 | -0.59 | -0.42 | -2.77% | 0.55% | 4.4% |
| 5 | -0.62 | -0.46 | -2.89% | 0.49% | 3.9% |
| 10 | -0.67 | -0.52 | -3.03% | 0.45% | 3.6% |
| 20 | -0.74 | -0.59 | -3.21% | 0.42% | 3.3% |
| 40 | -0.86 | -0.70 | -3.44% | 0.38% | 3.0% |
| 60 | -0.95 | -0.78 | -3.53% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.04 | 0.04 | 0.04 | 0.05 | 0.04 | 0.09 | 0.13 | 0.15 | 0.15 | 0.12 | 0.14 | 0.12 | 0.13 | 0.12 | 0.10 | 0.12 | 0.09 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.10 | -0.31 | -0.10 | -0.31 | -0.10 | -0.31 |
| 2013 | 0.35 | -0.08 | -0.31 | -0.08 | -0.31 | -0.08 | -0.31 |
| 2014 | -0.03 | 0.25 | -0.03 | 0.25 | -0.03 | 0.25 | -0.03 |
| 2015 | -0.56 | -1.27 | -1.54 | -1.27 | -1.54 | -1.27 | -1.54 |
| 2016 | -0.34 | 0.35 | 0.17 | 0.35 | 0.17 | 0.35 | 0.17 |
| 2017 | 0.09 | 0.80 | 0.60 | 0.80 | 0.60 | 0.80 | 0.60 |
| 2018 | -0.68 | -0.02 | -0.29 | -0.02 | -0.29 | -0.02 | -0.29 |
| 2019 | 1.14 | 0.54 | 0.34 | 0.54 | 0.34 | 0.54 | 0.34 |
| 2020 | -0.22 | -2.51 | -2.66 | -2.51 | -2.66 | -2.51 | -2.66 |
| 2021 | 0.85 | -0.51 | -0.73 | -0.51 | -0.73 | -0.51 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.36

- Top 1% of name-days: -244% of the gross P&L (50% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -1.61% against -1.69%).
- Against the market: long side -0.95% a year (Sharpe -0.18), short side -0.70% (Sharpe -0.34; positive = its names lagged the market); long share 58%. Raw: long 6.88%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.87% | -0.29 | 0.30 |
| mid | 13% | -0.23% | -0.06 | 0.36 |
| high | 35% | -0.59% | -0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.385% | -22.8% | 2517 |
| CSOD@2011-03-17 |  | 0.341% | -20.2% | 2392 |
| CSTR@2004-01-02 |  | 0.311% | -18.4% | 1196 |
| BCRX@2004-01-02 | BCRX | -0.298% | 17.7% | 987 |
| LNG@2004-01-02 | LNG | -0.259% | 15.4% | 2517 |
| REZI@2018-10-29 | REZI | -0.259% | 15.4% | 103 |
| ACHC@2011-11-01 | ACHC | -0.245% | 14.5% | 2266 |
| CLDR@2017-04-28 |  | 0.244% | -14.5% | 883 |
| RRGB@2004-01-02 | RRGB | -0.243% | 14.4% | 2517 |
| BLOX@2012-04-20 |  | 0.241% | -14.3% | 905 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.03475 | -71.0% | -2.4676% | 14.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.03028 | 71.6% | 2.1671% | -12.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.02700 | 76.6% | 2.0681% | -12.3% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.02701 | 57.1% | 1.5432% | -9.2% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | 0.03500 | 42.2% | 1.4778% | -8.8% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.02779 | -45.7% | -1.2711% | 7.5% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.02778 | -45.5% | -1.2638% | 7.5% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.05129 | 24.4% | 1.2496% | -7.4% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.02663 | 43.3% | 1.1537% | -6.8% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.03296 | -34.7% | -1.1429% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.07 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **65,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
