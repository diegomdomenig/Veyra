# r2_in61_gift_family_transfer__ctrl_out

IN61 doubt-test control (IN62's gift set): code G disposals by officers and directors (people) with no GRAT nature and no matching indirect acquisition of any nature (the stock left the insider's reported holdings) known by their K; per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = +1 per owner (the same sign as the family transfers), score DEC(x, H), H = 120.

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 13% / 82% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.95 |
| IC t-stat (Newey-West, 10 lags) | -3.10 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | -0.0044 / -2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.05 |
| residual Sharpe after momentum and reversal | 0.31 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.27 |
| rank IC x 100 | -0.33 | -0.11 |
| IC t-stat | -3.10 | -1.23 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.15 |
| Sharpe, gross, best-net half-life | 0.43 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.31** | 0.15 | -0.01 | 0.28 |
| unsmoothed (h0) | 0.31 | 0.09 | 0.16 | 0.01 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.09 | 0.02 | -0.00 | -0.08 | 0.49 | 0.03 | 0.46 | 0.01 | -0.32 | -0.34 | -0.25 | -0.30 | 0.29 | 0.41 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.31 | -0.32% | 0.45% | 3.6% |
| 2 | -0.21 | 0.28 | -0.26% | 0.37% | 2.9% |
| 5 | -0.16 | 0.30 | -0.21% | 0.34% | 2.7% |
| 10 | -0.12 | 0.33 | -0.15% | 0.32% | 2.5% |
| 20 | -0.05 | 0.37 | -0.07% | 0.29% | 2.3% |
| 40 | 0.01 | 0.41 | 0.01% | 0.27% | 2.2% |
| 60 | 0.04 | 0.43 | 0.06% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.34 | -0.34 | -0.34 | -0.34 | -0.35 | -0.34 | -0.34 | -0.33 | -0.34 | -0.35 | -0.35 | -0.36 | -0.36 | -0.35 | -0.36 | -0.35 | -0.36 | -0.36 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | 0.66 | 0.18 | 0.09 | -0.63 | 0.66 | 0.18 |
| 2013 | -0.12 | 0.11 | -0.43 | 0.94 | 0.21 | 0.11 | -0.43 |
| 2014 | -0.57 | -0.05 | -0.56 | 0.73 | -0.07 | -0.05 | -0.56 |
| 2015 | -0.51 | 1.61 | 1.15 | 0.95 | 0.26 | 1.61 | 1.15 |
| 2016 | -0.04 | -1.31 | -1.74 | -0.96 | -1.58 | -1.31 | -1.74 |
| 2017 | -0.09 | 2.23 | 1.78 | 1.53 | 0.86 | 2.23 | 1.78 |
| 2018 | -0.39 | -0.85 | -1.28 | -0.87 | -1.46 | -0.85 | -1.28 |
| 2019 | -0.52 | -0.26 | -0.66 | -1.38 | -1.90 | -0.26 | -0.66 |
| 2020 | -0.13 | 1.46 | 1.18 | 1.81 | 1.45 | 1.46 | 1.18 |
| 2021 | -0.50 | 0.28 | -0.02 | -0.25 | -0.77 | 0.28 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 80% of the gross P&L (13% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.60% against 0.57%).
- Against the market: long side 0.70% a year (Sharpe 0.48), short side -0.14% (Sharpe -0.18; positive = its names lagged the market); long share 125%. Raw: long 8.57%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.31% | 0.47 | 0.25 |
| mid | -38% | -0.21% | -0.30 | 0.32 |
| high | 83% | 0.47% | 0.49 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.056% | 9.8% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.052% | 9.2% | 989 |
| ITCI@2014-01-31 | ITCI | 0.049% | 8.7% | 1595 |
| ENTG@2004-01-02 | ENTG | 0.048% | 8.4% | 2517 |
| SCH@2004-01-02 | SCHW | 0.046% | 8.2% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.045% | 7.9% | 1826 |
| AMZN@2004-01-02 | AMZN | 0.045% | 7.9% | 2517 |
| NOW@2012-06-29 | NOW | 0.043% | 7.5% | 2142 |
| ISRG@2004-01-02 | ISRG | 0.042% | 7.4% | 2517 |
| W@2014-10-02 | W | 0.042% | 7.4% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00256 | 168.1% | 0.4297% | 7.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00189 | 193.5% | 0.3661% | 6.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00213 | -74.4% | -0.1587% | -2.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00169 | 92.5% | 0.1565% | 2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00050 | 295.4% | -0.1490% | -2.6% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00215 | -69.4% | -0.1489% | -2.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00127 | 92.4% | 0.1176% | 2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00099 | 114.4% | 0.1135% | 2.0% |  |
| 2018-12-20 | GTHX@2017-05-17 | GTHX | 0.00265 | -42.6% | -0.1130% | -2.0% |  |
| 2019-08-13 | BE@2018-07-25 | BE | 0.00263 | -42.5% | -0.1117% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 158% of the gross P&L (14% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.38% against 0.39%).
- Against the market: long side 0.54% a year (Sharpe 0.32), short side -0.13% (Sharpe -0.13; positive = its names lagged the market); long share 132%. Raw: long 8.38%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.16% | 0.27 | 0.23 |
| mid | -43% | -0.17% | -0.24 | 0.32 |
| high | 100% | 0.39% | 0.41 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.045% | 11.6% | 2517 |
| MYOK@2015-10-29 |  | 0.039% | 10.0% | 797 |
| CMN@2004-01-02 |  | 0.038% | 10.0% | 2390 |
| ENPH@2012-03-30 | ENPH | 0.038% | 9.8% | 989 |
| Z@2011-07-20 | Z | 0.036% | 9.3% | 2391 |
| GPRO@2014-06-26 | GPRO | -0.036% | -9.3% | 1244 |
| SCH@2004-01-02 | SCHW | 0.035% | 9.2% | 2517 |
| STMP@2004-01-02 |  | 0.035% | 9.1% | 2475 |
| ISRG@2004-01-02 | ISRG | 0.034% | 8.8% | 2517 |
| NOW@2012-06-29 | NOW | 0.034% | 8.8% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00198 | 168.1% | 0.3333% | 8.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00179 | 114.4% | 0.2046% | 5.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00192 | 92.5% | 0.1772% | 4.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00229 | -74.4% | -0.1703% | -4.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00241 | -69.4% | -0.1672% | -4.3% |  |
| 2019-08-16 | SLDB@2018-01-26 | SLDB | 0.00279 | 43.3% | 0.1208% | 3.1% |  |
| 2019-08-13 | BE@2018-07-25 | BE | 0.00282 | -42.5% | -0.1200% | -3.1% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | 0.00186 | 57.8% | 0.1078% | 2.8% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00149 | 69.6% | 0.1035% | 2.7% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | 0.00172 | -59.7% | -0.1026% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.74 | -0.38 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **84,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
