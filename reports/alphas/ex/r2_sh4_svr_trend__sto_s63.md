# r2_sh4_svr_trend__sto_s63

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), T of ln(sto).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.42 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.21 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / -46% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.26 | -0.36 |
| residual Sharpe after momentum and reversal | -0.42 | -0.40 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.25 |
| rank IC x 100 | -0.08 | 0.07 |
| IC t-stat | -1.15 | 0.86 |
| P&L t-stat, gross, unsmoothed | -0.83 | -1.09 |
| Sharpe, gross, best-net half-life | -0.34 | -0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.82 |
| best-net half-life | 20 | 20 |
| style R² | 0.23 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.26 | **-0.42** | 0.09 | 0.02 | 0.09 |
| unsmoothed (h0) | -0.26 | -0.42 | 0.09 | 0.02 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | 0.16 | -0.00 | 0.01 | -0.04 | 0.28 | -0.08 | 0.16 | -0.19 | -0.25 | -0.19 | -0.22 | -0.18 | 0.21 | 0.23 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | -0.26 | -1.35% | 0.73% | 5.8% |
| 2 | -0.81 | -0.28 | -1.16% | 0.50% | 4.0% |
| 5 | -0.80 | -0.31 | -1.13% | 0.43% | 3.4% |
| 10 | -0.79 | -0.33 | -1.11% | 0.39% | 3.1% |
| 20 | -0.77 | -0.34 | -1.09% | 0.36% | 2.8% |
| 40 | -0.80 | -0.40 | -1.15% | 0.33% | 2.6% |
| 60 | -0.85 | -0.46 | -1.23% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.08 | -0.09 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.09 | -0.09 | -0.09 | -0.10 | -0.09 | -0.10 | -0.09 | -0.10 | -0.09 | -0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.45 | -1.45 | -0.45 | -1.45 | -0.33 | -0.94 |
| 2013 | -0.14 | 0.00 | -1.01 | 0.00 | -1.01 | 0.02 | -0.55 |
| 2014 | -0.02 | -0.03 | -0.88 | -0.03 | -0.88 | -0.71 | -1.24 |
| 2015 | -0.14 | -0.47 | -1.22 | -0.47 | -1.22 | -0.28 | -0.74 |
| 2016 | -0.24 | -1.75 | -2.58 | -1.75 | -2.58 | -1.85 | -2.38 |
| 2017 | 0.03 | 0.64 | -0.38 | 0.64 | -0.38 | 0.19 | -0.40 |
| 2018 | 0.23 | 0.87 | 0.08 | 0.87 | 0.08 | 1.09 | 0.57 |
| 2019 | -0.20 | 0.20 | -0.61 | 0.20 | -0.61 | -0.01 | -0.49 |
| 2020 | 0.28 | -0.05 | -0.45 | -0.05 | -0.45 | -0.00 | -0.28 |
| 2021 | -0.44 | -1.14 | -1.63 | -1.14 | -1.63 | -1.38 | -1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.26

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.29% against -0.37%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -0.40% (Sharpe -0.50; positive = its names lagged the market); long share -3%. Raw: long 7.88%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | 0.05% | 0.04 | 0.33 |
| mid | 70% | -0.26% | -0.27 | 0.34 |
| high | 44% | -0.16% | -0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | 12.5% | 2274 |
| NFLX@2004-01-02 | NFLX | 0.038% | -10.4% | 2517 |
| APA@2004-01-02 | APA | -0.033% | 9.0% | 2496 |
| AMHC@2004-01-02 | TVTY | 0.033% | -8.9% | 2427 |
| WRLD@2004-01-02 | WRLD | 0.033% | -8.9% | 2273 |
| CENX@2004-01-02 | CENX | 0.031% | -8.5% | 1944 |
| SAM@2004-01-02 | SAM | 0.030% | -8.0% | 2429 |
| STMP@2004-01-02 |  | 0.029% | -7.9% | 2384 |
| OMI@2004-01-02 | OMI | 0.029% | -7.7% | 2367 |
| LNG@2004-01-02 | LNG | 0.028% | -7.7% | 2428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00158 | 168.1% | 0.2663% | -7.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2219% | 6.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2180% | 5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1702% | -4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1576% | 4.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00100 | 145.0% | -0.1451% | 3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1371% | 3.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1361% | 3.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00104 | 130.4% | -0.1358% | 3.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00119 | 112.4% | 0.1338% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.03 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **60,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
