# r2_ma16_foreign_overnight_gap__asia

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: the EWJ and FXI terms only (their home sessions are over before the US open), six-country joint exposures, orthogonal to e_on.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.37 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.22 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 173% / 12% / 112% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.59 |
| Sharpe, net, traded one session later | -1.49 |
| Sharpe, net of the cost model ($100M) | -3.32 |
| annual return, net of 5 bps | -1.82% |
| daily turnover | 14.8% |
| cost-model cost a year | 4.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.31 |
| best-gross half-life | 40 | 2 |
| Sharpe, gross, unsmoothed | 0.08 | 0.18 |
| residual Sharpe after momentum and reversal | 0.37 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.33 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.37 | 0.52 |
| P&L t-stat, gross, unsmoothed | 0.26 | 0.55 |
| Sharpe, gross, best-net half-life | 0.20 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.26 | -1.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.24 | **0.37** | -0.02 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.08 | 0.05 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | -0.02 | 0.07 | -0.07 | -0.03 | -0.06 | 0.12 | -0.01 | 0.04 | -0.00 | -0.02 | -0.09 | 0.02 | -0.04 | 0.04 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.45 | 0.08 | -15.23% | 15.08% | 119.7% |
| 2 | -7.49 | 0.17 | -9.96% | 9.93% | 78.8% |
| 5 | -4.78 | 0.19 | -6.41% | 6.41% | 50.9% |
| 10 | -3.33 | 0.15 | -4.54% | 4.48% | 35.6% |
| 20 | -2.32 | 0.24 | -3.19% | 3.26% | 25.9% |
| 40 | -1.59 | 0.24 | -2.27% | 2.36% | 18.8% |
| 60 | -1.26 | 0.20 | -1.82% | 1.87% | 14.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.05 | -0.06 | -0.01 | -0.02 | 0.01 | -0.02 | 0.01 | -0.02 | 0.05 | 0.06 | 0.11 | -0.03 | 0.03 | -0.01 | 0.08 | 0.10 | -0.07 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.84 | -2.44 | 0.48 | -15.48 | 0.53 | -1.94 |
| 2013 | -0.14 | 0.42 | -2.12 | -0.12 | -16.62 | 0.26 | -1.78 |
| 2014 | 0.01 | 0.75 | -1.73 | 0.50 | -15.00 | 0.58 | -1.33 |
| 2015 | 0.01 | -1.59 | -3.20 | 0.63 | -10.35 | -1.30 | -2.64 |
| 2016 | -0.19 | 0.21 | -1.46 | -1.13 | -11.18 | 0.39 | -1.06 |
| 2017 | -0.01 | -1.50 | -4.44 | 0.07 | -13.93 | -1.48 | -3.70 |
| 2018 | 0.17 | 0.56 | -1.45 | 0.82 | -13.65 | 0.38 | -1.29 |
| 2019 | 0.24 | 0.51 | -1.84 | 0.97 | -10.08 | 0.28 | -1.56 |
| 2020 | 0.08 | 0.55 | -0.48 | -0.47 | -7.41 | 0.59 | -0.26 |
| 2021 | 0.05 | 1.82 | 0.58 | 0.01 | -11.75 | 1.57 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.24

- Top 1% of name-days: 173% of the gross P&L (12% of the absolute contributions); top 10 names: 112%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.30% against 0.35%).
- Against the market: long side 0.82% a year (Sharpe 0.68), short side -0.50% (Sharpe -0.43; positive = its names lagged the market); long share 252%. Raw: long 8.69%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -49% | -0.17% | -0.20 | 0.31 |
| mid | 33% | 0.11% | 0.14 | 0.32 |
| high | 117% | 0.40% | 0.58 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.049% | 14.2% | 1173 |
| IPOA@2017-09-29 | SPCE | 0.047% | 13.6% | 228 |
| DYAX@2004-01-02 |  | 0.043% | 12.5% | 228 |
| CLNE@2007-05-25 | CLNE | 0.042% | 12.2% | 1136 |
| NVAX@2004-01-02 | NVAX | 0.041% | 11.8% | 985 |
| FOE@2004-01-02 | FOE | 0.039% | 11.4% | 2311 |
| TLRY@2018-07-19 | TLRY | 0.035% | 10.1% | 291 |
| CRC@2014-12-01 | CRC | 0.031% | 9.0% | 626 |
| APPY@2007-08-28 | RIOT | 0.030% | 8.8% | 251 |
| AMD@2004-01-02 | AMD | 0.027% | 7.9% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-04 | FOE@2004-01-02 | FOE | 0.01681 | 30.8% | 0.5171% | 15.0% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01058 | -41.2% | 0.4361% | 12.7% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.01498 | 27.4% | 0.4104% | 11.9% |  |
| 2019-08-07 | LC@2014-12-11 | LC | -0.02392 | 14.0% | -0.3348% | -9.7% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | 0.00515 | 53.7% | 0.2765% | 8.0% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.01074 | 22.5% | 0.2421% | 7.0% |  |
| 2021-03-03 | AMRS@2010-09-28 | AMRS | 0.01737 | -12.6% | -0.2194% | -6.4% |  |
| 2013-02-12 | LVLT@2004-01-02 | LVLT | 0.01512 | -13.6% | -0.2054% | -6.0% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | -0.00729 | 27.5% | -0.2005% | -5.8% |  |
| 2019-06-04 | RAD@2004-01-02 | RAD | 0.02078 | 9.3% | 0.1924% | 5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -82% of the gross P&L (10% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.14% against 0.10%).
- Against the market: long side 0.60% a year (Sharpe 0.51), short side -0.49% (Sharpe -0.43; positive = its names lagged the market); long share 585%. Raw: long 8.48%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -204% | -0.21% | -0.30 | 0.30 |
| mid | 260% | 0.27% | 0.35 | 0.32 |
| high | 43% | 0.04% | 0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MODI@2004-01-02 | MOD | 0.032% | 31.2% | 2075 |
| PETD@2004-01-02 | PDCE | -0.029% | -27.9% | 2517 |
| EOG@2004-01-02 | EOG | 0.026% | 24.8% | 2517 |
| BYD@2004-01-02 | BYD | 0.024% | 23.7% | 2517 |
| SKYW@2004-01-02 | SKYW | 0.024% | 23.2% | 2517 |
| BKE@2004-01-02 | BKE | 0.024% | 23.1% | 2517 |
| ALK@2004-01-02 | ALK | -0.023% | -22.7% | 2517 |
| ITRI@2004-01-02 | ITRI | -0.023% | -22.4% | 2517 |
| AL@2011-04-19 | AL | 0.023% | 22.2% | 2139 |
| TOL@2004-01-02 | TOL | -0.023% | -22.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1459% | -14.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00080 | 172.2% | -0.1371% | -13.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00091 | 134.8% | 0.1227% | 11.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00118 | 95.2% | -0.1123% | -10.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00113 | 92.6% | 0.1049% | 10.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00085 | 120.1% | -0.1018% | -9.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00082 | 121.7% | 0.0995% | 9.7% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00147 | 65.0% | -0.0954% | -9.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00071 | 130.0% | -0.0929% | -9.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00077 | 119.6% | 0.0921% | 8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.11 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **33,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
