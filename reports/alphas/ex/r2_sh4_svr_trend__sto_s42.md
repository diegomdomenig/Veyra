# r2_sh4_svr_trend__sto_s42

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), T of ln(sto).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.11 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 109% / 12% / 5% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.03 | -0.13 |
| residual Sharpe after momentum and reversal | -0.11 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.02 |
| rank IC x 100 | -0.02 | 0.09 |
| IC t-stat | -0.22 | 1.18 |
| P&L t-stat, gross, unsmoothed | -0.10 | -0.40 |
| Sharpe, gross, best-net half-life | -0.11 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.69 |
| best-net half-life | 5 | 5 |
| style R² | 0.31 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.03 | **-0.11** | 0.07 | -0.01 | 0.05 |
| unsmoothed (h0) | -0.03 | -0.11 | 0.07 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.29 | -0.03 | 0.03 | 0.04 | 0.26 | -0.02 | 0.18 | -0.36 | -0.21 | -0.21 | -0.31 | -0.24 | 0.19 | 0.31 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.03 | -1.30% | 1.01% | 8.0% |
| 2 | -0.69 | -0.06 | -1.02% | 0.68% | 5.4% |
| 5 | -0.66 | -0.11 | -0.99% | 0.57% | 4.5% |
| 10 | -0.70 | -0.20 | -1.05% | 0.50% | 3.9% |
| 20 | -0.74 | -0.29 | -1.12% | 0.43% | 3.4% |
| 40 | -0.80 | -0.39 | -1.25% | 0.39% | 3.1% |
| 60 | -0.86 | -0.48 | -1.39% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.04 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.06 | -0.06 | -0.07 | -0.09 | -0.10 | -0.10 | -0.11 | -0.13 | -0.13 | -0.13 | -0.14 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.23 | -1.40 | -0.23 | -1.40 | -0.19 | -0.97 |
| 2013 | 0.11 | 0.96 | -0.53 | 0.96 | -0.53 | 0.66 | -0.27 |
| 2014 | 0.21 | 0.86 | -0.16 | 0.86 | -0.16 | 0.63 | -0.04 |
| 2015 | -0.19 | -0.75 | -1.82 | -0.75 | -1.82 | -0.78 | -1.46 |
| 2016 | 0.00 | -0.80 | -1.80 | -0.80 | -1.80 | -1.34 | -1.99 |
| 2017 | -0.06 | 0.01 | -1.30 | 0.01 | -1.30 | -0.59 | -1.45 |
| 2018 | 0.30 | 1.14 | 0.14 | 1.14 | 0.14 | 1.22 | 0.57 |
| 2019 | -0.11 | -0.17 | -1.22 | -0.17 | -1.22 | 0.07 | -0.61 |
| 2020 | 0.26 | 0.18 | -0.30 | 0.18 | -0.30 | 0.10 | -0.24 |
| 2021 | -0.46 | -0.85 | -1.40 | -0.85 | -1.40 | -0.65 | -1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.03

- Top 1% of name-days: 109% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.06% against -0.05%).
- Against the market: long side 0.20% a year (Sharpe 0.21), short side -0.26% (Sharpe -0.33; positive = its names lagged the market); long share -352%. Raw: long 8.07%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -369% | 0.17% | 0.15 | 0.33 |
| mid | 512% | -0.23% | -0.25 | 0.34 |
| high | -43% | 0.02% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.040% | 87.8% | 2496 |
| AMHC@2004-01-02 | TVTY | 0.036% | -78.8% | 2490 |
| GME@2004-01-02 | GME | -0.036% | 78.3% | 2285 |
| OMI@2004-01-02 | OMI | 0.034% | -75.2% | 2367 |
| CWEI@2004-01-02 |  | -0.031% | 68.2% | 1311 |
| STMP@2004-01-02 |  | 0.031% | -67.8% | 2443 |
| NFLX@2004-01-02 | NFLX | 0.031% | -67.2% | 2517 |
| KMRT@2004-01-02 | SHLD | -0.028% | 61.2% | 1490 |
| Z@2011-07-20 | Z | 0.027% | -60.3% | 2391 |
| QDEL@2004-01-02 | QDEL | -0.027% | 59.2% | 2491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2664% | 58.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00089 | 295.4% | -0.2631% | 57.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1820% | 40.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00129 | 130.4% | -0.1685% | 37.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00122 | 121.7% | -0.1479% | 32.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00118 | 119.6% | -0.1405% | 30.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00119 | 114.4% | 0.1360% | -29.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00077 | 171.6% | -0.1321% | 29.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00074 | 172.2% | -0.1269% | 27.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00080 | 151.2% | 0.1208% | -26.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | 0.05 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **60,832**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
