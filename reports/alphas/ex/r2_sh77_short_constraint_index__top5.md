# r2_sh77_short_constraint_index__top5

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; tail book: -1 for the top twentieth of CI each day, 0 for the rest.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.68 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.89 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -120% / 25% / -41% |
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -2.25 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0232 / -7.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.98% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 2.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.44 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.51 | 0.34 |
| residual Sharpe after momentum and reversal | 0.68 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.59 |
| rank IC x 100 | -0.49 | -0.01 |
| IC t-stat | -2.25 | -0.04 |
| P&L t-stat, gross, unsmoothed | 1.43 | 0.92 |
| Sharpe, gross, best-net half-life | 0.73 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.33 |
| best-net half-life | 40 | 20 |
| style R² | 0.44 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.73 | **0.68** | 0.04 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.41 | 0.06 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.01 | -0.35 | 0.06 | 0.10 | -0.53 | 0.03 | -0.09 | 0.12 | 0.16 | -0.04 | 0.06 | 0.20 | 0.04 | -0.06 | 0.44 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.51 | 0.16% | 1.49% | 11.9% |
| 2 | 0.24 | 0.56 | 0.91% | 0.92% | 7.3% |
| 5 | 0.37 | 0.63 | 1.38% | 0.72% | 5.7% |
| 10 | 0.45 | 0.68 | 1.68% | 0.60% | 4.7% |
| 20 | 0.52 | 0.72 | 1.92% | 0.50% | 4.0% |
| 40 | 0.54 | 0.73 | 1.98% | 0.45% | 3.6% |
| 60 | 0.53 | 0.72 | 1.95% | 0.43% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.45 | -0.48 | -0.48 | -0.44 | -0.47 | -0.46 | -0.46 | -0.43 | -0.41 | -0.41 | -0.42 | -0.45 | -0.47 | -0.47 | -0.48 | -0.49 | -0.50 | -0.49 | -0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.54 | 1.53 | 1.31 | 1.84 | 1.27 | 1.53 | 1.31 |
| 2013 | -0.83 | 0.32 | 0.07 | -0.41 | -1.06 | 0.32 | 0.07 |
| 2014 | -0.71 | 3.34 | 3.09 | 2.67 | 1.97 | 3.34 | 3.09 |
| 2015 | -1.18 | 1.90 | 1.65 | 2.00 | 1.38 | 1.90 | 1.65 |
| 2016 | 0.14 | 1.72 | 1.49 | 0.52 | -0.07 | 1.72 | 1.49 |
| 2017 | -0.73 | 0.07 | -0.16 | -0.83 | -1.41 | 0.07 | -0.16 |
| 2018 | 0.06 | 0.65 | 0.40 | 1.24 | 0.64 | 0.65 | 0.40 |
| 2019 | -0.26 | 1.21 | 0.97 | 1.88 | 1.28 | 1.21 | 0.97 |
| 2020 | 0.11 | -1.35 | -1.53 | -1.45 | -1.81 | -1.35 | -1.53 |
| 2021 | -0.93 | 0.45 | 0.34 | 0.20 | -0.03 | 0.45 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.73

- Top 1% of name-days: -120% of the gross P&L (25% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.10% against 2.68%).
- Against the market: long side 0.45% a year (Sharpe 0.19), short side 2.21% (Sharpe 0.49; positive = its names lagged the market); long share 17%. Raw: long 8.31%, short -5.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 2.72% | 1.02 | 0.35 |
| mid | 42% | 1.13% | 0.60 | 0.36 |
| high | -43% | -1.16% | -0.52 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.204% | -7.6% | 2517 |
| STRP@2013-08-01 |  | -0.156% | -5.8% | 565 |
| RH@2012-11-02 | RH | -0.131% | -4.9% | 2055 |
| SPWRA@2008-09-30 | SPWR | -0.129% | -4.8% | 2331 |
| AVII@2004-01-02 | SRPT | -0.127% | -4.7% | 2328 |
| X@2004-01-02 | X | -0.117% | -4.4% | 2517 |
| TDOC@2015-07-01 | TDOC | -0.115% | -4.3% | 1342 |
| GME@2004-01-02 | GME | -0.112% | -4.2% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.100% | -3.7% | 985 |
| ESPR@2013-06-26 | ESPR | 0.097% | 3.6% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00406 | 199.7% | -0.8113% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00355 | 171.6% | -0.6085% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00355 | 168.1% | -0.5975% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00328 | 151.2% | -0.4954% | -1.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00555 | 86.9% | -0.4817% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00360 | 130.0% | -0.4678% | -1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00474 | 87.7% | -0.4158% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00132 | 281.1% | 0.3700% | 1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00394 | -92.8% | 0.3653% | 1.4% | yes |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00448 | -81.2% | 0.3638% | 1.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -270% of the gross P&L (27% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.23% against 1.90%).
- Against the market: long side 0.37% a year (Sharpe 0.14), short side 1.50% (Sharpe 0.32; positive = its names lagged the market); long share 20%. Raw: long 8.24%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | 2.94% | 1.12 | 0.33 |
| mid | 27% | 0.52% | 0.27 | 0.37 |
| high | -82% | -1.56% | -0.64 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.200% | -10.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.185% | -9.8% | 2328 |
| STRP@2013-08-01 |  | -0.158% | -8.3% | 565 |
| SPWRA@2008-09-30 | SPWR | -0.137% | -7.2% | 2331 |
| GTT@2013-06-17 | GTT | 0.119% | 6.3% | 819 |
| GME@2004-01-02 | GME | -0.113% | -6.0% | 2252 |
| NVAX@2004-01-02 | NVAX | -0.104% | -5.5% | 985 |
| PENN@2004-01-02 | PENN | -0.099% | -5.2% | 2485 |
| CWEI@2004-01-02 |  | -0.098% | -5.2% | 1340 |
| TDOC@2015-07-01 | TDOC | -0.098% | -5.2% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00369 | 199.7% | -0.7372% | -3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00411 | 168.1% | -0.6915% | -3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00422 | 151.2% | -0.6387% | -3.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00444 | 130.0% | -0.5767% | -3.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00466 | 97.6% | -0.4547% | -2.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00450 | 86.9% | -0.3911% | -2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00412 | -92.8% | 0.3824% | 2.0% | yes |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00463 | 82.2% | -0.3804% | -2.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00416 | 87.3% | -0.3633% | -1.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00417 | 87.0% | -0.3624% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.24 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **76,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
