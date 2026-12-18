# r2_pr20_semibeta_spread__mc_corr_mm_w126

As __mc_corr_mm over 126 sessions.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.64 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.59 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.39 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.45 | 0.33 |
| residual Sharpe after momentum and reversal | 0.64 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.35 |
| rank IC x 100 | 0.01 | -0.14 |
| IC t-stat | 0.20 | -1.66 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.02 |
| Sharpe, gross, best-net half-life | 0.53 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.55 | **0.64** | -0.05 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.45 | 0.53 | -0.04 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.13 | -0.16 | 0.01 | 0.06 | 0.03 | -0.18 | 0.05 | 0.12 | 0.02 | 0.04 | -0.04 | 0.07 | -0.04 | -0.03 | 0.13 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.45 | -0.18% | 0.56% | 4.4% |
| 2 | -0.10 | 0.44 | -0.14% | 0.50% | 3.9% |
| 5 | -0.03 | 0.47 | -0.05% | 0.45% | 3.6% |
| 10 | 0.05 | 0.52 | 0.07% | 0.41% | 3.2% |
| 20 | 0.12 | 0.55 | 0.17% | 0.37% | 2.9% |
| 40 | 0.13 | 0.53 | 0.19% | 0.34% | 2.7% |
| 60 | 0.09 | 0.47 | 0.13% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.04 | 0.04 | 0.05 | 0.06 | 0.07 | 0.08 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.41 | -0.06 | 0.76 | 0.14 | 0.26 | -0.16 |
| 2013 | 0.08 | 0.97 | 0.48 | 0.78 | 0.12 | 0.71 | 0.28 |
| 2014 | 0.20 | 1.41 | 0.94 | 1.88 | 1.26 | 1.29 | 0.85 |
| 2015 | 0.43 | 2.79 | 2.37 | 2.31 | 1.77 | 2.89 | 2.48 |
| 2016 | -0.24 | 0.48 | 0.03 | -0.25 | -0.85 | 0.66 | 0.24 |
| 2017 | -0.04 | -0.88 | -1.33 | -1.06 | -1.68 | -0.70 | -1.11 |
| 2018 | 0.22 | 0.99 | 0.48 | 1.49 | 0.78 | 0.70 | 0.23 |
| 2019 | -0.35 | -0.51 | -1.04 | -0.77 | -1.51 | -0.61 | -1.08 |
| 2020 | 0.05 | 0.72 | 0.34 | 0.39 | -0.13 | 0.73 | 0.37 |
| 2021 | -0.35 | -0.61 | -0.96 | -0.58 | -1.02 | -0.49 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.55

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.82% against 0.79%).
- Against the market: long side 0.37% a year (Sharpe 0.40), short side 0.45% (Sharpe 0.43; positive = its names lagged the market); long share 45%. Raw: long 8.21%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.33% | 0.42 | 0.34 |
| mid | 27% | 0.21% | 0.26 | 0.34 |
| high | 30% | 0.24% | 0.34 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.054% | 6.9% | 2475 |
| NVAX@2004-01-02 | NVAX | -0.046% | -5.9% | 985 |
| NFLX@2004-01-02 | NFLX | 0.045% | 5.7% | 2517 |
| MAXR@2017-10-10 | MAXR | -0.037% | -4.7% | 756 |
| TDOC@2015-07-01 | TDOC | -0.035% | -4.5% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 4.1% | 2331 |
| BWS@2004-01-02 | CAL | 0.030% | 3.9% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.030% | 3.8% | 2245 |
| TNDM@2013-11-14 | TNDM | -0.028% | -3.5% | 903 |
| UNT@2004-01-02 | UNT | 0.028% | 3.5% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00158 | 199.7% | -0.3163% | -4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00154 | 168.1% | -0.2585% | -3.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00078 | 295.4% | 0.2317% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1971% | -2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1511% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00055 | 230.9% | -0.1271% | -1.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00139 | 87.3% | -0.1217% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00127 | 95.2% | -0.1210% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00083 | 145.0% | -0.1197% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00084 | 140.1% | 0.1183% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.67% against 0.63%).
- Against the market: long side 0.19% a year (Sharpe 0.21), short side 0.48% (Sharpe 0.45; positive = its names lagged the market); long share 29%. Raw: long 8.02%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.22% | 0.27 | 0.34 |
| mid | 39% | 0.24% | 0.30 | 0.34 |
| high | 27% | 0.17% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.051% | 8.2% | 2475 |
| NVAX@2004-01-02 | NVAX | -0.048% | -7.6% | 985 |
| NFLX@2004-01-02 | NFLX | 0.040% | 6.4% | 2517 |
| TDOC@2015-07-01 | TDOC | -0.035% | -5.5% | 1342 |
| SCSS@2004-01-02 | SNBR | 0.032% | 5.2% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.030% | -4.8% | 525 |
| TROX@2012-06-18 | TROX | 0.029% | 4.6% | 1658 |
| TNDM@2013-11-14 | TNDM | -0.028% | -4.5% | 903 |
| MAXR@2017-10-10 | MAXR | -0.028% | -4.5% | 756 |
| KMRT@2004-01-02 | SHLD | 0.027% | 4.3% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00145 | 199.7% | -0.2890% | -4.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00139 | 168.1% | -0.2339% | -3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1932% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00133 | 130.0% | -0.1731% | -2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00100 | 145.0% | -0.1455% | -2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00134 | 95.2% | -0.1277% | -2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00109 | 114.4% | -0.1252% | -2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00103 | 121.7% | -0.1247% | -2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1176% | 1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00080 | 146.0% | -0.1168% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.03 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **11,790**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
