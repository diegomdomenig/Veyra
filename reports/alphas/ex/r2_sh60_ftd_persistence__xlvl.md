# r2_sh60_ftd_persistence__xlvl

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; raw = -(the catalogue's score residual, cross-sectional OLS among members, inputs winsorised, on ln(fm_42 + 0.001%)): the day count net of the fails level.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.05 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -151% / 14% / -143% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.15 |
| residual Sharpe after momentum and reversal | 0.05 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.16 |
| rank IC x 100 | 0.05 | -0.10 |
| IC t-stat | 0.74 | -1.01 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.47 |
| Sharpe, gross, best-net half-life | 0.20 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **0.05** | 0.10 | 0.03 | 0.07 |
| unsmoothed (h0) | 0.12 | -0.01 | 0.08 | 0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | 0.02 | 0.11 | 0.17 | -0.14 | 0.28 | 0.20 | -0.05 | 0.22 | 0.01 | -0.25 | -0.21 | -0.21 | -0.16 | 0.30 | 0.26 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.12 | -0.95% | 0.87% | 6.9% |
| 2 | -0.58 | 0.12 | -0.84% | 0.76% | 6.1% |
| 5 | -0.52 | 0.09 | -0.76% | 0.65% | 5.2% |
| 10 | -0.46 | 0.07 | -0.70% | 0.55% | 4.4% |
| 20 | -0.33 | 0.11 | -0.53% | 0.46% | 3.6% |
| 40 | -0.21 | 0.16 | -0.36% | 0.38% | 3.0% |
| 60 | -0.14 | 0.20 | -0.24% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.04 | 0.05 | 0.07 | 0.04 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.03 | 0.02 | 0.02 | 0.01 | 0.02 | 0.02 | 0.01 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.14 | -0.56 | 0.36 | -0.58 | -0.14 | -0.56 |
| 2013 | 0.05 | 1.09 | 0.59 | 2.06 | 1.05 | 1.09 | 0.59 |
| 2014 | 0.34 | 1.46 | 1.05 | 1.41 | 0.55 | 1.46 | 1.05 |
| 2015 | -0.01 | 0.12 | -0.28 | 0.44 | -0.40 | 0.12 | -0.28 |
| 2016 | -0.51 | -2.70 | -3.07 | -3.41 | -4.21 | -2.70 | -3.07 |
| 2017 | -0.13 | -1.08 | -1.48 | -2.28 | -3.14 | -1.08 | -1.48 |
| 2018 | 0.26 | 1.24 | 0.83 | 0.24 | -0.75 | 1.24 | 0.83 |
| 2019 | 0.06 | -0.03 | -0.45 | 0.26 | -0.64 | -0.03 | -0.45 |
| 2020 | 0.66 | 2.07 | 1.82 | 1.81 | 1.24 | 2.07 | 1.82 |
| 2021 | -0.09 | -0.59 | -0.83 | -0.28 | -0.94 | -0.59 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: -151% of the gross P&L (14% of the absolute contributions); top 10 names: -143%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.53% against 0.36%).
- Against the market: long side 0.31% a year (Sharpe 0.27), short side 0.08% (Sharpe 0.06; positive = its names lagged the market); long share 80%. Raw: long 8.16%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -402% | -1.43% | -0.71 | 0.36 |
| mid | 396% | 1.41% | 1.10 | 0.33 |
| high | 106% | 0.37% | 0.31 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.117% | -32.9% | 2285 |
| STRP@2013-08-01 |  | -0.077% | -21.8% | 565 |
| AVII@2004-01-02 | SRPT | -0.063% | -17.7% | 2328 |
| NVAX@2004-01-02 | NVAX | -0.062% | -17.3% | 985 |
| BLNK@2018-02-14 | BLNK | -0.056% | -15.8% | 336 |
| FOSL@2004-01-02 | FOSL | -0.052% | -14.6% | 2053 |
| RH@2012-11-02 | RH | -0.042% | -11.9% | 2055 |
| CWEI@2004-01-02 |  | -0.039% | -11.0% | 1340 |
| X@2004-01-02 | X | -0.038% | -10.8% | 2517 |
| BVSN@2004-01-02 | BVSN | 0.038% | 10.7% | 231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00299 | 199.7% | -0.5981% | -16.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00234 | 134.8% | -0.3148% | -8.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00175 | 168.1% | -0.2949% | -8.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00269 | 95.2% | -0.2565% | -7.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00238 | 103.9% | -0.2470% | -7.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00159 | 151.2% | -0.2399% | -6.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00233 | 92.7% | -0.2156% | -6.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00262 | 76.3% | -0.2000% | -5.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00115 | 171.6% | 0.1979% | 5.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00224 | 86.9% | -0.1948% | -5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -362% of the gross P&L (13% of the absolute contributions); top 10 names: -177%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.26% against 0.17%).
- Against the market: long side 0.31% a year (Sharpe 0.34), short side -0.11% (Sharpe -0.12; positive = its names lagged the market); long share 157%. Raw: long 8.16%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -670% | -1.13% | -0.73 | 0.33 |
| mid | 520% | 0.87% | 0.87 | 0.34 |
| high | 251% | 0.42% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -48.6% | 2252 |
| STRP@2013-08-01 |  | -0.053% | -31.3% | 565 |
| FOSL@2004-01-02 | FOSL | -0.046% | -27.5% | 2053 |
| NVAX@2004-01-02 | NVAX | -0.045% | -26.8% | 985 |
| CWEI@2004-01-02 |  | -0.041% | -24.1% | 1340 |
| SOLR@2008-07-24 |  | 0.040% | 23.9% | 506 |
| RAD@2004-01-02 | RAD | -0.038% | -22.8% | 1488 |
| AVII@2004-01-02 | SRPT | -0.035% | -21.1% | 2328 |
| KERX@2004-01-02 | KERX | 0.034% | 20.5% | 991 |
| BLNK@2018-02-14 | BLNK | -0.033% | -19.4% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00206 | 199.7% | -0.4107% | -24.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00161 | 172.2% | -0.2769% | -16.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00133 | 193.5% | -0.2581% | -15.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00161 | 151.2% | -0.2438% | -14.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00141 | 168.1% | -0.2372% | -14.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00156 | 134.8% | -0.2110% | -12.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1807% | 10.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00173 | 95.2% | -0.1648% | -9.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00106 | 146.0% | -0.1554% | -9.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00167 | -92.8% | 0.1554% | 9.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.05 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **71,885**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
