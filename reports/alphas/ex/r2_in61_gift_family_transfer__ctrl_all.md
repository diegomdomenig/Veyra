# r2_in61_gift_family_transfer__ctrl_all

IN61 doubt-test control (IN62's gift set): code G disposals by officers and directors (people) of any recipient (the old all-gifts reading); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = +1 per owner (the same sign as the family transfers), score DEC(x, H), H = 120.

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 12% / 57% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -2.03 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | -0.0037 / -2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.54 | 0.19 |
| residual Sharpe after momentum and reversal | 0.52 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.36 |
| rank IC x 100 | -0.18 | 0.06 |
| IC t-stat | -2.03 | 0.75 |
| P&L t-stat, gross, unsmoothed | 1.75 | 0.59 |
| Sharpe, gross, best-net half-life | 0.60 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.52** | 0.14 | -0.02 | 0.25 |
| unsmoothed (h0) | 0.54 | 0.39 | 0.13 | 0.01 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.06 | 0.02 | 0.01 | -0.09 | 0.45 | 0.04 | 0.43 | 0.02 | -0.30 | -0.32 | -0.24 | -0.27 | 0.28 | 0.37 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.54 | -0.07% | 0.44% | 3.5% |
| 2 | -0.03 | 0.51 | -0.04% | 0.37% | 2.9% |
| 5 | -0.01 | 0.50 | -0.01% | 0.34% | 2.7% |
| 10 | 0.03 | 0.51 | 0.03% | 0.32% | 2.5% |
| 20 | 0.09 | 0.55 | 0.11% | 0.29% | 2.3% |
| 40 | 0.16 | 0.59 | 0.19% | 0.27% | 2.2% |
| 60 | 0.19 | 0.60 | 0.23% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 | -0.20 | -0.19 | -0.20 | -0.19 | -0.19 | -0.20 | -0.20 | -0.21 | -0.21 | -0.21 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 0.83 | 0.31 | 0.46 | -0.32 | 0.83 | 0.31 |
| 2013 | -0.02 | -0.53 | -1.08 | 0.46 | -0.26 | -0.53 | -1.08 |
| 2014 | -0.25 | 0.46 | -0.05 | 1.58 | 0.79 | 0.46 | -0.05 |
| 2015 | -0.41 | 1.61 | 1.12 | 0.62 | -0.10 | 1.61 | 1.12 |
| 2016 | -0.06 | -1.07 | -1.54 | -1.07 | -1.76 | -1.07 | -1.54 |
| 2017 | -0.02 | 2.40 | 1.91 | 1.89 | 1.20 | 2.40 | 1.91 |
| 2018 | -0.22 | -0.78 | -1.22 | -0.89 | -1.49 | -0.78 | -1.22 |
| 2019 | -0.29 | 0.22 | -0.19 | -0.89 | -1.47 | 0.22 | -0.19 |
| 2020 | 0.02 | 1.74 | 1.43 | 2.32 | 1.89 | 1.74 | 1.43 |
| 2021 | -0.26 | 0.58 | 0.25 | 0.32 | -0.23 | 0.58 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 83% of the gross P&L (12% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.79% against 0.75%).
- Against the market: long side 0.75% a year (Sharpe 0.58), short side -0.00% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.61%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.38% | 0.59 | 0.26 |
| mid | -28% | -0.21% | -0.30 | 0.33 |
| high | 77% | 0.57% | 0.64 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENTG@2004-01-02 | ENTG | 0.048% | 6.5% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.048% | 6.4% | 2517 |
| W@2014-10-02 | W | 0.047% | 6.2% | 1574 |
| ITCI@2014-01-31 | ITCI | 0.046% | 6.2% | 1595 |
| ENPH@2012-03-30 | ENPH | 0.042% | 5.6% | 989 |
| CNC@2004-01-02 | CNC | 0.040% | 5.3% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.040% | 5.3% | 2245 |
| SQ@2015-11-19 | SQ | 0.040% | 5.3% | 1279 |
| VEEV@2013-10-16 | VEEV | 0.038% | 5.1% | 1826 |
| ISRG@2004-01-02 | ISRG | 0.037% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00218 | 168.1% | 0.3658% | 4.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00156 | 193.5% | 0.3027% | 4.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00057 | 295.4% | -0.1693% | -2.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00201 | 79.9% | 0.1609% | 2.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00148 | 92.5% | 0.1370% | 1.8% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00182 | 75.0% | 0.1363% | 1.8% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00175 | -74.4% | -0.1302% | -1.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00200 | 61.9% | 0.1238% | 1.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00175 | -69.4% | -0.1212% | -1.6% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | 0.00200 | -59.7% | -0.1193% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 89% of the gross P&L (13% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.63% against 0.62%).
- Against the market: long side 0.65% a year (Sharpe 0.46), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 8.50%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.22% | 0.38 | 0.24 |
| mid | -7% | -0.04% | -0.07 | 0.32 |
| high | 72% | 0.45% | 0.54 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CMN@2004-01-02 |  | 0.038% | 6.1% | 2390 |
| SCSS@2004-01-02 | SNBR | 0.038% | 6.1% | 2517 |
| SQ@2015-11-19 | SQ | 0.036% | 5.8% | 1279 |
| TWLO@2016-06-23 | TWLO | 0.035% | 5.7% | 1133 |
| Z@2011-07-20 | Z | 0.035% | 5.6% | 2391 |
| ACAD@2004-05-27 | ACAD | 0.032% | 5.2% | 2245 |
| NVDA@2004-01-02 | NVDA | 0.031% | 5.1% | 2517 |
| CNC@2004-01-02 | CNC | 0.031% | 5.0% | 2517 |
| MSA@2004-01-02 | MSA | 0.030% | 4.8% | 2517 |
| MYOK@2015-10-29 |  | 0.030% | 4.8% | 797 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00168 | 168.1% | 0.2817% | 4.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00165 | 92.5% | 0.1525% | 2.5% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00177 | 79.9% | 0.1418% | 2.3% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00183 | -74.4% | -0.1361% | -2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00116 | 114.4% | 0.1322% | 2.1% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00186 | -69.4% | -0.1287% | -2.1% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00191 | 60.5% | 0.1159% | 1.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00190 | 57.0% | 0.1084% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00036 | 295.4% | -0.1077% | -1.7% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00150 | -66.0% | -0.0987% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.71 | -0.22 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **84,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
