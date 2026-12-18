# r2_pm59_seasonality_resid__ctrl_ind

Control: industry seasonality, mean industry 21-session window return of years 1-4.

Family PM, catalogue idea PM59; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.32 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.45 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.18 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.41 | 0.16 |
| residual Sharpe after momentum and reversal | 0.32 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.18 |
| rank IC x 100 | 0.35 | 0.30 |
| IC t-stat | 2.00 | 1.45 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.54 |
| Sharpe, gross, best-net half-life | 0.33 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.43 | **0.32** | 0.07 | 0.06 | 0.02 |
| unsmoothed (h0) | 0.41 | 0.31 | 0.05 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | 0.04 | 0.00 | -0.02 | -0.05 | 0.26 | -0.06 | 0.43 | -0.02 | -0.24 | -0.24 | -0.10 | -0.19 | 0.17 | 0.24 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.41 | -2.82% | 3.86% | 30.6% |
| 2 | -0.21 | 0.43 | -0.65% | 1.77% | 14.0% |
| 5 | -0.10 | 0.39 | -0.31% | 1.27% | 10.1% |
| 10 | -0.06 | 0.34 | -0.19% | 1.01% | 8.0% |
| 20 | -0.02 | 0.30 | -0.05% | 0.79% | 6.3% |
| 40 | 0.04 | 0.31 | 0.15% | 0.62% | 4.9% |
| 60 | 0.09 | 0.33 | 0.29% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.28 | 0.34 | 0.25 | 0.24 | 0.25 | 0.21 | 0.28 | 0.26 | 0.27 | 0.16 | 0.13 | 0.12 | 0.01 | -0.05 | -0.12 | -0.16 | -0.16 | -0.21 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 0.98 | 0.06 | 0.97 | -1.02 | 0.37 | 0.05 |
| 2013 | 0.39 | 1.45 | 0.30 | 1.49 | -0.82 | 0.95 | 0.51 |
| 2014 | -0.18 | 0.47 | -0.42 | -0.23 | -1.99 | 1.93 | 1.60 |
| 2015 | 1.11 | 1.91 | 1.22 | 1.86 | 0.39 | 1.07 | 0.82 |
| 2016 | 0.22 | -0.31 | -0.93 | -0.38 | -1.60 | -1.12 | -1.32 |
| 2017 | 0.41 | 0.69 | -0.01 | 0.76 | -0.62 | 0.13 | -0.15 |
| 2018 | 0.41 | 1.12 | 0.38 | 1.42 | -0.13 | 0.50 | 0.26 |
| 2019 | 0.93 | 1.32 | 0.63 | 1.71 | 0.29 | 0.62 | 0.40 |
| 2020 | 0.34 | -0.11 | -0.51 | -0.18 | -1.00 | 0.58 | 0.38 |
| 2021 | -0.74 | -1.34 | -1.86 | -1.46 | -2.57 | -0.43 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.43

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.39% against 1.36%).
- Against the market: long side 0.72% a year (Sharpe 0.39), short side 0.64% (Sharpe 0.33; positive = its names lagged the market); long share 53%. Raw: long 8.59%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.48% | 0.42 | 0.31 |
| mid | 17% | 0.23% | 0.20 | 0.32 |
| high | 48% | 0.65% | 0.43 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | 0.046% | 3.4% | 2077 |
| KMRT@2004-01-02 | SHLD | 0.041% | 3.0% | 1490 |
| PETD@2004-01-02 | PDCE | -0.039% | -2.9% | 2517 |
| IMMU@2004-01-02 |  | -0.037% | -2.7% | 427 |
| AVII@2004-01-02 | SRPT | 0.036% | 2.6% | 1829 |
| AMC@2013-12-18 | AMC | -0.036% | -2.6% | 992 |
| OLG@2004-01-02 | BRS | 0.032% | 2.4% | 1742 |
| GME@2004-01-02 | GME | -0.032% | -2.3% | 2285 |
| LJPC@2004-01-02 | LJPC | 0.030% | 2.2% | 153 |
| TMHC@2013-04-10 | TMHC | -0.029% | -2.1% | 1412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2247% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00220 | 95.2% | -0.2098% | -1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00135 | 134.8% | -0.1824% | -1.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00168 | 92.5% | 0.1555% | 1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00156 | 98.0% | -0.1526% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00086 | 172.2% | -0.1489% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00125 | 112.2% | 0.1400% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1394% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00112 | 121.7% | 0.1360% | 1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00127 | 103.9% | -0.1324% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 9% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.31% against 1.29%).
- Against the market: long side 0.77% a year (Sharpe 0.42), short side 0.51% (Sharpe 0.27; positive = its names lagged the market); long share 60%. Raw: long 8.64%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.49% | 0.42 | 0.31 |
| mid | 23% | 0.30% | 0.26 | 0.32 |
| high | 39% | 0.50% | 0.34 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | -0.039% | -3.0% | 2517 |
| GME@2004-01-02 | GME | -0.037% | -2.8% | 2285 |
| IMMU@2004-01-02 |  | -0.036% | -2.8% | 427 |
| WLL@2004-01-02 | WLL | 0.034% | 2.6% | 2077 |
| TMHC@2013-04-10 | TMHC | -0.032% | -2.5% | 1412 |
| ABG@2004-01-02 | ABG | 0.032% | 2.5% | 2517 |
| KMRT@2004-01-02 | SHLD | 0.031% | 2.4% | 1490 |
| CLF@2004-01-02 | CLF | 0.031% | 2.4% | 2223 |
| TWP@2004-01-02 | TREX | 0.031% | 2.4% | 2517 |
| OLG@2004-01-02 | BRS | 0.030% | 2.3% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2128% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1981% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00206 | 95.2% | -0.1962% | -1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00120 | 134.8% | -0.1616% | -1.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00162 | 92.5% | 0.1501% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00085 | 172.2% | -0.1470% | -1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00148 | 98.0% | -0.1448% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00128 | 112.2% | 0.1435% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1387% | 1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00114 | 114.4% | -0.1307% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.26 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **44,830**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
