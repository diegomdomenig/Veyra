# r2_ma63_subindustry_etf_momentum__top1

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: only the spread with the largest standardised loading (|L| x the spread's sd).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.31** |
| Sharpe, gross, unsmoothed | -0.87 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.48 / -0.97 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.30 / -0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 13% / 12% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.53 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.31 | -0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.87 | -1.00 |
| residual Sharpe after momentum and reversal | -0.48 | -0.54 |
| Sharpe, gross, returns clipped at ±30% | -0.30 | -0.44 |
| rank IC x 100 | -0.09 | -0.15 |
| IC t-stat | -1.53 | -1.82 |
| P&L t-stat, gross, unsmoothed | -2.94 | -3.30 |
| Sharpe, gross, best-net half-life | -0.31 | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 | -0.78 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.31 | **-0.48** | 0.13 | -0.02 | 0.18 |
| unsmoothed (h0) | -0.87 | -0.97 | 0.09 | -0.03 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | 0.02 | -0.03 | 0.03 | -0.01 | 0.36 | 0.08 | 0.01 | 0.11 | -0.19 | -0.14 | -0.09 | -0.07 | 0.05 | 0.18 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.73 | -0.87 | -3.44% | 2.10% | 16.7% |
| 2 | -1.86 | -0.80 | -2.38% | 1.10% | 8.8% |
| 5 | -1.56 | -0.74 | -2.04% | 0.82% | 6.5% |
| 10 | -1.35 | -0.67 | -1.80% | 0.65% | 5.1% |
| 20 | -1.13 | -0.57 | -1.53% | 0.51% | 4.1% |
| 40 | -0.91 | -0.41 | -1.22% | 0.41% | 3.3% |
| 60 | -0.78 | -0.31 | -1.04% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.07 | -0.05 | -0.04 | -0.05 | -0.06 | -0.05 | -0.05 | -0.05 | -0.02 | -0.04 | -0.04 | -0.02 | -0.00 | -0.01 | -0.02 | 0.01 | -0.00 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -1.13 | -1.59 | -1.87 | -3.82 | -1.13 | -1.59 |
| 2013 | -0.19 | 1.08 | 0.50 | -0.40 | -2.38 | 1.08 | 0.50 |
| 2014 | -0.04 | 0.13 | -0.68 | 0.04 | -3.65 | 0.13 | -0.68 |
| 2015 | 0.29 | -0.44 | -0.95 | 0.30 | -1.97 | -0.44 | -0.95 |
| 2016 | -0.48 | -1.72 | -2.27 | -2.78 | -4.91 | -1.72 | -2.27 |
| 2017 | 0.04 | -1.07 | -1.63 | -1.74 | -4.33 | -1.07 | -1.63 |
| 2018 | 0.05 | 0.21 | -0.34 | 0.53 | -1.79 | 0.21 | -0.34 |
| 2019 | -0.25 | -1.57 | -2.05 | -2.57 | -4.31 | -1.57 | -2.05 |
| 2020 | -0.21 | 0.60 | 0.25 | -0.69 | -1.89 | 0.60 | 0.25 |
| 2021 | 0.00 | 0.05 | -0.28 | -0.22 | -1.35 | 0.05 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.31

- Top 1% of name-days: 94% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.40% against -0.42%).
- Against the market: long side 0.45% a year (Sharpe 0.44), short side -0.88% (Sharpe -0.75; positive = its names lagged the market); long share -103%. Raw: long 8.32%, short -8.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | -0.28% | -0.37 | 0.30 |
| mid | 13% | -0.05% | -0.08 | 0.32 |
| high | 19% | -0.08% | -0.10 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLB@2004-01-02 | SLB | 0.041% | -9.9% | 2517 |
| WLL@2004-01-02 | WLL | -0.035% | 8.4% | 2077 |
| SM@2004-01-02 | SM | -0.034% | 8.1% | 2307 |
| TSLA@2010-06-29 | TSLA | 0.033% | -7.8% | 2328 |
| MDV@2006-03-15 |  | 0.032% | -7.8% | 1196 |
| SGY@2004-01-02 | SGY | -0.032% | 7.5% | 1027 |
| AMC@2013-12-18 | AMC | 0.030% | -7.2% | 1173 |
| IHP@2004-01-02 | DIN | -0.030% | 7.2% | 2517 |
| ENDP@2004-01-02 | ENDP | -0.030% | 7.2% | 1948 |
| QDEL@2004-01-02 | QDEL | -0.028% | 6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00191 | 97.6% | -0.1860% | 4.4% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | -0.00446 | 35.6% | -0.1588% | 3.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00158 | 95.2% | 0.1508% | -3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 130.4% | -0.1376% | 3.3% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | 0.00228 | 53.7% | 0.1222% | -2.9% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00169 | -69.6% | -0.1177% | 2.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00153 | 76.3% | 0.1169% | -2.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00112 | 96.0% | -0.1077% | 2.6% |  |
| 2021-06-02 | CNST@2018-07-19 | CNST | 0.00162 | 65.9% | 0.1067% | -2.6% |  |
| 2020-03-09 | SLB@2004-01-02 | SLB | -0.00388 | -27.4% | 0.1064% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.87

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe -0.87 (return a year -1.07% against -1.09%).
- Against the market: long side -0.23% a year (Sharpe -0.22), short side -0.87% (Sharpe -0.76; positive = its names lagged the market); long share 21%. Raw: long 7.65%, short -8.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | -0.53% | -0.75 | 0.30 |
| mid | 8% | -0.09% | -0.13 | 0.32 |
| high | 43% | -0.47% | -0.58 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.036% | -3.3% | 2517 |
| HTI@2004-11-01 | HALO | 0.034% | -3.1% | 2517 |
| ENDP@2004-01-02 | ENDP | -0.033% | 3.0% | 1948 |
| PLT@2004-01-02 | POLY | -0.032% | 2.9% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.031% | 2.8% | 2517 |
| BWS@2004-01-02 | CAL | -0.029% | 2.6% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.027% | 2.5% | 2517 |
| PENN@2004-01-02 | PENN | 0.027% | -2.4% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.027% | 2.4% | 2517 |
| IRWD@2010-02-03 | IRWD | 0.026% | -2.4% | 2265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00152 | 97.6% | -0.1488% | 1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00095 | 124.5% | -0.1185% | 1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00143 | 83.0% | -0.1183% | 1.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00125 | 91.1% | 0.1138% | -1.0% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00186 | 59.1% | -0.1100% | 1.0% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00201 | 51.2% | 0.1031% | -0.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00181 | 55.4% | -0.1000% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00085 | 108.0% | -0.0918% | 0.8% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00174 | 52.7% | 0.0918% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00062 | 145.0% | 0.0897% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.02 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **84,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
