# r2_ma31_homebuilt_surprise_index_cyclical__mkt_chg21

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: ``__mkt`` with the 21-session change of the index.

Family MA, catalogue idea MA31; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.21 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.24 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 12% / 24% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.61.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | -0.13 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | -0.13 |
| residual Sharpe after momentum and reversal | 0.21 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | -0.16 |
| rank IC x 100 | 0.08 | 0.04 |
| IC t-stat | 0.45 | 0.12 |
| P&L t-stat, gross, unsmoothed | 0.61 | -0.41 |
| Sharpe, gross, best-net half-life | 0.14 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.27 | **0.21** | 0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.20 | 0.17 | 0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.05 | -0.03 | 0.05 | 0.02 | 0.23 | -0.03 | 0.18 | -0.02 | -0.09 | -0.18 | -0.10 | -0.12 | 0.10 | 0.08 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.20 | -2.25% | 2.52% | 20.0% |
| 2 | -0.83 | 0.03 | -2.21% | 2.04% | 16.2% |
| 5 | -0.42 | 0.27 | -1.12% | 1.58% | 12.6% |
| 10 | -0.35 | 0.27 | -0.93% | 1.39% | 11.0% |
| 20 | -0.32 | 0.20 | -0.87% | 1.15% | 9.1% |
| 40 | -0.27 | 0.17 | -0.76% | 0.98% | 7.8% |
| 60 | -0.27 | 0.14 | -0.74% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.05 | -0.19 | -0.10 | 0.02 | 0.12 | 0.04 | 0.00 | 0.19 | 0.08 | -0.06 | -0.08 | -0.13 | -0.18 | -0.09 | -0.09 | 0.11 | 0.11 | 0.12 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.26 | 1.59 | 0.70 | 3.36 | 2.25 | 1.80 | 1.35 |
| 2013 | -0.23 | -0.83 | -1.96 | -1.31 | -2.55 | 0.18 | -0.60 |
| 2014 | 0.40 | 2.47 | 1.80 | 0.71 | -0.67 | 1.11 | 0.69 |
| 2015 | -0.29 | 0.26 | -0.32 | -0.60 | -1.98 | 0.89 | 0.61 |
| 2016 | 0.09 | -0.19 | -0.70 | 0.53 | -0.22 | -0.04 | -0.38 |
| 2017 | -0.03 | 0.28 | -0.49 | 0.17 | -1.01 | -0.57 | -1.02 |
| 2018 | 0.38 | -0.18 | -0.83 | 0.45 | -0.98 | 0.40 | -0.03 |
| 2019 | -0.26 | 0.53 | 0.09 | -0.67 | -1.34 | -0.03 | -0.45 |
| 2020 | -0.39 | -0.54 | -1.04 | 0.34 | -0.67 | -0.81 | -1.13 |
| 2021 | -0.16 | -0.36 | -0.92 | -0.67 | -1.76 | -1.06 | -1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.27

- Top 1% of name-days: 16% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.64% against 0.71%).
- Against the market: long side 0.87% a year (Sharpe 0.60), short side -0.18% (Sharpe -0.11; positive = its names lagged the market); long share 126%. Raw: long 8.74%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.39% | 0.34 | 0.31 |
| mid | 47% | 0.33% | 0.29 | 0.33 |
| high | -2% | -0.01% | -0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| P@2011-06-15 |  | 0.047% | 6.7% | 1320 |
| DVN@2004-01-02 | DVN | 0.045% | 6.4% | 2517 |
| XEC@2004-01-02 |  | 0.044% | 6.2% | 2475 |
| MCFT@2015-07-17 | MCFT | 0.043% | 6.1% | 438 |
| HIIQ@2013-02-08 |  | -0.042% | -6.0% | 438 |
| THRX@2004-10-05 | INVA | 0.040% | 5.7% | 2517 |
| TRHC@2016-09-29 | TRHC | -0.040% | -5.6% | 606 |
| OVAS@2013-04-30 | OVAS | -0.038% | -5.4% | 146 |
| BCEI@2011-12-15 |  | 0.035% | 4.9% | 1275 |
| EXEL@2004-01-02 | EXEL | 0.034% | 4.9% | 1659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-09 | OVAS@2013-04-30 | OVAS | -0.02475 | 15.5% | -0.3842% | -5.4% |  |
| 2014-11-05 | CHUY@2012-07-24 | CHUY | 0.01032 | -31.5% | -0.3248% | -4.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00269 | 103.9% | 0.2793% | 3.9% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | -0.00680 | -39.4% | 0.2676% | 3.8% |  |
| 2013-09-09 | FIO@2011-06-09 | FIO | -0.01018 | 25.6% | -0.2603% | -3.7% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.00721 | 36.0% | -0.2598% | -3.7% |  |
| 2017-12-07 | NCS@2004-01-02 | NCS | -0.01757 | 14.8% | -0.2594% | -3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2222% | 3.1% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | -0.01048 | -20.0% | 0.2096% | 3.0% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00279 | 71.6% | 0.1999% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.42% against 0.51%).
- Against the market: long side 0.68% a year (Sharpe 0.47), short side -0.16% (Sharpe -0.11; positive = its names lagged the market); long share 132%. Raw: long 8.54%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.35% | 0.32 | 0.31 |
| mid | 43% | 0.22% | 0.20 | 0.33 |
| high | -11% | -0.06% | -0.05 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | 0.054% | 10.6% | 1824 |
| SGMS@2004-01-02 | SGMS | -0.047% | -9.1% | 2517 |
| MTDR@2012-02-02 | MTDR | 0.047% | 9.1% | 1677 |
| CHEF@2011-07-28 | CHEF | 0.046% | 9.0% | 480 |
| XEC@2004-01-02 |  | 0.044% | 8.5% | 2475 |
| FANG@2012-10-12 | FANG | 0.039% | 7.7% | 1761 |
| CWH@2016-10-07 | CWH | 0.039% | 7.6% | 753 |
| EXAS@2004-01-02 | EXAS | -0.039% | -7.6% | 2475 |
| CHGO@2004-01-02 | BJRI | 0.038% | 7.5% | 2517 |
| DVN@2004-01-02 | DVN | 0.036% | 7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00127 | 171.6% | 0.2182% | 4.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00197 | -84.5% | -0.1663% | -3.2% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1510% | -2.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00214 | -64.1% | 0.1375% | 2.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00157 | -86.4% | 0.1356% | 2.6% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00117 | 112.4% | -0.1313% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1303% | 2.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00224 | -54.7% | 0.1228% | 2.4% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00187 | 65.2% | -0.1217% | -2.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1204% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.12 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **71,549**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
