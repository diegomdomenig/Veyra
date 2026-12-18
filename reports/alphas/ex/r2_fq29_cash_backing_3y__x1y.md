# r2_fq29_cash_backing_3y__x1y

Rank of the main score less its fit on the rank of the one-year score (__ctrl_fcf1y): what three years add to one.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 12% / 2% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.11 |
| residual Sharpe after momentum and reversal | 0.43 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.21 |
| rank IC x 100 | -0.10 | -0.15 |
| IC t-stat | -1.43 | -1.85 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.36 |
| Sharpe, gross, best-net half-life | 0.47 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.43** | 0.09 | -0.03 | 0.09 |
| unsmoothed (h0) | 0.19 | 0.14 | 0.09 | -0.03 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | 0.18 | 0.01 | 0.01 | 0.10 | 0.23 | 0.07 | 0.22 | -0.04 | -0.23 | -0.30 | -0.34 | -0.20 | 0.26 | 0.23 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.19 | -0.37% | 0.40% | 3.1% |
| 2 | -0.14 | 0.25 | -0.21% | 0.33% | 2.6% |
| 5 | -0.09 | 0.30 | -0.13% | 0.31% | 2.5% |
| 10 | -0.04 | 0.33 | -0.07% | 0.30% | 2.4% |
| 20 | 0.01 | 0.37 | 0.01% | 0.28% | 2.3% |
| 40 | 0.07 | 0.43 | 0.11% | 0.27% | 2.2% |
| 60 | 0.12 | 0.47 | 0.18% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.08 | -0.07 | -0.07 | -0.07 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.05 | -0.05 | -0.05 | -0.04 | -0.04 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.29 | -0.19 | 0.37 | -0.23 | 0.29 | -0.19 |
| 2013 | -0.36 | -0.30 | -0.77 | -1.15 | -1.75 | -0.30 | -0.77 |
| 2014 | 0.22 | 1.88 | 1.48 | 1.29 | 0.76 | 1.88 | 1.48 |
| 2015 | 0.15 | 1.48 | 1.13 | 0.80 | 0.37 | 1.48 | 1.13 |
| 2016 | -0.27 | -0.67 | -0.95 | -1.29 | -1.66 | -0.67 | -0.95 |
| 2017 | 0.02 | 0.93 | 0.59 | 0.74 | 0.27 | 0.93 | 0.59 |
| 2018 | -0.28 | 1.11 | 0.73 | 0.36 | -0.13 | 1.11 | 0.73 |
| 2019 | -0.19 | -0.98 | -1.40 | -0.85 | -1.38 | -0.98 | -1.40 |
| 2020 | -0.09 | 0.37 | 0.11 | 0.65 | 0.34 | 0.37 | 0.11 |
| 2021 | -0.21 | 0.87 | 0.50 | 0.80 | 0.33 | 0.87 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.61% against 0.70%).
- Against the market: long side 0.32% a year (Sharpe 0.24), short side 0.38% (Sharpe 0.33; positive = its names lagged the market); long share 46%. Raw: long 8.19%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.04% | -0.04 | 0.33 |
| mid | 42% | 0.29% | 0.34 | 0.33 |
| high | 64% | 0.45% | 0.67 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.067% | 9.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.051% | -7.2% | 2426 |
| WFR@2004-01-02 | SUNE | 0.050% | 7.2% | 671 |
| MRNA@2018-12-07 | MRNA | -0.049% | -7.0% | 525 |
| ZGNX@2010-11-23 | ZGNX | -0.046% | -6.6% | 1574 |
| CCw@2015-06-19 | CC | -0.046% | -6.6% | 1385 |
| ABFS@2004-01-02 | ARCB | 0.046% | 6.5% | 2517 |
| OMI@2004-01-02 | OMI | 0.041% | 5.8% | 2367 |
| MED@2004-01-02 | MED | 0.041% | 5.8% | 2426 |
| TTD@2016-09-21 | TTD | -0.041% | -5.8% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00127 | 295.4% | 0.3738% | 5.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00171 | 172.2% | -0.2950% | -4.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00133 | 170.8% | -0.2272% | -3.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00075 | 281.1% | 0.2101% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00115 | 171.6% | 0.1980% | 2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1928% | -2.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00174 | 108.3% | 0.1886% | 2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00117 | 146.0% | -0.1704% | -2.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00169 | 97.6% | -0.1653% | -2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00080 | 199.7% | -0.1590% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 187% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.19% against 0.28%).
- Against the market: long side 0.13% a year (Sharpe 0.10), short side 0.15% (Sharpe 0.13; positive = its names lagged the market); long share 47%. Raw: long 8.00%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.02% | -0.02 | 0.33 |
| mid | 25% | 0.07% | 0.08 | 0.33 |
| high | 83% | 0.23% | 0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.065% | 23.4% | 2517 |
| WFR@2004-01-02 | SUNE | 0.051% | 18.5% | 671 |
| CWEI@2004-01-02 |  | -0.051% | -18.4% | 1253 |
| ZGNX@2010-11-23 | ZGNX | -0.048% | -17.3% | 1574 |
| SPWRA@2008-09-30 | SPWR | 0.045% | 16.2% | 2331 |
| OMI@2004-01-02 | OMI | 0.044% | 15.7% | 2367 |
| GME@2004-01-02 | GME | 0.043% | 15.4% | 2285 |
| CCw@2015-06-19 | CC | -0.043% | -15.3% | 1385 |
| MGNX@2013-10-10 | MGNX | -0.039% | -14.2% | 1742 |
| TTD@2016-09-21 | TTD | -0.039% | -14.1% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00104 | 295.4% | 0.3058% | 11.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00170 | 172.2% | -0.2927% | -10.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2617% | -9.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00140 | 170.8% | -0.2398% | -8.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00071 | 281.1% | 0.2000% | 7.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00151 | 108.3% | 0.1632% | 5.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1623% | 5.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00161 | 97.6% | -0.1573% | -5.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00106 | 146.0% | -0.1553% | -5.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00155 | 96.0% | -0.1492% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.11 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **38,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
