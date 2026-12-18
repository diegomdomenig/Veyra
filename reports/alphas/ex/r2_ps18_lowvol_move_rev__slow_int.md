# r2_ps18_lowvol_move_rev__slow_int

Interaction alone (+ sum clip(av, -1, 1) z / sqrt 3), slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -1.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / -1.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / -1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 111% / 15% / -1% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.95 |
| IC t-stat (Newey-West, 10 lags) | -3.04 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -3.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -4.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -2.07 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.39 | -1.21 |
| residual Sharpe after momentum and reversal | 0.06 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.02 |
| rank IC x 100 | -0.11 | -0.12 |
| IC t-stat | -3.04 | -2.74 |
| P&L t-stat, gross, unsmoothed | -4.25 | -3.67 |
| Sharpe, gross, best-net half-life | 0.06 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 | -0.93 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **0.06** | 0.11 | -0.06 | 0.25 |
| unsmoothed (h0) | -1.39 | -1.17 | 0.00 | -0.14 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.19 | 0.12 | -0.01 | 0.06 | -0.14 | 0.40 | 0.14 | 0.13 | 0.15 | -0.22 | -0.23 | -0.17 | -0.19 | 0.12 | 0.26 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.43 | -1.39 | -11.26% | 9.35% | 74.2% |
| 2 | -6.04 | -1.26 | -7.39% | 5.60% | 44.4% |
| 5 | -4.38 | -1.04 | -5.36% | 3.84% | 30.4% |
| 10 | -3.29 | -0.77 | -3.92% | 2.76% | 21.9% |
| 20 | -2.32 | -0.44 | -2.68% | 1.93% | 15.3% |
| 40 | -1.52 | -0.11 | -1.73% | 1.35% | 10.7% |
| 60 | -1.13 | 0.06 | -1.29% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | -0.05 | -0.05 | -0.03 | -0.07 | -0.00 | -0.02 | -0.02 | -0.00 | -0.05 | -0.04 | -0.07 | -0.06 | -0.04 | -0.03 | 0.04 | -0.02 | -0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.22 | -1.54 | -1.42 | -11.79 | -0.22 | -1.54 |
| 2013 | -0.08 | 0.57 | -0.94 | -0.88 | -11.73 | 0.57 | -0.94 |
| 2014 | -0.27 | 1.49 | 0.08 | -1.96 | -12.98 | 1.49 | 0.08 |
| 2015 | -0.13 | 0.99 | -0.21 | -0.99 | -11.45 | 0.99 | -0.21 |
| 2016 | -0.02 | 0.76 | -0.63 | 0.03 | -8.30 | 0.76 | -0.63 |
| 2017 | -0.08 | 0.79 | -0.74 | -2.39 | -14.32 | 0.79 | -0.74 |
| 2018 | -0.22 | 1.24 | -0.09 | -2.33 | -12.36 | 1.24 | -0.09 |
| 2019 | -0.27 | -2.29 | -3.62 | -3.26 | -13.33 | -2.29 | -3.62 |
| 2020 | 0.02 | -1.13 | -1.84 | -1.54 | -5.53 | -1.13 | -1.84 |
| 2021 | 0.05 | -0.19 | -1.51 | -0.86 | -9.67 | -0.19 | -1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: 111% of the gross P&L (15% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.08% against 0.07%).
- Against the market: long side 0.28% a year (Sharpe 0.11), short side -0.20% (Sharpe -0.08; positive = its names lagged the market); long share 360%. Raw: long 8.14%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 617% | 0.42% | 0.50 | 0.40 |
| mid | -126% | -0.09% | -0.14 | 0.29 |
| high | -391% | -0.27% | -0.38 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NDSN@2004-01-02 | NDSN | -0.047% | -69.2% | 2517 |
| WAL@2005-06-30 | WAL | 0.046% | 67.4% | 2517 |
| DSGX@2004-01-02 | DSGX | 0.044% | 64.9% | 442 |
| ODFL@2004-01-02 | ODFL | -0.043% | -63.9% | 2517 |
| ANSS@2004-01-02 | ANSS | -0.040% | -58.2% | 2517 |
| FRX@2004-01-02 |  | 0.039% | 57.4% | 649 |
| TTEC@2004-01-02 | TTEC | -0.038% | -56.1% | 2517 |
| MSFT@2004-01-02 | MSFT | 0.037% | 55.1% | 2517 |
| ABCB@2004-01-02 | ABCB | 0.036% | 53.5% | 1467 |
| CMCO@2004-01-02 | CMCO | -0.035% | -52.1% | 1299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | CMCO@2004-01-02 | CMCO | -0.01239 | 17.0% | -0.2109% | -31.1% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00228 | 65.4% | -0.1489% | -21.9% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | -0.00280 | 47.9% | -0.1344% | -19.8% |  |
| 2018-12-24 | DVMT@2016-09-07 | DVMT | 0.00609 | -21.6% | -0.1318% | -19.4% |  |
| 2014-01-13 | FO@2004-01-02 | BEAM | 0.00520 | 24.6% | 0.1278% | 18.8% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.00261 | 45.4% | -0.1186% | -17.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00255 | -44.4% | 0.1131% | 16.7% |  |
| 2020-03-09 | OKE@2004-01-02 | OKE | -0.00298 | -37.8% | 0.1127% | 16.6% |  |
| 2020-04-06 | CSWI@2015-10-01 | CSWI | -0.01434 | 7.6% | -0.1097% | -16.1% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | 0.00221 | -48.9% | -0.1080% | -15.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.39

- Top 1% of name-days: 46% of the gross P&L (10% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe -1.41 (return a year -1.68% against -1.66%).
- Against the market: long side -0.60% a year (Sharpe -0.18), short side -1.07% (Sharpe -0.36; positive = its names lagged the market); long share 36%. Raw: long 7.29%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -0.83% | -1.01 | 0.42 |
| mid | 34% | -0.56% | -0.78 | 0.28 |
| high | 16% | -0.27% | -0.40 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAYN@2007-03-20 | HAYN | 0.044% | -2.7% | 989 |
| TCB@2004-01-02 |  | -0.044% | 2.6% | 1521 |
| CINF@2004-01-02 | CINF | -0.037% | 2.3% | 2398 |
| SEIC@2004-01-02 | SEIC | -0.036% | 2.2% | 2383 |
| COLM@2004-01-02 | COLM | -0.034% | 2.1% | 1811 |
| AIMC@2006-12-15 | AIMC | -0.034% | 2.1% | 1102 |
| GEF@2004-01-02 | GEF | -0.034% | 2.0% | 1570 |
| CMCO@2004-01-02 | CMCO | -0.034% | 2.0% | 669 |
| BAC@2004-01-02 | BAC | 0.033% | -2.0% | 1530 |
| UPS@2004-01-02 | UPS | 0.033% | -2.0% | 2435 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00305 | 92.6% | -0.2826% | 1.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00298 | 62.9% | 0.1877% | -1.1% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.00330 | 47.2% | 0.1557% | -0.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00197 | 71.5% | 0.1407% | -0.9% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | 0.00316 | 41.4% | 0.1308% | -0.8% |  |
| 2019-11-08 | UBNT@2011-10-14 | UI | -0.00346 | 36.0% | -0.1243% | 0.8% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00188 | 65.8% | 0.1239% | -0.7% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00156 | 69.6% | 0.1088% | -0.7% |  |
| 2016-10-04 | ENH@2004-01-02 | ENH | -0.00296 | 35.3% | -0.1043% | 0.6% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.00261 | -38.6% | -0.1010% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.16 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **20,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
