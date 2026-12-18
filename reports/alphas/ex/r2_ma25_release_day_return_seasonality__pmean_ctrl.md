# r2_ma25_release_day_return_seasonality__pmean_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control (persistent alpha): t-statistic of the stock's mean residual e over all of the last 750 sessions through t-1, on the main's eves.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.53** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.36 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.56 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 12% / 24% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.23 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.26 |
| residual Sharpe after momentum and reversal | 0.36 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.28 |
| rank IC x 100 | 0.26 | 0.28 |
| IC t-stat | 0.60 | 0.56 |
| P&L t-stat, gross, unsmoothed | -0.47 | -0.85 |
| Sharpe, gross, best-net half-life | 0.53 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.10 |
| best-net half-life | 20 | 60 |
| style R² | 0.82 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.53 | **0.36** | 0.47 | 0.01 | 0.59 |
| unsmoothed (h0) | -0.15 | -0.24 | 0.06 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.24 | 0.05 | -0.04 | 0.05 | 0.73 | -0.01 | 0.67 | 0.05 | -0.41 | -0.48 | -0.33 | -0.42 | 0.39 | 0.82 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.95 | -0.15 | -3.16% | 2.98% | 23.6% |
| 2 | -0.59 | 0.37 | -1.43% | 2.19% | 17.4% |
| 5 | -0.06 | 0.36 | -0.17% | 1.02% | 8.1% |
| 10 | 0.32 | 0.50 | 0.93% | 0.27% | 2.2% |
| 20 | 0.35 | 0.53 | 0.96% | 0.26% | 2.0% |
| 40 | 0.33 | 0.51 | 0.88% | 0.25% | 2.0% |
| 60 | 0.33 | 0.51 | 0.87% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.38 | 0.74 | 1.41 | 0.99 | 0.44 | 0.33 | 1.15 | 0.28 | 1.49 | 1.31 | 0.85 | 0.66 | 0.40 | 1.64 | 0.30 | 0.47 | -0.08 | 0.53 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.93 | 0.62 | 0.38 | -1.80 | -4.86 | 0.62 | 0.38 |
| 2013 | 0.05 | -0.58 | -0.89 | -0.13 | -4.15 | -0.58 | -0.89 |
| 2014 | -0.06 | 0.18 | -0.15 | -0.20 | -3.96 | 0.18 | -0.15 |
| 2015 | 2.32 | 2.29 | 2.08 | 1.16 | -1.44 | 2.29 | 2.08 |
| 2016 | -0.46 | -1.28 | -1.46 | -0.48 | -2.98 | -1.28 | -1.46 |
| 2017 | 2.40 | 1.61 | 1.38 | 1.70 | -2.75 | 1.61 | 1.38 |
| 2018 | 0.94 | 0.63 | 0.41 | 0.51 | -3.36 | 0.63 | 0.41 |
| 2019 | 0.82 | 0.44 | 0.25 | 0.33 | -3.11 | 0.44 | 0.25 |
| 2020 | 0.61 | 1.34 | 1.21 | 0.18 | -1.60 | 1.34 | 1.21 |
| 2021 | -1.95 | -0.09 | -0.23 | -1.92 | -3.98 | -0.09 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.53

- Top 1% of name-days: -53% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.56% against 1.47%).
- Against the market: long side 1.00% a year (Sharpe 0.76), short side 0.46% (Sharpe 0.27; positive = its names lagged the market); long share 69%. Raw: long 8.88%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.22% | -0.26 | 0.29 |
| mid | 66% | 0.98% | 0.75 | 0.33 |
| high | 48% | 0.71% | 0.44 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.065% | 4.4% | 751 |
| AMD@2004-01-02 | AMD | 0.048% | 3.3% | 1529 |
| MKTX@2004-11-05 | MKTX | 0.047% | 3.2% | 2517 |
| GME@2004-01-02 | GME | -0.043% | -2.9% | 2281 |
| TWP@2004-01-02 | TREX | 0.040% | 2.7% | 2517 |
| IMMU@2004-01-02 |  | 0.039% | 2.6% | 669 |
| POOL@2004-01-02 | POOL | 0.038% | 2.6% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.038% | 2.5% | 2517 |
| AVII@2004-01-02 | SRPT | 0.037% | 2.5% | 2064 |
| ODFL@2004-01-02 | ODFL | 0.036% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1612% | 1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00156 | 98.0% | 0.1525% | 1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00157 | 91.1% | 0.1433% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00138 | 99.8% | 0.1375% | 0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00150 | -84.5% | -0.1270% | -0.9% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00062 | 193.5% | -0.1193% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00102 | 112.4% | -0.1145% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00070 | 151.2% | 0.1065% | 0.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00133 | 76.3% | 0.1019% | 0.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00104 | 96.0% | -0.0999% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 104% of the gross P&L (11% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.14% against -0.15%).
- Against the market: long side -0.08% a year (Sharpe -0.16), short side -0.07% (Sharpe -0.13; positive = its names lagged the market); long share 51%. Raw: long 2.01%, short -2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | -0.17% | -0.51 | 0.04 |
| mid | -72% | 0.11% | 0.23 | 0.04 |
| high | 57% | -0.08% | -0.15 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.025% | -17.1% | 198 |
| PRTA@2012-12-21 | PRTA | 0.019% | -12.8% | 204 |
| RUBI@2014-04-02 | MGNI | 0.016% | -11.1% | 84 |
| CWEI@2004-01-02 | CWEI | 0.015% | -10.2% | 165 |
| MED@2004-01-02 | MED | 0.015% | -10.1% | 310 |
| CLR@2007-05-15 | CLR | 0.014% | -9.7% | 310 |
| HZNP@2011-07-28 | HZNP | 0.013% | -8.8% | 244 |
| PETD@2004-01-02 | PDCE | 0.013% | -8.5% | 310 |
| OXY@2004-01-02 | OXY | -0.012% | 7.9% | 310 |
| AAVL@2014-07-31 | ADVM | -0.011% | 7.6% | 53 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00137 | -84.5% | -0.1156% | 7.8% | yes |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00154 | -61.9% | 0.0954% | -6.5% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00162 | 50.1% | 0.0810% | -5.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00083 | 96.0% | -0.0793% | 5.4% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | 0.00153 | -50.3% | -0.0768% | 5.2% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | -0.00152 | -47.8% | 0.0726% | -4.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00079 | 87.7% | -0.0694% | 4.7% |  |
| 2016-09-21 | NVAX@2004-01-02 | NVAX | 0.00191 | 32.9% | 0.0627% | -4.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00098 | -59.5% | 0.0585% | -4.0% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00088 | -64.9% | 0.0569% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.38 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **52,362**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
