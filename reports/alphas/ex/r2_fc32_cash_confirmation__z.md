# r2_fc32_cash_confirmation__z

The main, winsorised z-score instead of rank.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.13 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -418% / 15% / -45% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.81 |
| IC t-stat (Newey-West, 10 lags) | 5.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0055 / 5.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.04 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.10 | 0.03 |
| residual Sharpe after momentum and reversal | -0.13 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.10 |
| rank IC x 100 | 0.38 | 0.50 |
| IC t-stat | 5.42 | 5.81 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.08 |
| Sharpe, gross, best-net half-life | 0.14 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.19 |
| best-net half-life | 60 | 20 |
| style R² | 0.50 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.14 | **-0.13** | 0.31 | -0.01 | 0.46 |
| unsmoothed (h0) | 0.10 | -0.19 | 0.32 | -0.01 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.19 | -0.04 | 0.03 | -0.02 | -0.08 | 0.61 | -0.00 | 0.20 | 0.18 | -0.21 | -0.25 | 0.03 | -0.13 | 0.30 | 0.50 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.10 | -1.13% | 1.09% | 8.6% |
| 2 | -0.43 | 0.03 | -0.91% | 0.73% | 5.8% |
| 5 | -0.35 | 0.03 | -0.74% | 0.57% | 4.5% |
| 10 | -0.28 | 0.06 | -0.59% | 0.47% | 3.7% |
| 20 | -0.19 | 0.12 | -0.40% | 0.40% | 3.2% |
| 40 | -0.15 | 0.14 | -0.31% | 0.35% | 2.8% |
| 60 | -0.13 | 0.14 | -0.27% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.34 | 0.31 | 0.32 | 0.30 | 0.28 | 0.28 | 0.28 | 0.27 | 0.26 | 0.28 | 0.28 | 0.26 | 0.25 | 0.24 | 0.25 | 0.25 | 0.25 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 1.64 | 1.33 | 1.24 | 0.55 | 1.64 | 1.33 |
| 2013 | 0.12 | -0.99 | -1.39 | -2.13 | -3.19 | -0.99 | -1.39 |
| 2014 | 0.46 | 0.69 | 0.18 | 0.41 | -0.68 | 0.69 | 0.18 |
| 2015 | 0.94 | 1.26 | 0.99 | 1.57 | 0.92 | 1.26 | 0.99 |
| 2016 | 0.48 | -0.91 | -1.19 | -0.49 | -1.21 | -0.91 | -1.19 |
| 2017 | 0.76 | 0.26 | -0.04 | 1.23 | 0.47 | 0.26 | -0.04 |
| 2018 | 0.15 | 0.16 | -0.18 | -0.15 | -0.98 | 0.16 | -0.18 |
| 2019 | -0.40 | -2.46 | -2.82 | -2.03 | -2.83 | -2.46 | -2.82 |
| 2020 | -0.01 | -0.52 | -0.71 | -1.01 | -1.34 | -0.52 | -0.71 |
| 2021 | 0.87 | 2.11 | 1.86 | 2.49 | 1.86 | 2.11 | 1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.14

- Top 1% of name-days: -418% of the gross P&L (15% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.38% against 0.30%).
- Against the market: long side 0.47% a year (Sharpe 0.34), short side -0.17% (Sharpe -0.12; positive = its names lagged the market); long share 157%. Raw: long 8.34%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.02% | 0.03 | 0.28 |
| mid | 55% | 0.17% | 0.16 | 0.32 |
| high | 37% | 0.11% | 0.08 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | -0.064% | -21.2% | 1294 |
| AMZN@2004-01-02 | AMZN | -0.063% | -20.9% | 2517 |
| CRM@2004-06-23 | CRM | -0.059% | -19.8% | 2517 |
| GPS@2004-01-02 | GPS | -0.057% | -19.0% | 2517 |
| SGY@2004-01-02 | SGY | 0.057% | 19.0% | 625 |
| GME@2004-01-02 | GME | -0.052% | -17.4% | 2285 |
| NIHD@2004-01-02 | NIHD | 0.052% | 17.3% | 420 |
| EDMC@2009-10-02 | EDMC | 0.051% | 16.9% | 109 |
| HD@2004-01-02 | HD | 0.048% | 15.9% | 2517 |
| CENX@2004-01-02 | CENX | -0.047% | -15.5% | 1631 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00246 | 171.6% | -0.4223% | -14.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00279 | -84.5% | 0.2362% | 7.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00174 | 121.7% | -0.2116% | -7.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00164 | 124.5% | 0.2042% | 6.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00181 | 108.0% | -0.1958% | -6.5% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00273 | -69.6% | 0.1900% | 6.3% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | 0.00466 | -39.7% | -0.1847% | -6.2% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.01136 | 15.7% | -0.1789% | -6.0% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | -0.00580 | -29.8% | 0.1728% | 5.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00113 | 151.2% | -0.1704% | -5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -887% of the gross P&L (16% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.28% against 0.21%).
- Against the market: long side 0.52% a year (Sharpe 0.35), short side -0.33% (Sharpe -0.22; positive = its names lagged the market); long share 269%. Raw: long 8.39%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 0.21% | 0.23 | 0.28 |
| mid | -140% | -0.29% | -0.27 | 0.32 |
| high | 139% | 0.29% | 0.22 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.082% | 39.3% | 2270 |
| EDMC@2009-10-02 | EDMC | 0.078% | 37.4% | 106 |
| DDS@2004-01-02 | DDS | 0.070% | 33.8% | 2284 |
| NFLX@2004-01-02 | NFLX | 0.068% | 33.0% | 2321 |
| CSC@2004-01-02 |  | -0.068% | -32.6% | 994 |
| TSRO@2012-06-28 |  | -0.060% | -28.8% | 1026 |
| NVAX@2004-01-02 | NVAX | -0.058% | -28.0% | 878 |
| W@2014-10-02 | W | -0.057% | -27.4% | 1175 |
| GPS@2004-01-02 | GPS | -0.052% | -25.2% | 2332 |
| STRP@2013-08-01 |  | -0.052% | -25.1% | 505 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.02647 | 18.5% | -0.4908% | -23.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00198 | 151.2% | -0.2989% | -14.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00317 | 92.5% | 0.2932% | 14.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00243 | 108.0% | -0.2624% | -12.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00228 | 114.4% | -0.2606% | -12.6% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.01244 | 18.8% | -0.2336% | -11.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00189 | 112.2% | -0.2121% | -10.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00249 | -84.5% | 0.2107% | 10.2% | yes |
| 2013-02-08 | NUAN@2004-01-02 | NUAN | 0.01032 | -18.5% | -0.1912% | -9.2% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00949 | -19.7% | 0.1871% | 9.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.31 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **77,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
