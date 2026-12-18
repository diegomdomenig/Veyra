# r2_ow67_13d_first_fast__quiet

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; events with |day-K reaction to 15:30| < 1%.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.36** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.32 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.37 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 52% / 10% |
| rank IC (1 session ahead), mean | 0.0086 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.15 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | -3.97% |
| daily turnover | 8.1% |
| cost-model cost a year | 7.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.46% / -0.30% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.36 | -0.31 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.37 | -0.39 |
| residual Sharpe after momentum and reversal | -0.32 | -0.29 |
| Sharpe, gross, returns clipped at ±30% | -0.37 | -0.32 |
| rank IC x 100 | 0.86 | -0.29 |
| IC t-stat | 2.37 | -1.28 |
| P&L t-stat, gross, unsmoothed | -1.15 | -1.17 |
| Sharpe, gross, best-net half-life | -0.36 | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.42 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.36 | **-0.32** | -0.11 | -0.04 | 0.00 |
| unsmoothed (h0) | -0.37 | -0.38 | 0.05 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | -0.04 | 0.02 | 0.04 | 0.02 | -0.07 | -0.00 | 0.00 | 0.03 | 0.02 | 0.02 | 0.02 | 0.03 | -0.05 | 0.02 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.37 | -4.82% | 2.23% | 17.7% |
| 2 | -0.75 | -0.46 | -5.25% | 1.88% | 14.9% |
| 5 | -0.73 | -0.50 | -5.44% | 1.55% | 12.3% |
| 10 | -0.53 | -0.36 | -3.97% | 1.03% | 8.1% |
| 20 | -0.72 | -0.56 | -4.24% | 0.68% | 5.4% |
| 40 | -0.65 | -0.48 | -2.92% | 0.51% | 4.1% |
| 60 | -0.56 | -0.39 | -2.41% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.86 | 0.67 | 0.94 | 0.54 | 0.25 | 0.53 | 0.02 | -0.25 | -0.15 | 0.21 | 0.01 | -0.05 | 0.35 | 0.67 | 0.02 | 0.06 | 0.40 | 0.22 | 0.33 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | -0.34 | -0.64 | -2.46 | -2.82 | -0.34 | -0.64 |
| 2013 | 0.77 | -0.58 | -0.77 | 0.48 | 0.07 | -0.58 | -0.77 |
| 2014 | 0.32 | -0.15 | -0.31 | -1.16 | -1.59 | -0.15 | -0.31 |
| 2015 | 1.56 | 1.27 | 0.99 | 1.15 | 0.50 | 1.27 | 0.99 |
| 2016 | 1.65 | -0.28 | -0.44 | -2.41 | -2.81 | -0.28 | -0.44 |
| 2017 | -0.13 | -0.15 | -0.34 | 0.40 | -0.16 | -0.15 | -0.34 |
| 2018 | -0.06 | 0.65 | 0.50 | 0.89 | 0.61 | 0.65 | 0.50 |
| 2019 | 1.99 | -1.19 | -1.39 | -0.24 | -0.64 | -1.19 | -1.39 |
| 2020 | -0.98 | -1.48 | -1.59 | -0.77 | -0.95 | -1.48 | -1.59 |
| 2021 | 4.17 | -0.42 | -0.59 | 0.17 | -0.11 | -0.42 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.36

- Top 1% of name-days: -17% of the gross P&L (52% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -2.72% against -2.71%).
- Against the market: long side -2.46% a year (Sharpe -0.32), short side -0.30% (Sharpe -0.10; positive = its names lagged the market); long share 89%. Raw: long 3.95%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | -1.83% | -0.32 | 0.33 |
| mid | 59% | -1.59% | -0.32 | 0.30 |
| high | -26% | 0.72% | 0.22 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -0.939% | 34.7% | 2334 |
| HAWK@2013-04-19 |  | 0.678% | -25.0% | 971 |
| SIEN@2014-10-29 | SIEN | -0.661% | 24.4% | 280 |
| PGNY@2019-10-25 | PGNY | 0.643% | -23.7% | 227 |
| CUTR@2004-03-31 | CUTR | 0.622% | -23.0% | 906 |
| GORO@2010-08-30 | GORO | -0.588% | 21.7% | 510 |
| SCH@2004-01-02 | SCHW | 0.563% | -20.8% | 2334 |
| GTT@2013-06-17 | GTT | -0.558% | 20.6% | 784 |
| EOLS@2018-02-08 | EOLS | -0.476% | 17.6% | 237 |
| BHE@2004-01-02 | BHE | 0.441% | -16.3% | 2334 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.19566 | 35.5% | 6.9541% | -25.7% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | -16.2% |  |
| 2020-05-08 | GTT@2013-06-17 | GTT | 0.28346 | -13.1% | -3.6996% | 13.7% |  |
| 2014-11-07 | MDRX@2004-01-02 | MDRX | 0.24627 | -14.8% | -3.6531% | 13.5% |  |
| 2014-10-08 | HAWK@2013-04-19 | HAWK | 0.27626 | 12.0% | 3.3067% | -12.2% |  |
| 2013-04-17 | GORO@2010-08-30 | GORO | 0.28103 | -11.1% | -3.1161% | 11.5% |  |
| 2016-02-17 | ATRO@2004-01-02 | ATRO | 0.18506 | -16.6% | -3.0772% | 11.4% |  |
| 2021-03-05 | PGNY@2019-10-25 | PGNY | 0.42347 | 7.1% | 2.9891% | -11.0% |  |
| 2020-06-08 | NCLH@2013-01-18 | NCLH | 0.15116 | 19.8% | 2.9855% | -11.0% |  |
| 2017-10-06 | OME@2004-01-02 | OME | 0.08687 | 32.8% | 2.8521% | -10.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 69% of the gross P&L (55% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -2.62% against -2.49%).
- Against the market: long side -2.78% a year (Sharpe -0.38), short side 0.35% (Sharpe 0.14; positive = its names lagged the market); long share 115%. Raw: long 0.50%, short -2.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | -2.19% | -0.48 | 0.13 |
| mid | 15% | -0.36% | -0.07 | 0.12 |
| high | -3% | 0.06% | 0.02 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.143% | 45.9% | 952 |
| NCLH@2013-01-18 | NCLH | 0.924% | -37.1% | 750 |
| SEND@2017-11-15 |  | 0.717% | -28.8% | 37 |
| DRIV@2004-01-02 |  | -0.618% | 24.8% | 299 |
| CUTR@2004-03-31 | CUTR | 0.595% | -23.9% | 358 |
| KNL@2004-12-14 | KNL | 0.507% | -20.4% | 910 |
| ELY@2004-01-02 | ELY | -0.472% | 19.0% | 952 |
| GORO@2010-08-30 | GORO | -0.435% | 17.5% | 210 |
| LPSN@2004-01-02 | LPSN | -0.355% | 14.2% | 952 |
| VRNT@2004-01-02 | VRNT | 0.351% | -14.1% | 952 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.27722 | 35.5% | 9.8527% | -39.6% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 30.0% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.34505 | -20.1% | -6.9243% | 27.8% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | -17.6% |  |
| 2020-06-05 | NCLH@2013-01-18 | NCLH | 0.24567 | 14.5% | 3.5615% | -14.3% |  |
| 2013-04-17 | GORO@2010-08-30 | GORO | 0.28143 | -11.1% | -3.1205% | 12.5% |  |
| 2021-03-05 | PGNY@2019-10-25 | PGNY | 0.42337 | 7.1% | 2.9883% | -12.0% |  |
| 2020-01-22 | EOLS@2018-02-08 | EOLS | 0.30648 | -9.5% | -2.9110% | 11.7% |  |
| 2013-04-15 | GORO@2010-08-30 | GORO | 0.28046 | -9.9% | -2.7889% | 11.2% |  |
| 2014-04-03 | HZNP@2011-07-28 | HZNP | 0.31186 | -8.4% | -2.6165% | 10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.39 | 0.74 |

## Trials

Trials in this window, every evaluation counted: **53,902**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
