# r2_ma63_subindustry_etf_momentum__own_ctrl

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: control: the stock's own SIC2-residual momentum, e summed over rows t-126 .. t-1.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -122% / 13% / 25% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.80 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / -0.01% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.26 | -0.27 |
| residual Sharpe after momentum and reversal | -0.11 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.14 |
| rank IC x 100 | 0.53 | 0.61 |
| IC t-stat | 2.80 | 2.77 |
| P&L t-stat, gross, unsmoothed | -0.71 | -0.80 |
| Sharpe, gross, best-net half-life | 0.27 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.86 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **-0.11** | 0.82 | -0.06 | 0.90 |
| unsmoothed (h0) | -0.26 | -0.37 | 0.59 | -0.42 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.18 | 0.15 | 0.02 | -0.03 | -0.04 | 0.89 | 0.04 | 0.34 | 0.23 | -0.34 | -0.37 | -0.26 | -0.28 | 0.25 | 0.86 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.26 | -2.63% | 1.43% | 11.3% |
| 2 | -0.42 | -0.16 | -1.51% | 0.70% | 5.5% |
| 5 | -0.29 | -0.07 | -1.03% | 0.52% | 4.1% |
| 10 | -0.18 | 0.01 | -0.66% | 0.44% | 3.5% |
| 20 | -0.06 | 0.11 | -0.23% | 0.39% | 3.1% |
| 40 | 0.06 | 0.22 | 0.21% | 0.36% | 2.8% |
| 60 | 0.12 | 0.27 | 0.47% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.53 | 0.54 | 0.55 | 0.55 | 0.54 | 0.56 | 0.56 | 0.57 | 0.56 | 0.54 | 0.56 | 0.55 | 0.57 | 0.57 | 0.58 | 0.60 | 0.62 | 0.62 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.48 | -0.67 | -1.88 | -2.56 | -0.48 | -0.67 |
| 2013 | 0.45 | 0.77 | 0.54 | 0.73 | -0.07 | 0.77 | 0.54 |
| 2014 | 0.41 | -0.27 | -0.51 | 0.06 | -0.69 | -0.27 | -0.51 |
| 2015 | 1.72 | 1.47 | 1.33 | 1.12 | 0.67 | 1.47 | 1.33 |
| 2016 | -0.14 | -1.76 | -1.93 | -1.85 | -2.48 | -1.76 | -1.93 |
| 2017 | 0.81 | 0.85 | 0.68 | 0.93 | 0.35 | 0.85 | 0.68 |
| 2018 | 1.30 | 1.03 | 0.87 | 1.54 | 1.01 | 1.03 | 0.87 |
| 2019 | -0.19 | -0.65 | -0.80 | -1.09 | -1.56 | -0.65 | -0.80 |
| 2020 | 0.37 | 0.13 | 0.02 | -1.12 | -1.36 | 0.13 | 0.02 |
| 2021 | 0.75 | 1.68 | 1.53 | 0.18 | -0.32 | 1.68 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -122% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.07% against 1.06%).
- Against the market: long side 1.09% a year (Sharpe 0.51), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 8.95%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.29% | -0.22 | 0.33 |
| mid | 75% | 0.80% | 0.46 | 0.34 |
| high | 53% | 0.56% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.070% | 6.5% | 862 |
| PBYI@2012-10-19 | PBYI | -0.056% | -5.3% | 1824 |
| MGNX@2013-10-10 | MGNX | -0.051% | -4.8% | 1615 |
| AXSM@2015-11-19 | AXSM | 0.051% | 4.8% | 568 |
| NVAX@2004-01-02 | NVAX | 0.044% | 4.1% | 985 |
| MAXR@2017-10-10 | MAXR | 0.043% | 4.0% | 629 |
| PENN@2004-01-02 | PENN | 0.043% | 4.0% | 2517 |
| ARIA@2004-01-02 |  | 0.042% | 4.0% | 1257 |
| IMMU@2004-01-02 |  | 0.041% | 3.9% | 799 |
| CLF@2004-01-02 | CLF | 0.038% | 3.6% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00186 | 295.4% | -0.5495% | -5.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00164 | 171.6% | -0.2815% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2657% | -2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00176 | 145.0% | 0.2549% | 2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00183 | 103.9% | 0.1897% | 1.8% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00253 | -74.4% | -0.1885% | -1.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00191 | 98.0% | 0.1873% | 1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00106 | 172.2% | 0.1825% | 1.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00178 | 101.1% | 0.1798% | 1.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00199 | 85.3% | 0.1695% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 232% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.90% against -0.95%).
- Against the market: long side -0.15% a year (Sharpe -0.08), short side -0.80% (Sharpe -0.37; positive = its names lagged the market); long share 15%. Raw: long 7.73%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | -0.59% | -0.47 | 0.34 |
| mid | 27% | -0.25% | -0.17 | 0.34 |
| high | 11% | -0.11% | -0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PENN@2004-01-02 | PENN | 0.045% | -4.8% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.045% | -4.7% | 862 |
| AVII@2004-01-02 | SRPT | -0.039% | 4.1% | 2075 |
| YELL@2004-01-02 | YRCW | -0.036% | 3.8% | 1386 |
| APA@2004-01-02 | APA | -0.036% | 3.7% | 2496 |
| TSRO@2012-06-28 |  | 0.035% | -3.7% | 1274 |
| CRC@2014-12-01 | CRC | -0.034% | 3.6% | 816 |
| DK@2006-05-04 | DK | 0.033% | -3.5% | 2517 |
| INSM@2004-01-02 | INSM | -0.033% | 3.4% | 1802 |
| ITCI@2014-01-31 | ITCI | -0.032% | 3.4% | 1468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00106 | 295.4% | -0.3134% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00122 | 170.8% | -0.2085% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1939% | 2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00103 | 172.2% | 0.1781% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00119 | 145.0% | 0.1732% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00126 | 130.0% | -0.1635% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00104 | 151.2% | 0.1576% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1519% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00147 | 98.0% | 0.1444% | -1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00165 | 85.3% | 0.1407% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.46 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **84,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
