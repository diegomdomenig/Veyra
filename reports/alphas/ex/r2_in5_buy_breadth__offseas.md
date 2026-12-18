# r2_in5_buy_breadth__offseas

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; control for the season: NB minus the mean NB of the windows ending 126, 378 and 630 sessions before (off-season); W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.52 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 17% / -1% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.55 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.53 | 0.53 |
| residual Sharpe after momentum and reversal | 0.52 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.61 |
| rank IC x 100 | -0.01 | 0.06 |
| IC t-stat | -0.10 | 0.82 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.84 |
| Sharpe, gross, best-net half-life | 0.43 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.54 | **0.52** | -0.03 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.53 | 0.51 | -0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.11 | -0.02 | 0.07 | -0.04 | -0.02 | -0.23 | -0.11 | 0.07 | -0.10 | 0.10 | 0.02 | 0.05 | -0.06 | -0.00 | 0.13 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.53 | -1.05% | 1.50% | 11.9% |
| 2 | -0.45 | 0.54 | -0.61% | 1.09% | 8.6% |
| 5 | -0.31 | 0.53 | -0.42% | 0.88% | 7.0% |
| 10 | -0.23 | 0.49 | -0.30% | 0.71% | 5.6% |
| 20 | -0.19 | 0.42 | -0.26% | 0.56% | 4.5% |
| 40 | -0.14 | 0.38 | -0.19% | 0.46% | 3.6% |
| 60 | -0.05 | 0.43 | -0.07% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.03 | -0.07 | -0.04 | -0.05 | -0.03 | 0.01 | 0.00 | 0.01 | -0.03 | 0.00 | -0.05 | -0.08 | -0.09 | -0.06 | -0.06 | -0.06 | -0.08 | -0.11 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.75 | -0.37 | 0.88 | -0.58 | 0.46 | -0.04 |
| 2013 | 0.18 | -0.06 | -1.30 | 0.56 | -0.98 | -0.81 | -1.43 |
| 2014 | 0.34 | -0.09 | -1.39 | 0.16 | -1.55 | 0.25 | -0.39 |
| 2015 | -0.27 | -0.24 | -1.16 | -0.43 | -1.71 | -0.45 | -0.91 |
| 2016 | 0.19 | 1.08 | 0.04 | 0.86 | -0.43 | 1.27 | 0.77 |
| 2017 | -0.68 | 0.87 | -0.20 | 0.73 | -0.64 | 0.57 | -0.00 |
| 2018 | 0.34 | 2.26 | 0.98 | 1.69 | -0.02 | 1.55 | 0.99 |
| 2019 | 0.24 | 1.84 | 0.89 | 1.73 | 0.42 | 2.28 | 1.79 |
| 2020 | -0.44 | 0.02 | -0.70 | 0.00 | -0.95 | 0.69 | 0.30 |
| 2021 | -0.06 | -0.43 | -1.32 | -0.25 | -1.43 | -1.29 | -1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.54

- Top 1% of name-days: 51% of the gross P&L (17% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.80% against 0.72%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side 0.68% (Sharpe 0.45; positive = its names lagged the market); long share 6%. Raw: long 7.92%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.28% | 0.31 | 0.35 |
| mid | 34% | 0.24% | 0.25 | 0.33 |
| high | 28% | 0.21% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.058% | -8.1% | 2517 |
| UNT@2004-01-02 | UNT | -0.056% | -7.7% | 1929 |
| AVII@2004-01-02 | SRPT | 0.052% | 7.2% | 2328 |
| VRX@2004-01-02 | BHC | 0.049% | 6.7% | 2517 |
| TCBI@2004-01-02 | TCBI | 0.046% | 6.4% | 2517 |
| GEVA@2011-11-04 |  | -0.044% | -6.0% | 669 |
| REGI@2012-01-19 | REGI | -0.043% | -5.9% | 2098 |
| ASPS@2009-08-10 | ASPS | 0.042% | 5.9% | 2223 |
| DBD@2004-01-02 | DBD | 0.041% | 5.6% | 1932 |
| ANGI@2011-11-17 | ANGI | -0.040% | -5.5% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00305 | 112.2% | -0.3416% | -4.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00283 | 114.4% | -0.3233% | -4.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00144 | 199.7% | 0.2876% | 4.0% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00365 | -62.3% | -0.2272% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00112 | 171.6% | -0.1918% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1823% | -2.5% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00250 | 72.0% | -0.1799% | -2.5% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00249 | -72.3% | 0.1797% | 2.5% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00292 | 61.5% | -0.1797% | -2.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00228 | 78.6% | -0.1793% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: 18% of the gross P&L (17% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.80% against 0.70%).
- Against the market: long side 0.19% a year (Sharpe 0.13), short side 0.51% (Sharpe 0.33; positive = its names lagged the market); long share 27%. Raw: long 8.06%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.31% | 0.36 | 0.35 |
| mid | 18% | 0.13% | 0.13 | 0.32 |
| high | 37% | 0.26% | 0.36 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.058% | -8.2% | 2517 |
| AVII@2004-01-02 | SRPT | 0.053% | 7.5% | 2328 |
| UNT@2004-01-02 | UNT | -0.049% | -7.0% | 1929 |
| DBD@2004-01-02 | DBD | 0.048% | 6.7% | 1932 |
| RDUS@2014-06-06 | RDUS | 0.045% | 6.3% | 1660 |
| AIMT@2015-08-06 |  | -0.045% | -6.3% | 945 |
| TCBI@2004-01-02 | TCBI | 0.043% | 6.2% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.042% | 6.0% | 2223 |
| AAVL@2014-07-31 | ADVM | -0.042% | -5.9% | 650 |
| GEVA@2011-11-04 |  | -0.040% | -5.7% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00205 | 171.6% | -0.3510% | -5.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00287 | 114.4% | -0.3279% | -4.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00274 | 112.2% | -0.3068% | -4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00146 | 199.7% | 0.2920% | 4.2% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00377 | -62.3% | -0.2349% | -3.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00245 | -81.2% | 0.1992% | 2.8% | yes |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00318 | 61.5% | -0.1952% | -2.8% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00247 | 78.6% | -0.1943% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1859% | -2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00107 | 172.2% | -0.1848% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.03 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **32,664**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
