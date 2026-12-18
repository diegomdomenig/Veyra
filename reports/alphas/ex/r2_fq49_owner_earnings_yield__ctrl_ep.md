# r2_fq49_owner_earnings_yield__ctrl_ep

Control: TTM net income / previous close market cap (E/P); ex-financials.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.02 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 638% / 13% / 161% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.31% / 0.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | -0.11 |
| residual Sharpe after momentum and reversal | 0.01 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.00 |
| rank IC x 100 | 0.36 | 0.65 |
| IC t-stat | 2.25 | 3.19 |
| P&L t-stat, gross, unsmoothed | -0.19 | -0.33 |
| Sharpe, gross, best-net half-life | -0.06 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.70 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.06 | **0.01** | -0.27 | 0.08 | 0.18 |
| unsmoothed (h0) | -0.06 | 0.01 | -0.27 | 0.08 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.05 | -0.44 | 0.01 | 0.06 | -0.12 | -0.38 | -0.08 | -0.30 | 0.12 | 0.37 | 0.37 | 0.74 | 0.38 | -0.28 | 0.70 | -1.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.06 | -0.96% | 0.51% | 4.1% |
| 2 | -0.32 | -0.12 | -0.99% | 0.37% | 2.9% |
| 5 | -0.37 | -0.18 | -1.13% | 0.33% | 2.6% |
| 10 | -0.40 | -0.21 | -1.20% | 0.31% | 2.5% |
| 20 | -0.42 | -0.24 | -1.27% | 0.30% | 2.4% |
| 40 | -0.43 | -0.25 | -1.30% | 0.30% | 2.3% |
| 60 | -0.41 | -0.23 | -1.25% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.35 | 0.33 | 0.32 | 0.31 | 0.30 | 0.29 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.24 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 0.80 | 0.36 | 0.80 | 0.36 | 0.80 | 0.36 |
| 2013 | 0.69 | -0.21 | -0.68 | -0.21 | -0.68 | -0.21 | -0.68 |
| 2014 | 0.69 | -0.36 | -0.70 | -0.36 | -0.70 | -0.36 | -0.70 |
| 2015 | 0.23 | 0.11 | -0.15 | 0.11 | -0.15 | 0.11 | -0.15 |
| 2016 | 1.23 | 1.61 | 1.33 | 1.61 | 1.33 | 1.61 | 1.33 |
| 2017 | 0.31 | -1.10 | -1.42 | -1.10 | -1.42 | -1.10 | -1.42 |
| 2018 | -0.64 | -1.57 | -1.84 | -1.57 | -1.84 | -1.57 | -1.84 |
| 2019 | -0.05 | -0.09 | -0.33 | -0.09 | -0.33 | -0.09 | -0.33 |
| 2020 | -0.83 | -1.17 | -1.33 | -1.17 | -1.33 | -1.17 | -1.33 |
| 2021 | 1.25 | 1.74 | 1.54 | 1.74 | 1.54 | 1.74 | 1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.06

- Top 1% of name-days: 638% of the gross P&L (13% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.05% against -0.20%).
- Against the market: long side -0.31% a year (Sharpe -0.14), short side 0.11% (Sharpe 0.06; positive = its names lagged the market); long share 158%. Raw: long 7.57%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -266% | 0.52% | 0.38 | 0.34 |
| mid | 207% | -0.41% | -0.30 | 0.33 |
| high | 159% | -0.31% | -0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.075% | 38.2% | 2478 |
| AMHC@2004-01-02 | TVTY | -0.062% | 31.4% | 2466 |
| BCEI@2011-12-15 |  | 0.054% | -27.3% | 1378 |
| FOSL@2004-01-02 | FOSL | -0.049% | 25.2% | 1949 |
| ADPT@2014-06-25 | ADPT | -0.049% | 24.9% | 442 |
| PCR@2004-01-02 | TPC | -0.048% | 24.5% | 2474 |
| EBIX@2004-01-02 | EBIX | 0.047% | -23.7% | 2465 |
| X@2004-01-02 | X | -0.046% | 23.4% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.045% | 22.8% | 2517 |
| CDIS@2004-01-02 | HLX | -0.044% | 22.2% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00178 | 146.0% | 0.2593% | -13.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2080% | 10.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00181 | 114.4% | -0.2068% | 10.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.1984% | 10.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00113 | 168.1% | -0.1903% | 9.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1872% | 9.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00197 | 91.1% | 0.1790% | -9.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1584% | 8.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00162 | 86.9% | 0.1410% | -7.2% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00240 | -57.4% | -0.1377% | 7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.17 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **57,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
