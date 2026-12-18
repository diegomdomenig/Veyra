# r2_sh4_svr_trend__sto_s5

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (5, 63), T of ln(sto).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.23 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.36 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -67% / 12% / -23% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.63 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.17 |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -1.45 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.20 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.24 | 0.16 |
| residual Sharpe after momentum and reversal | 0.23 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.30 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 2.63 | 2.60 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.50 |
| Sharpe, gross, best-net half-life | -0.05 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.60 |
| best-net half-life | 40 | 20 |
| style R² | 0.37 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.24 | **0.23** | 0.04 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.24 | 0.26 | 0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.05 | 0.30 | -0.06 | 0.05 | 0.07 | 0.30 | -0.01 | 0.17 | -0.42 | -0.21 | -0.24 | -0.31 | -0.26 | 0.14 | 0.37 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.09 | 0.24 | -4.34% | 4.43% | 35.1% |
| 2 | -1.80 | 0.22 | -2.59% | 2.66% | 21.1% |
| 5 | -1.17 | 0.24 | -1.76% | 1.87% | 14.8% |
| 10 | -0.85 | 0.22 | -1.34% | 1.42% | 11.3% |
| 20 | -0.70 | 0.11 | -1.19% | 1.13% | 8.9% |
| 40 | -0.68 | -0.05 | -1.27% | 0.93% | 7.4% |
| 60 | -0.71 | -0.16 | -1.42% | 0.85% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.16 | 0.10 | 0.06 | 0.06 | 0.07 | 0.07 | 0.10 | 0.12 | 0.12 | 0.10 | 0.11 | 0.09 | 0.06 | 0.05 | 0.01 | -0.02 | -0.02 | -0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.52 | -1.22 | -0.00 | -4.21 | 0.18 | -0.68 |
| 2013 | 0.21 | 1.42 | -0.69 | 1.82 | -3.02 | 1.07 | -0.07 |
| 2014 | 0.30 | 0.80 | -0.81 | 0.28 | -3.70 | 0.63 | -0.04 |
| 2015 | 0.22 | -0.11 | -1.88 | 0.74 | -3.12 | -0.60 | -1.42 |
| 2016 | 0.39 | 0.34 | -1.43 | 1.09 | -3.05 | -1.44 | -2.26 |
| 2017 | 0.72 | 1.34 | -0.35 | 2.04 | -2.19 | 0.48 | -0.38 |
| 2018 | -0.05 | 0.20 | -1.49 | -0.37 | -4.15 | 0.49 | -0.31 |
| 2019 | -0.03 | -1.38 | -3.16 | -1.92 | -6.07 | -0.89 | -1.78 |
| 2020 | 0.69 | 1.42 | 0.62 | 1.15 | -0.82 | 0.69 | 0.34 |
| 2021 | -0.43 | -1.95 | -3.02 | -1.64 | -3.95 | -1.16 | -1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.24

- Top 1% of name-days: -67% of the gross P&L (12% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.52% against 0.36%).
- Against the market: long side 0.59% a year (Sharpe 0.63), short side -0.23% (Sharpe -0.28; positive = its names lagged the market); long share 165%. Raw: long 8.46%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.09% | -0.10 | 0.33 |
| mid | 40% | 0.15% | 0.16 | 0.33 |
| high | 84% | 0.31% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.053% | -14.6% | 1742 |
| NVAX@2004-01-02 | NVAX | 0.049% | 13.5% | 985 |
| STMP@2004-01-02 |  | 0.043% | 11.9% | 2468 |
| YELL@2004-01-02 | YRCW | -0.042% | -11.7% | 1386 |
| ZGNX@2010-11-23 | ZGNX | -0.040% | -11.1% | 1574 |
| APA@2004-01-02 | APA | -0.039% | -10.8% | 2496 |
| ACAD@2004-05-27 | ACAD | 0.033% | 9.0% | 2245 |
| ICPT@2012-10-11 | ICPT | -0.033% | -9.0% | 2014 |
| TLRY@2018-07-19 | TLRY | -0.031% | -8.5% | 588 |
| CLVS@2011-11-16 | CLVS | 0.031% | 8.5% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2695% | -7.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2653% | -7.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00147 | 172.2% | -0.2526% | -7.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00129 | 193.5% | -0.2489% | -6.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00082 | 295.4% | -0.2415% | -6.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00117 | 199.7% | -0.2346% | -6.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00153 | 130.4% | -0.1996% | -5.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1708% | -4.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00133 | 121.7% | -0.1613% | -4.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00130 | 119.6% | -0.1551% | -4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -192% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.54% against 0.34%).
- Against the market: long side 0.45% a year (Sharpe 0.53), short side -0.11% (Sharpe -0.14; positive = its names lagged the market); long share 133%. Raw: long 8.33%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -61% | -0.21% | -0.24 | 0.33 |
| mid | 31% | 0.10% | 0.13 | 0.34 |
| high | 130% | 0.44% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.056% | 16.5% | 985 |
| MGNX@2013-10-10 | MGNX | -0.040% | -11.7% | 1742 |
| YELL@2004-01-02 | YRCW | -0.038% | -11.3% | 1386 |
| ESPR@2013-06-26 | ESPR | -0.035% | -10.4% | 1762 |
| CLVS@2011-11-16 | CLVS | 0.033% | 9.8% | 1913 |
| TLRY@2018-07-19 | TLRY | -0.031% | -9.1% | 588 |
| KPTI@2013-11-06 | KPTI | 0.031% | 9.1% | 1699 |
| ACAD@2004-05-27 | ACAD | 0.030% | 9.0% | 2241 |
| OMI@2004-01-02 | OMI | 0.030% | 8.9% | 2367 |
| CRC@2014-12-01 | CRC | -0.028% | -8.3% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00092 | 281.1% | -0.2577% | -7.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2160% | -6.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1990% | -5.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00106 | 172.2% | -0.1826% | -5.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00083 | 199.7% | -0.1666% | -4.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00056 | 295.4% | -0.1662% | -4.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00123 | 130.4% | -0.1610% | -4.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1503% | -4.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1278% | -3.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00117 | 99.8% | -0.1169% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.26 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **60,818**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
