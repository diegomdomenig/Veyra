# r2_fc32_cash_confirmation__h120

The main held 120 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC32 e).

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.14 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.17 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -363% / 13% / -29% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 6.01 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0059 / 6.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.08 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.08 |
| residual Sharpe after momentum and reversal | -0.14 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.11 |
| rank IC x 100 | 0.49 | 0.57 |
| IC t-stat | 6.01 | 5.90 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.23 |
| Sharpe, gross, best-net half-life | 0.15 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.18 |
| best-net half-life | 60 | 40 |
| style R² | 0.49 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.15 | **-0.14** | 0.28 | -0.00 | 0.46 |
| unsmoothed (h0) | 0.10 | -0.22 | 0.26 | 0.00 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.18 | -0.04 | 0.03 | -0.01 | -0.06 | 0.59 | -0.02 | 0.20 | 0.20 | -0.21 | -0.25 | 0.03 | -0.13 | 0.32 | 0.49 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.10 | -0.64% | 0.57% | 4.5% |
| 2 | -0.36 | 0.05 | -0.63% | 0.47% | 3.7% |
| 5 | -0.34 | 0.04 | -0.61% | 0.43% | 3.4% |
| 10 | -0.29 | 0.07 | -0.52% | 0.40% | 3.2% |
| 20 | -0.21 | 0.13 | -0.37% | 0.36% | 2.9% |
| 40 | -0.16 | 0.15 | -0.30% | 0.33% | 2.6% |
| 60 | -0.15 | 0.15 | -0.28% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.46 | 0.44 | 0.43 | 0.42 | 0.41 | 0.40 | 0.40 | 0.38 | 0.38 | 0.39 | 0.39 | 0.38 | 0.38 | 0.38 | 0.38 | 0.39 | 0.38 | 0.38 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 1.54 | 1.19 | 0.98 | 0.37 | 1.45 | 1.12 |
| 2013 | 0.38 | -0.60 | -1.07 | -0.49 | -1.26 | -0.57 | -1.00 |
| 2014 | 0.58 | 1.20 | 0.66 | 0.64 | -0.16 | 1.43 | 0.90 |
| 2015 | 1.20 | 1.22 | 0.91 | 1.32 | 0.85 | 1.27 | 0.97 |
| 2016 | 0.44 | -1.19 | -1.51 | -0.52 | -1.05 | -1.28 | -1.57 |
| 2017 | 1.08 | 0.31 | -0.05 | 1.40 | 0.83 | 0.16 | -0.17 |
| 2018 | 0.12 | -0.22 | -0.61 | -0.95 | -1.58 | -0.05 | -0.41 |
| 2019 | -0.29 | -2.11 | -2.51 | -2.03 | -2.64 | -1.99 | -2.37 |
| 2020 | 0.06 | -0.54 | -0.74 | -0.79 | -1.07 | -0.61 | -0.81 |
| 2021 | 0.78 | 2.13 | 1.85 | 1.94 | 1.51 | 2.10 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.15

- Top 1% of name-days: -363% of the gross P&L (13% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.31% against 0.28%).
- Against the market: long side 0.29% a year (Sharpe 0.23), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 106%. Raw: long 8.16%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.29 |
| mid | 70% | 0.20% | 0.22 | 0.32 |
| high | 30% | 0.08% | 0.08 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMZN@2004-01-02 | AMZN | -0.052% | -18.5% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.046% | 16.4% | 2205 |
| CRM@2004-06-23 | CRM | -0.044% | -15.9% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.042% | 14.8% | 2517 |
| GPS@2004-01-02 | GPS | -0.040% | -14.4% | 2517 |
| W@2014-10-02 | W | -0.040% | -14.3% | 1294 |
| NIHD@2004-01-02 | NIHD | 0.037% | 13.3% | 420 |
| EDMC@2009-10-02 | EDMC | 0.036% | 13.0% | 120 |
| STRP@2013-08-01 |  | -0.034% | -12.2% | 565 |
| CENX@2004-01-02 | CENX | -0.032% | -11.6% | 1631 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00153 | 171.6% | -0.2626% | -9.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00183 | 95.9% | 0.1753% | 6.3% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | -0.00524 | -29.8% | 0.1561% | 5.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00120 | 130.0% | 0.1556% | 5.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1505% | -5.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1428% | -5.1% |  |
| 2012-06-07 | MW@2004-01-02 | MW | 0.00706 | -18.9% | -0.1334% | -4.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00106 | 124.5% | 0.1325% | 4.7% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.00832 | 15.7% | -0.1311% | -4.7% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00657 | -19.7% | 0.1296% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -691% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.19% against 0.18%).
- Against the market: long side 0.39% a year (Sharpe 0.33), short side -0.21% (Sharpe -0.20; positive = its names lagged the market); long share 220%. Raw: long 8.26%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.06% | 0.07 | 0.29 |
| mid | 4% | 0.01% | 0.01 | 0.32 |
| high | 63% | 0.11% | 0.12 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.048% | 26.4% | 2517 |
| EDMC@2009-10-02 | EDMC | 0.036% | 20.0% | 120 |
| NVAX@2004-01-02 | NVAX | -0.033% | -18.2% | 985 |
| TASR@2004-01-02 | AXON | -0.033% | -18.1% | 2115 |
| NIHD@2004-01-02 | NIHD | 0.033% | 18.0% | 420 |
| UNFI@2004-01-02 | UNFI | 0.032% | 17.9% | 1023 |
| AMZN@2004-01-02 | AMZN | -0.031% | -17.3% | 2517 |
| DDS@2004-01-02 | DDS | 0.031% | 17.1% | 2517 |
| STRP@2013-08-01 |  | -0.030% | -16.8% | 565 |
| MSTR@2004-01-02 | MSTR | -0.029% | -16.2% | 2119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-31 | RSH@2004-01-02 | RSH | -0.00631 | -29.8% | 0.1880% | 10.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1550% | -8.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00076 | 193.5% | 0.1474% | 8.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1444% | -8.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00154 | 92.5% | 0.1424% | 7.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00109 | 124.5% | 0.1363% | 7.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1267% | -7.0% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00619 | 18.8% | -0.1164% | -6.4% |  |
| 2012-01-11 | URBN@2004-01-02 | URBN | -0.00603 | -18.6% | 0.1124% | 6.2% |  |
| 2012-07-06 | INFA@2004-01-02 | INFA | 0.00406 | -27.6% | -0.1120% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.43 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **77,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
