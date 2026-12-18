# r2_fs78_opinc_reclass_shift__ctrl_dom

Control: change in operating margin over 252 sessions, whole universe.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.38 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1398% / 12% / -190% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | -0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | -0.21 |
| residual Sharpe after momentum and reversal | -0.38 | -0.36 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.23 |
| rank IC x 100 | 0.31 | 0.33 |
| IC t-stat | 3.56 | 3.33 |
| P&L t-stat, gross, unsmoothed | -0.14 | -0.68 |
| Sharpe, gross, best-net half-life | -0.05 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.04 | **-0.38** | 0.26 | 0.00 | 0.42 |
| unsmoothed (h0) | -0.04 | -0.38 | 0.26 | 0.00 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.04 | 0.04 | 0.00 | 0.00 | 0.47 | 0.00 | 0.34 | 0.11 | -0.25 | -0.21 | -0.06 | -0.17 | 0.40 | 0.38 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.04 | -0.75% | 0.42% | 3.3% |
| 2 | -0.46 | -0.12 | -0.81% | 0.36% | 2.8% |
| 5 | -0.48 | -0.15 | -0.85% | 0.34% | 2.7% |
| 10 | -0.49 | -0.17 | -0.86% | 0.32% | 2.6% |
| 20 | -0.48 | -0.16 | -0.84% | 0.31% | 2.5% |
| 40 | -0.43 | -0.11 | -0.74% | 0.30% | 2.4% |
| 60 | -0.37 | -0.05 | -0.64% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.29 | 0.27 | 0.27 | 0.26 | 0.25 | 0.25 | 0.24 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 | 0.22 | 0.22 | 0.22 | 0.23 | 0.23 | 0.23 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 0.11 | -0.33 | 0.11 | -0.33 | 0.41 | 0.05 |
| 2013 | 0.34 | 0.50 | -0.03 | 0.50 | -0.03 | 0.82 | 0.40 |
| 2014 | 0.35 | 0.62 | 0.04 | 0.62 | 0.04 | 0.93 | 0.45 |
| 2015 | 0.58 | 0.48 | 0.12 | 0.48 | 0.12 | 0.45 | 0.14 |
| 2016 | 0.03 | -1.75 | -2.12 | -1.75 | -2.12 | -2.12 | -2.42 |
| 2017 | 0.72 | 1.03 | 0.65 | 1.03 | 0.65 | 0.12 | -0.17 |
| 2018 | 0.22 | 0.21 | -0.21 | 0.21 | -0.21 | 0.20 | -0.13 |
| 2019 | -0.47 | -2.11 | -2.54 | -2.11 | -2.54 | -1.85 | -2.22 |
| 2020 | 0.10 | -0.28 | -0.54 | -0.28 | -0.54 | -0.05 | -0.34 |
| 2021 | 0.49 | 0.95 | 0.61 | 0.95 | 0.61 | 0.79 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.04

- Top 1% of name-days: 1398% of the gross P&L (12% of the absolute contributions); top 10 names: -190%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.11% against -0.08%).
- Against the market: long side 0.18% a year (Sharpe 0.11), short side -0.26% (Sharpe -0.20; positive = its names lagged the market); long share -238%. Raw: long 8.05%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 231% | -0.18% | -0.19 | 0.31 |
| mid | -249% | 0.19% | 0.20 | 0.33 |
| high | 117% | -0.09% | -0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.088% | -114.3% | 2291 |
| TSLA@2010-06-29 | TSLA | 0.070% | -91.5% | 2226 |
| X@2004-01-02 | X | -0.059% | 76.6% | 2517 |
| MNK@2013-07-01 | MNK | 0.049% | -63.1% | 1185 |
| TTD@2016-09-21 | TTD | -0.048% | 62.1% | 974 |
| STRP@2013-08-01 |  | -0.046% | 60.1% | 565 |
| TDOC@2015-07-01 | TDOC | 0.046% | -59.5% | 1216 |
| WFR@2004-01-02 | SUNE | 0.046% | -59.2% | 671 |
| NVCR@2015-10-02 | NVCR | 0.046% | -59.1% | 1113 |
| ANGI@2011-11-17 | ANGI | -0.044% | 57.7% | 1745 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00133 | 151.2% | -0.2015% | 26.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00149 | 130.4% | 0.1939% | -25.2% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00787 | 23.8% | 0.1877% | -24.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00202 | -92.8% | 0.1871% | -24.3% | yes |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00321 | 55.4% | 0.1778% | -23.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00181 | 95.2% | -0.1726% | 22.4% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00290 | 54.5% | -0.1578% | 20.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00161 | 95.9% | 0.1542% | -20.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00133 | 112.4% | 0.1490% | -19.4% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00307 | -48.4% | -0.1488% | 19.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.35 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **39,328**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
