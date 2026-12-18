# r2_fc8_profit_trend__ctrl_gpa

Control: the gross-profitability level, mean of the last 4 quarters' gross_profit_q / assets[1] (same rows and dating as the main).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.76 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.77 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.61 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.35% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 0.17% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.38 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.38 |
| residual Sharpe after momentum and reversal | 0.76 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.38 |
| rank IC x 100 | 0.63 | 0.57 |
| IC t-stat | 4.61 | 3.68 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.18 |
| Sharpe, gross, best-net half-life | 0.76 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.22 |
| best-net half-life | 20 | 10 |
| style R² | 0.50 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.76 | **0.76** | 0.30 | -0.06 | 0.31 |
| unsmoothed (h0) | 0.74 | 0.72 | 0.31 | -0.05 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.26 | 0.02 | 0.03 | 0.05 | -0.03 | 0.46 | 0.10 | 0.40 | 0.08 | -0.35 | -0.50 | -0.20 | -0.39 | 0.30 | 0.50 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 0.74 | 1.27% | 0.32% | 2.5% |
| 2 | 0.52 | 0.74 | 1.30% | 0.28% | 2.2% |
| 5 | 0.54 | 0.75 | 1.32% | 0.27% | 2.2% |
| 10 | 0.55 | 0.76 | 1.34% | 0.27% | 2.1% |
| 20 | 0.55 | 0.76 | 1.35% | 0.27% | 2.1% |
| 40 | 0.54 | 0.76 | 1.32% | 0.27% | 2.1% |
| 60 | 0.54 | 0.75 | 1.30% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.62 | 0.63 | 0.63 | 0.62 | 0.62 | 0.63 | 0.63 | 0.63 | 0.62 | 0.62 | 0.61 | 0.62 | 0.61 | 0.61 | 0.61 | 0.62 | 0.62 | 0.62 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -2.56 | -2.88 | -2.58 | -2.95 | -2.56 | -2.88 |
| 2013 | -0.34 | -0.74 | -1.09 | -0.77 | -1.15 | -0.74 | -1.09 |
| 2014 | 0.73 | 1.42 | 1.17 | 1.43 | 1.17 | 1.42 | 1.17 |
| 2015 | 1.13 | 1.56 | 1.36 | 1.53 | 1.32 | 1.56 | 1.36 |
| 2016 | -0.17 | -1.02 | -1.21 | -0.98 | -1.18 | -1.02 | -1.21 |
| 2017 | 1.00 | 1.45 | 1.20 | 1.44 | 1.17 | 1.45 | 1.20 |
| 2018 | 1.87 | 3.18 | 2.98 | 3.10 | 2.88 | 3.18 | 2.98 |
| 2019 | 0.23 | -0.80 | -1.03 | -0.85 | -1.09 | -0.80 | -1.03 |
| 2020 | 1.06 | 1.85 | 1.70 | 1.72 | 1.55 | 1.85 | 1.70 |
| 2021 | 1.01 | 1.52 | 1.32 | 1.66 | 1.43 | 1.52 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.76

- Top 1% of name-days: -30% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.85% against 1.86%).
- Against the market: long side 1.70% a year (Sharpe 0.80), short side 0.17% (Sharpe 0.12; positive = its names lagged the market); long share 91%. Raw: long 9.57%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.03% | 0.93 | 0.29 |
| mid | 40% | 0.74% | 0.67 | 0.32 |
| high | 5% | 0.09% | 0.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.086% | -4.6% | 565 |
| CROX@2006-02-08 | CROX | 0.077% | 4.2% | 2121 |
| MED@2004-01-02 | MED | 0.076% | 4.1% | 2113 |
| CEY@2004-01-02 | FIS | -0.074% | -3.9% | 2517 |
| IMMU@2004-01-02 |  | -0.069% | -3.7% | 926 |
| SPWRA@2008-09-30 | SPWR | -0.067% | -3.6% | 2205 |
| NVDA@2004-01-02 | NVDA | 0.066% | 3.5% | 2517 |
| TASR@2004-01-02 | AXON | 0.065% | 3.5% | 2115 |
| UNH@2004-01-02 | UNH | 0.064% | 3.4% | 2517 |
| TWP@2004-01-02 | TREX | 0.064% | 3.4% | 2116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00229 | 170.8% | -0.3916% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00244 | 151.2% | -0.3696% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00197 | 172.2% | -0.3397% | -1.8% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01326 | 18.5% | -0.2458% | -1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00259 | -92.8% | 0.2405% | 1.3% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00159 | 146.0% | 0.2327% | 1.3% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.01022 | 22.1% | 0.2255% | 1.2% |  |
| 2012-07-24 | DV@2004-01-02 | DV | 0.00898 | -24.5% | -0.2204% | -1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00296 | 68.6% | -0.2033% | -1.1% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.01057 | 17.3% | 0.1824% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: -34% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.83% against 1.83%).
- Against the market: long side 1.70% a year (Sharpe 0.80), short side 0.14% (Sharpe 0.10; positive = its names lagged the market); long share 92%. Raw: long 9.57%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.04% | 0.93 | 0.29 |
| mid | 39% | 0.71% | 0.63 | 0.32 |
| high | 5% | 0.09% | 0.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.085% | -4.6% | 565 |
| CROX@2006-02-08 | CROX | 0.076% | 4.1% | 2121 |
| MED@2004-01-02 | MED | 0.074% | 4.0% | 2113 |
| CEY@2004-01-02 | FIS | -0.073% | -4.0% | 2517 |
| IMMU@2004-01-02 |  | -0.068% | -3.7% | 926 |
| NVDA@2004-01-02 | NVDA | 0.067% | 3.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.066% | -3.6% | 2205 |
| TASR@2004-01-02 | AXON | 0.064% | 3.5% | 2115 |
| UNH@2004-01-02 | UNH | 0.064% | 3.5% | 2517 |
| TWP@2004-01-02 | TREX | 0.063% | 3.5% | 2116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00234 | 170.8% | -0.3998% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00250 | 151.2% | -0.3781% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00195 | 172.2% | -0.3362% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00175 | 146.0% | 0.2555% | 1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00265 | -92.8% | 0.2460% | 1.3% | yes |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.01102 | 22.1% | 0.2432% | 1.3% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01290 | 18.5% | -0.2393% | -1.3% |  |
| 2012-07-24 | DV@2004-01-02 | DV | 0.00873 | -24.5% | -0.2142% | -1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00309 | 68.6% | -0.2122% | -1.2% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.01050 | 17.3% | 0.1812% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.69 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **39,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
