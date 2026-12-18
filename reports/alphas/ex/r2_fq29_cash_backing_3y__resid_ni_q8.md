# r2_fq29_cash_backing_3y__resid_ni_q8

__resid_ni over 8 quarters: the 8-quarter score at equal 8-quarter profitability.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.10 / 1.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.38 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 4.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.37 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.98 |
| residual Sharpe after momentum and reversal | 1.10 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 1.00 |
| rank IC x 100 | 0.31 | 0.34 |
| IC t-stat | 4.38 | 4.43 |
| P&L t-stat, gross, unsmoothed | 3.37 | 3.13 |
| Sharpe, gross, best-net half-life | 1.05 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.64 |
| best-net half-life | 0 | 0 |
| style R² | 0.12 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **1.10** | 0.08 | -0.05 | 0.08 |
| unsmoothed (h0) | 1.05 | 1.10 | 0.08 | -0.05 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.09 | 0.01 | 0.01 | 0.00 | -0.03 | 0.16 | 0.12 | -0.05 | 0.04 | -0.15 | -0.24 | -0.15 | -0.15 | 0.04 | 0.12 | 1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.66 | 1.05 | 1.00% | 0.34% | 2.7% |
| 2 | 0.62 | 0.98 | 0.94% | 0.30% | 2.4% |
| 5 | 0.60 | 0.96 | 0.92% | 0.29% | 2.3% |
| 10 | 0.59 | 0.93 | 0.89% | 0.28% | 2.2% |
| 20 | 0.56 | 0.91 | 0.86% | 0.27% | 2.2% |
| 40 | 0.54 | 0.88 | 0.83% | 0.26% | 2.1% |
| 60 | 0.52 | 0.86 | 0.81% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.29 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.64 | 0.15 | 0.64 | 0.15 | 0.64 | 0.15 |
| 2013 | 0.24 | 0.74 | 0.23 | 0.74 | 0.23 | 0.74 | 0.23 |
| 2014 | 0.54 | 1.49 | 1.07 | 1.49 | 1.07 | 1.49 | 1.07 |
| 2015 | 0.34 | 2.02 | 1.59 | 2.02 | 1.59 | 2.02 | 1.59 |
| 2016 | 0.10 | 0.61 | 0.24 | 0.61 | 0.24 | 0.61 | 0.24 |
| 2017 | 0.33 | 0.71 | 0.24 | 0.71 | 0.24 | 0.71 | 0.24 |
| 2018 | 0.84 | 2.42 | 2.06 | 2.42 | 2.06 | 2.42 | 2.06 |
| 2019 | 0.11 | -0.13 | -0.52 | -0.13 | -0.52 | -0.13 | -0.52 |
| 2020 | -0.23 | -0.40 | -0.77 | -0.40 | -0.77 | -0.40 | -0.77 |
| 2021 | 0.56 | 2.32 | 2.02 | 2.32 | 2.02 | 2.32 | 2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 18% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.59% against 1.59%).
- Against the market: long side 0.65% a year (Sharpe 0.46), short side 0.96% (Sharpe 0.68; positive = its names lagged the market); long share 40%. Raw: long 8.51%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.39% | 0.46 | 0.33 |
| mid | 37% | 0.59% | 0.67 | 0.33 |
| high | 39% | 0.62% | 0.81 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.065% | 4.1% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.052% | -3.3% | 2430 |
| MED@2004-01-02 | MED | 0.050% | 3.1% | 2426 |
| UNT@2004-01-02 | UNT | 0.047% | 3.0% | 1929 |
| NVDA@2004-01-02 | NVDA | 0.045% | 2.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.043% | -2.7% | 1471 |
| FTNT@2009-11-18 | FTNT | 0.042% | 2.6% | 2429 |
| CDIS@2004-01-02 | HLX | 0.042% | 2.6% | 1968 |
| STRP@2013-08-01 |  | 0.039% | 2.5% | 565 |
| WFR@2004-01-02 | SUNE | 0.039% | 2.4% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00154 | 199.7% | -0.3076% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00106 | 281.1% | 0.2985% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00149 | 170.8% | -0.2543% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00144 | 171.6% | -0.2465% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2284% | -1.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00220 | 97.6% | -0.2151% | -1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00150 | 130.4% | -0.1955% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00128 | 146.0% | -0.1873% | -1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00188 | -92.8% | 0.1744% | 1.1% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00135 | 121.7% | -0.1641% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.33 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **38,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
