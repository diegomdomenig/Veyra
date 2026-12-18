# r2_in1_buy_scaled__bps10_h120

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 10 bp of market cap; size LB, decayed over 120 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.01 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1292% / 36% / 253% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.66 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0046 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.28% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | 0.09 |
| residual Sharpe after momentum and reversal | 0.09 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | -0.03 |
| rank IC x 100 | 0.60 | -0.09 |
| IC t-stat | 2.66 | -0.58 |
| P&L t-stat, gross, unsmoothed | 0.13 | 0.27 |
| Sharpe, gross, best-net half-life | 0.12 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.12 | **0.09** | -0.03 | 0.05 | 0.00 |
| unsmoothed (h0) | 0.04 | 0.08 | -0.08 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.09 | 0.11 | -0.11 | 0.03 | 0.12 | -0.03 | -0.09 | -0.03 | -0.04 | 0.01 | 0.03 | -0.13 | 0.03 | 0.02 | 0.06 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.04 | -0.83% | 0.76% | 6.0% |
| 2 | -0.21 | -0.01 | -0.78% | 0.52% | 4.1% |
| 5 | -0.18 | 0.01 | -0.68% | 0.47% | 3.7% |
| 10 | -0.16 | 0.02 | -0.61% | 0.44% | 3.5% |
| 20 | -0.15 | 0.03 | -0.55% | 0.41% | 3.2% |
| 40 | -0.09 | 0.09 | -0.33% | 0.39% | 3.1% |
| 60 | -0.07 | 0.12 | -0.23% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.58 | 0.58 | 0.59 | 0.54 | 0.57 | 0.49 | 0.47 | 0.49 | 0.46 | 0.48 | 0.55 | 0.56 | 0.57 | 0.57 | 0.55 | 0.57 | 0.57 | 0.54 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.88 | 0.36 | 0.17 | -0.45 | -0.71 | 0.36 | 0.17 |
| 2013 | 0.56 | 0.06 | -0.14 | -0.64 | -1.11 | 0.06 | -0.14 |
| 2014 | 0.93 | -0.62 | -0.81 | -2.06 | -2.42 | -0.62 | -0.81 |
| 2015 | 1.65 | -0.17 | -0.34 | 0.07 | -0.16 | -0.17 | -0.34 |
| 2016 | -0.03 | 1.43 | 1.24 | 1.37 | 1.11 | 1.43 | 1.24 |
| 2017 | 0.37 | -1.92 | -2.11 | -0.84 | -1.08 | -1.92 | -2.11 |
| 2018 | 0.09 | -0.41 | -0.61 | 0.00 | -0.23 | -0.41 | -0.61 |
| 2019 | 0.39 | 2.51 | 2.35 | 1.90 | 1.70 | 2.51 | 2.35 |
| 2020 | 0.04 | -0.05 | -0.23 | 0.46 | 0.25 | -0.05 | -0.23 |
| 2021 | 1.79 | -0.47 | -0.64 | 0.11 | -0.13 | -0.47 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.12

- Top 1% of name-days: 1292% of the gross P&L (36% of the absolute contributions); top 10 names: 253%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against 0.40%).
- Against the market: long side 0.64% a year (Sharpe 0.15), short side -0.28% (Sharpe -0.12; positive = its names lagged the market); long share 177%. Raw: long 8.53%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.15% | -0.06 | 0.43 |
| mid | -40% | -0.16% | -0.07 | 0.34 |
| high | 179% | 0.71% | 0.50 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.346% | 87.5% | 2517 |
| GEVA@2011-11-04 |  | 0.267% | 67.6% | 669 |
| TDG@2006-03-15 | TDG | 0.217% | 54.8% | 2517 |
| CWH@2016-10-07 | CWH | 0.196% | 49.6% | 1070 |
| CNAC@2017-08-10 | DMTK | -0.190% | -48.1% | 213 |
| ITCI@2014-01-31 | ITCI | 0.189% | 47.8% | 1595 |
| OVAS@2013-04-30 | OVAS | -0.189% | -47.7% | 463 |
| VNCE@2013-11-22 | VNCE | -0.186% | -47.0% | 188 |
| IMMU@2004-01-02 |  | 0.176% | 44.4% | 926 |
| UPWK@2018-10-03 | UPWK | 0.173% | 43.7% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00902 | 193.5% | 1.7453% | 44.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.01392 | 108.3% | 1.5075% | 38.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.01170 | 112.2% | 1.3124% | 33.2% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.01693 | -73.9% | -1.2508% | -31.7% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.01461 | -73.9% | -1.0795% | -27.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.01400 | 75.0% | 1.0496% | 26.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00998 | 103.9% | 1.0367% | 26.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00601 | 171.6% | 1.0320% | 26.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00767 | 98.0% | 0.7521% | 19.0% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01499 | -49.8% | -0.7459% | -18.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 3532% of the gross P&L (43% of the absolute contributions); top 10 names: 1085%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.15% against 0.16%).
- Against the market: long side 0.45% a year (Sharpe 0.10), short side -0.31% (Sharpe -0.14; positive = its names lagged the market); long share 326%. Raw: long 8.21%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -313% | -0.49% | -0.18 | 0.39 |
| mid | -14% | -0.02% | -0.01 | 0.31 |
| high | 427% | 0.67% | 0.44 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UPWK@2018-10-03 | UPWK | 0.264% | 167.0% | 444 |
| CWH@2016-10-07 | CWH | 0.239% | 151.4% | 946 |
| CUTR@2004-03-31 | CUTR | 0.232% | 146.8% | 883 |
| SGEN@2004-01-02 | SGEN | 0.204% | 129.4% | 2314 |
| TDG@2006-03-15 | TDG | 0.203% | 128.4% | 2314 |
| RCAP@2013-06-05 | RCAP | -0.202% | -128.2% | 245 |
| IMMU@2004-01-02 |  | 0.200% | 126.6% | 926 |
| BOOT@2014-10-30 | BOOT | 0.195% | 123.3% | 1347 |
| MDCO@2004-01-02 |  | 0.193% | 122.3% | 1955 |
| ITCI@2014-01-31 | ITCI | 0.186% | 117.7% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00980 | 193.5% | 1.8954% | 120.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.01469 | 112.2% | 1.6476% | 104.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00732 | 171.6% | 1.2552% | 79.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01099 | 98.0% | 1.0769% | 68.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01192 | 87.7% | 1.0457% | 66.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00954 | 103.9% | 0.9905% | 62.8% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | 0.01857 | 53.0% | 0.9848% | 62.4% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.01230 | -73.9% | -0.9093% | -57.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.01488 | 59.9% | 0.8913% | 56.5% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01640 | -49.8% | -0.8160% | -51.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.50 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **14,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
