# r2_fl73_surprisal_warning_score__breadth

FL73 breadth: minus the number of distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 10% / -35% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.33 |
| residual Sharpe after momentum and reversal | 0.41 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.22 |
| rank IC x 100 | 0.10 | 0.17 |
| IC t-stat | 1.87 | 2.70 |
| P&L t-stat, gross, unsmoothed | 1.39 | 0.98 |
| Sharpe, gross, best-net half-life | 0.47 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.41** | 0.07 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.47 | 0.41 | 0.07 | -0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | 0.11 | 0.07 | -0.08 | -0.05 | 0.30 | 0.04 | 0.15 | 0.09 | -0.11 | -0.17 | -0.15 | -0.21 | 0.10 | 0.14 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.47 | -0.15% | 0.34% | 2.7% |
| 2 | -0.19 | 0.39 | -0.18% | 0.30% | 2.4% |
| 5 | -0.22 | 0.34 | -0.21% | 0.28% | 2.3% |
| 10 | -0.24 | 0.31 | -0.23% | 0.27% | 2.2% |
| 20 | -0.24 | 0.29 | -0.23% | 0.27% | 2.1% |
| 40 | -0.23 | 0.28 | -0.23% | 0.26% | 2.1% |
| 60 | -0.21 | 0.28 | -0.22% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.08 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.07 | 0.08 | 0.07 | 0.07 | 0.08 | 0.08 | 0.09 | 0.09 | 0.08 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.71 | 0.02 | 0.71 | 0.02 | 0.71 | 0.02 |
| 2013 | -0.13 | -0.51 | -1.26 | -0.51 | -1.26 | -0.51 | -1.26 |
| 2014 | -0.11 | 0.04 | -0.63 | 0.04 | -0.63 | 0.04 | -0.63 |
| 2015 | 0.09 | 0.57 | -0.06 | 0.57 | -0.06 | 0.57 | -0.06 |
| 2016 | 0.00 | -0.47 | -1.15 | -0.47 | -1.15 | -0.47 | -1.15 |
| 2017 | 0.17 | 1.24 | 0.60 | 1.24 | 0.60 | 1.24 | 0.60 |
| 2018 | 0.27 | 0.39 | -0.24 | 0.39 | -0.24 | 0.39 | -0.24 |
| 2019 | 0.12 | 0.62 | 0.05 | 0.62 | 0.05 | 0.62 | 0.05 |
| 2020 | 0.40 | 1.13 | 0.59 | 1.13 | 0.59 | 1.13 | 0.59 |
| 2021 | 0.19 | 0.47 | -0.10 | 0.47 | -0.10 | 0.47 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -95% of the gross P&L (10% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.30% against 0.44%).
- Against the market: long side 0.26% a year (Sharpe 0.55), short side 0.13% (Sharpe 0.21; positive = its names lagged the market); long share 67%. Raw: long 8.14%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | 0.58% | 0.92 | 0.33 |
| mid | -28% | -0.12% | -0.21 | 0.33 |
| high | -4% | -0.02% | -0.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.032% | -7.4% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.027% | 6.2% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.026% | -6.0% | 944 |
| ADPT@2014-06-25 | ADPT | 0.026% | 5.9% | 442 |
| AMHC@2004-01-02 | TVTY | -0.025% | -5.8% | 2517 |
| RCII@2004-01-02 | RCII | -0.025% | -5.7% | 2517 |
| MDV@2006-03-15 |  | -0.024% | -5.5% | 1196 |
| BCEI@2011-12-15 |  | -0.024% | -5.5% | 1590 |
| MU@2004-01-02 | MU | -0.024% | -5.4% | 2517 |
| PI@2016-07-21 | PI | -0.024% | -5.4% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1499% | 3.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00053 | 281.1% | 0.1490% | 3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1477% | -3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00091 | 146.0% | -0.1329% | -3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00066 | 199.7% | 0.1317% | 3.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00074 | 140.1% | 0.1042% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00059 | 168.1% | 0.0995% | 2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00054 | 172.2% | 0.0929% | 2.1% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00123 | -73.9% | 0.0912% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00061 | 145.0% | 0.0880% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | -0.07 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **62,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
