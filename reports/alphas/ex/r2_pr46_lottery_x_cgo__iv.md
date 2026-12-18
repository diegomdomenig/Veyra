# r2_pr46_lottery_x_cgo__iv

xr(iv63) x xr(CGO): the residual-volatility component alone.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -191% / 13% / 9% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.00 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 4.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.63 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | 0.02 |
| residual Sharpe after momentum and reversal | 0.46 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.70 |
| rank IC x 100 | 0.31 | 0.39 |
| IC t-stat | 4.00 | 4.16 |
| P&L t-stat, gross, unsmoothed | -0.06 | 0.07 |
| Sharpe, gross, best-net half-life | 0.55 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.46** | 0.38 | -0.03 | 0.57 |
| unsmoothed (h0) | -0.02 | 0.14 | 0.24 | -0.23 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.21 | -0.09 | 0.11 | -0.04 | -0.16 | 0.71 | 0.02 | 0.29 | 0.34 | -0.24 | -0.27 | -0.05 | -0.15 | 0.14 | 0.66 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.02 | -1.97% | 1.68% | 13.3% |
| 2 | -0.45 | 0.07 | -0.94% | 0.83% | 6.6% |
| 5 | -0.26 | 0.15 | -0.54% | 0.61% | 4.8% |
| 10 | -0.11 | 0.24 | -0.23% | 0.49% | 3.9% |
| 20 | 0.06 | 0.36 | 0.12% | 0.41% | 3.3% |
| 40 | 0.22 | 0.49 | 0.49% | 0.36% | 2.8% |
| 60 | 0.30 | 0.55 | 0.67% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.28 | 0.29 | 0.30 | 0.29 | 0.29 | 0.27 | 0.27 | 0.27 | 0.26 | 0.27 | 0.28 | 0.30 | 0.28 | 0.29 | 0.31 | 0.30 | 0.29 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.73 | 0.41 | -0.46 | -1.76 | 0.73 | 0.41 |
| 2013 | 0.28 | 1.14 | 0.74 | 1.92 | 0.35 | 1.14 | 0.74 |
| 2014 | 0.51 | 0.85 | 0.52 | 1.21 | 0.14 | 0.85 | 0.52 |
| 2015 | 0.32 | 0.93 | 0.72 | 0.41 | -0.41 | 0.93 | 0.72 |
| 2016 | 0.24 | -0.99 | -1.25 | -0.88 | -1.92 | -0.99 | -1.25 |
| 2017 | 0.18 | 0.92 | 0.63 | 0.19 | -0.92 | 0.92 | 0.63 |
| 2018 | 0.17 | 1.46 | 1.14 | 0.46 | -0.84 | 1.46 | 1.14 |
| 2019 | 0.20 | -0.03 | -0.31 | -0.24 | -1.28 | -0.03 | -0.31 |
| 2020 | 0.12 | 0.11 | -0.10 | -1.06 | -1.71 | 0.11 | -0.10 |
| 2021 | 0.84 | 1.13 | 0.93 | 0.03 | -0.72 | 1.13 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -191% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.35% against 1.26%).
- Against the market: long side 1.15% a year (Sharpe 0.85), short side 0.13% (Sharpe 0.10; positive = its names lagged the market); long share 90%. Raw: long 9.00%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.01 | 0.35 |
| mid | 82% | 1.03% | 0.72 | 0.32 |
| high | 19% | 0.24% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.065% | -5.1% | 1696 |
| ITCI@2014-01-31 | ITCI | -0.049% | -3.9% | 1549 |
| ENPH@2012-03-30 | ENPH | 0.041% | 3.3% | 943 |
| TROX@2012-06-18 | TROX | 0.038% | 3.0% | 1612 |
| DXCM@2005-04-14 | DXCM | 0.038% | 3.0% | 2517 |
| IMMU@2004-01-02 |  | 0.038% | 3.0% | 880 |
| MRTX@2013-07-15 | MRTX | 0.037% | 2.9% | 1066 |
| AEGR@2010-10-22 | AEGR | 0.037% | 2.9% | 771 |
| EHTH@2006-10-13 | EHTH | 0.035% | 2.8% | 1824 |
| ODFL@2004-01-02 | ODFL | -0.034% | -2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00185 | 230.9% | -0.4269% | -3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00068 | 295.4% | -0.1997% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1976% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00115 | 168.1% | -0.1938% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00139 | 130.0% | -0.1809% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1772% | 1.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00198 | 85.3% | 0.1693% | 1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00171 | 98.0% | 0.1671% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00111 | 146.0% | -0.1622% | -1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00143 | 97.6% | -0.1400% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 6215% of the gross P&L (12% of the absolute contributions); top 10 names: 513%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against -0.04%).
- Against the market: long side 0.25% a year (Sharpe 0.22), short side -0.29% (Sharpe -0.23; positive = its names lagged the market); long share -556%. Raw: long 8.13%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 399% | -0.17% | -0.11 | 0.34 |
| mid | -456% | 0.20% | 0.18 | 0.33 |
| high | 158% | -0.07% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | -0.042% | 96.8% | 2008 |
| MGNX@2013-10-10 | MGNX | -0.040% | 91.1% | 1696 |
| AVII@2004-01-02 | SRPT | -0.040% | 91.0% | 2281 |
| TGI@2004-01-02 | TGI | -0.035% | 79.2% | 2517 |
| PCR@2004-01-02 | TPC | -0.034% | 78.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.034% | 76.8% | 985 |
| ENPH@2012-03-30 | ENPH | 0.033% | -76.0% | 943 |
| CIR@2004-01-02 | CIR | -0.033% | 74.9% | 2454 |
| RMTI@2004-01-02 | RMTI | -0.030% | 69.1% | 1084 |
| MRTX@2013-07-15 | MRTX | 0.030% | -68.0% | 1066 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2323% | 53.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00101 | 193.5% | 0.1949% | -44.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1839% | 42.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00098 | 170.8% | -0.1671% | 38.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1512% | 34.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00114 | 130.0% | -0.1483% | 33.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00122 | 119.6% | -0.1453% | 33.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 130.4% | -0.1326% | 30.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00132 | 96.0% | 0.1264% | -28.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1238% | 28.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.36 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **27,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
