# r2_in80_dual_insider_relative__ctrl_any

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; control: +1 per owner on every company of an active owner, traded or not.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 234% / 12% / 238% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -1.07 |
| IC t-stat (Newey-West, 10 lags) | -3.48 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0043 / -2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | 0.08 |
| residual Sharpe after momentum and reversal | 0.30 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.31 |
| rank IC x 100 | -0.25 | -0.00 |
| IC t-stat | -3.48 | -0.07 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.26 |
| Sharpe, gross, best-net half-life | 0.18 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.18 | **0.30** | -0.05 | -0.01 | 0.04 |
| unsmoothed (h0) | 0.10 | 0.04 | -0.03 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.09 | -0.19 | -0.03 | -0.00 | 0.07 | -0.18 | 0.05 | -0.16 | -0.03 | 0.14 | 0.18 | 0.15 | 0.27 | -0.11 | 0.16 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.10 | -0.73% | 0.59% | 4.7% |
| 2 | -0.60 | 0.10 | -0.61% | 0.47% | 3.7% |
| 5 | -0.58 | 0.09 | -0.58% | 0.42% | 3.4% |
| 10 | -0.55 | 0.09 | -0.55% | 0.39% | 3.1% |
| 20 | -0.49 | 0.10 | -0.50% | 0.36% | 2.8% |
| 40 | -0.38 | 0.16 | -0.40% | 0.32% | 2.5% |
| 60 | -0.32 | 0.18 | -0.35% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.24 | -0.24 | -0.24 | -0.24 | -0.24 | -0.25 | -0.25 | -0.24 | -0.26 | -0.26 | -0.26 | -0.27 | -0.29 | -0.29 | -0.30 | -0.28 | -0.29 | -0.30 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 0.01 | -0.63 | 0.56 | -0.48 | 0.01 | -0.63 |
| 2013 | -0.14 | 1.55 | 0.89 | 1.29 | 0.14 | 1.55 | 0.89 |
| 2014 | -0.10 | 1.55 | 1.04 | 2.62 | 1.61 | 1.55 | 1.04 |
| 2015 | -0.26 | -0.80 | -1.36 | 0.36 | -0.56 | -0.80 | -1.36 |
| 2016 | 0.07 | 1.38 | 0.85 | 0.05 | -0.87 | 1.38 | 0.85 |
| 2017 | -0.51 | 0.57 | -0.03 | -1.10 | -2.05 | 0.57 | -0.03 |
| 2018 | -0.24 | -1.43 | -2.02 | -0.70 | -1.68 | -1.43 | -2.02 |
| 2019 | -0.37 | -0.09 | -0.53 | -0.40 | -1.21 | -0.09 | -0.53 |
| 2020 | -0.35 | -0.23 | -0.62 | 0.13 | -0.41 | -0.23 | -0.62 |
| 2021 | -0.40 | -0.06 | -0.53 | -1.03 | -1.86 | -0.06 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.18

- Top 1% of name-days: 234% of the gross P&L (12% of the absolute contributions); top 10 names: 238%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.14% against 0.20%).
- Against the market: long side 0.32% a year (Sharpe 0.39), short side -0.13% (Sharpe -0.25; positive = its names lagged the market); long share 172%. Raw: long 8.20%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -201% | -0.40% | -0.60 | 0.29 |
| mid | 202% | 0.41% | 0.51 | 0.33 |
| high | 99% | 0.20% | 0.31 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | 0.063% | 31.3% | 2245 |
| WAL@2005-06-30 | WAL | 0.061% | 30.3% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.060% | 30.1% | 2014 |
| GME@2004-01-02 | GME | 0.059% | 29.6% | 2285 |
| FIX@2004-01-02 | FIX | 0.046% | 22.8% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.045% | 22.4% | 2517 |
| BYD@2004-01-02 | BYD | 0.037% | 18.7% | 2517 |
| SGEN@2004-01-02 | SGEN | 0.037% | 18.3% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.035% | 17.3% | 1933 |
| INCY@2004-01-02 | INCY | 0.035% | 17.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00161 | 281.1% | 0.4524% | 22.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00160 | 112.2% | 0.1789% | 8.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1729% | -8.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00116 | 134.8% | 0.1561% | 7.8% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00206 | 75.0% | 0.1543% | 7.7% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00196 | -73.9% | -0.1447% | -7.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00217 | 64.4% | 0.1397% | 7.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00191 | 70.5% | 0.1348% | 6.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00157 | -81.2% | -0.1276% | -6.4% | yes |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00153 | 81.4% | 0.1249% | 6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 677% of the gross P&L (12% of the absolute contributions); top 10 names: 302%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.17% against 0.11%).
- Against the market: long side 0.23% a year (Sharpe 0.26), short side -0.15% (Sharpe -0.29; positive = its names lagged the market); long share 289%. Raw: long 8.11%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -336% | -0.35% | -0.60 | 0.26 |
| mid | 281% | 0.30% | 0.39 | 0.33 |
| high | 154% | 0.16% | 0.28 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.058% | 54.7% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.050% | 47.2% | 2014 |
| VSTO@2015-02-10 | VSTO | 0.037% | 34.9% | 1491 |
| NVDA@2004-01-02 | NVDA | 0.036% | 34.4% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.035% | 33.2% | 2245 |
| URI@2004-01-02 | URI | 0.034% | 32.4% | 2517 |
| WAL@2005-06-30 | WAL | 0.034% | 32.2% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.032% | 30.1% | 1933 |
| SGEN@2004-01-02 | SGEN | 0.031% | 29.1% | 2517 |
| TROX@2012-06-18 | TROX | -0.028% | -26.7% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00102 | 281.1% | 0.2861% | 27.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00132 | 112.2% | 0.1475% | 14.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00098 | 134.8% | 0.1327% | 12.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00142 | 88.3% | 0.1259% | 11.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00083 | 146.0% | 0.1218% | 11.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00153 | 75.0% | 0.1144% | 10.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00103 | 103.9% | 0.1073% | 10.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00034 | 295.4% | -0.1002% | -9.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00121 | 81.4% | 0.0988% | 9.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00132 | -72.0% | -0.0952% | -9.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.22 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **89,287**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
