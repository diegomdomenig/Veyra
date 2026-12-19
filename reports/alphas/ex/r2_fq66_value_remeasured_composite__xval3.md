# r2_fq66_value_remeasured_composite__xval3

Rank of the main score less its fit on the ranks of EBIT / EV, E/P and book-to-price within industry (FQ49's __xval set).

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 118% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.35 |
| residual Sharpe after momentum and reversal | 0.90 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.37 |
| rank IC x 100 | 0.02 | 0.20 |
| IC t-stat | 0.17 | 1.26 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.05 |
| Sharpe, gross, best-net half-life | 0.37 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.12 |
| best-net half-life | 2 | 2 |
| style R² | 0.70 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.90** | -0.37 | -0.02 | 0.40 |
| unsmoothed (h0) | 0.43 | 0.90 | -0.37 | -0.02 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | -0.38 | -0.03 | 0.06 | -0.15 | -0.62 | 0.07 | -0.54 | 0.04 | 0.45 | 0.36 | 0.47 | 0.38 | -0.44 | 0.70 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.43 | 0.19% | 0.71% | 5.6% |
| 2 | 0.13 | 0.37 | 0.34% | 0.40% | 3.1% |
| 5 | 0.11 | 0.33 | 0.30% | 0.33% | 2.6% |
| 10 | 0.08 | 0.29 | 0.22% | 0.30% | 2.4% |
| 20 | 0.04 | 0.24 | 0.12% | 0.29% | 2.3% |
| 40 | -0.00 | 0.19 | -0.01% | 0.27% | 2.2% |
| 60 | -0.03 | 0.17 | -0.07% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.00 | -0.01 | -0.02 | -0.02 | -0.03 | -0.03 | -0.04 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.07 | -0.06 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.43 | -0.25 | 0.43 | -0.25 | 0.31 | -0.15 |
| 2013 | 0.44 | 2.06 | 1.34 | 2.06 | 1.34 | 1.89 | 1.41 |
| 2014 | 0.53 | 1.50 | 0.82 | 1.50 | 0.82 | 1.33 | 0.89 |
| 2015 | -0.38 | -0.34 | -0.71 | -0.34 | -0.71 | -0.45 | -0.70 |
| 2016 | 0.97 | 2.66 | 2.30 | 2.66 | 2.30 | 2.52 | 2.28 |
| 2017 | -0.17 | -0.21 | -0.62 | -0.21 | -0.62 | -0.29 | -0.57 |
| 2018 | 0.05 | 0.32 | -0.12 | 0.32 | -0.12 | 0.16 | -0.14 |
| 2019 | -0.68 | -0.24 | -0.63 | -0.24 | -0.63 | -0.26 | -0.53 |
| 2020 | -1.13 | -0.98 | -1.21 | -0.98 | -1.21 | -1.03 | -1.19 |
| 2021 | 0.46 | 1.33 | 1.08 | 1.33 | 1.08 | 1.43 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: 118% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.09% against 1.15%).
- Against the market: long side 0.90% a year (Sharpe 0.66), short side 0.26% (Sharpe 0.14; positive = its names lagged the market); long share 78%. Raw: long 8.78%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.84% | 0.83 | 0.32 |
| mid | 1% | 0.01% | 0.01 | 0.33 |
| high | 26% | 0.30% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | 0.047% | 4.1% | 1070 |
| DXCM@2005-04-14 | DXCM | -0.045% | -3.9% | 2479 |
| BOOT@2014-10-30 | BOOT | -0.045% | -3.9% | 1471 |
| WST@2004-01-02 | WST | -0.045% | -3.9% | 2517 |
| MED@2004-01-02 | MED | 0.044% | 3.8% | 2465 |
| SGMS@2004-01-02 | SGMS | 0.040% | 3.5% | 2100 |
| GES@2004-01-02 | GES | 0.039% | 3.4% | 2517 |
| CDIS@2004-01-02 | HLX | 0.039% | 3.4% | 1968 |
| CSGP@2004-01-02 | CSGP | -0.038% | -3.3% | 2480 |
| ENPH@2012-03-30 | ENPH | -0.038% | -3.3% | 705 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00150 | 230.9% | -0.3468% | -3.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00203 | 85.2% | 0.1732% | 1.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00188 | 84.2% | 0.1586% | 1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00125 | 121.7% | -0.1524% | -1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00169 | 87.7% | 0.1484% | 1.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00189 | 75.0% | 0.1414% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1392% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00104 | 130.0% | -0.1352% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00091 | 146.0% | -0.1329% | -1.2% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00220 | 58.3% | 0.1284% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.06 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **78,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
