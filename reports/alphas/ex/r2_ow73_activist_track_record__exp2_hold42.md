# r2_ow73_activist_track_record__exp2_hold42

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; n >= 2, v, HOLD 42.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1247% / 54% / 165% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 10.7% |
| cost-model cost a year | 10.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.43% / 0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.05 |
| residual Sharpe after momentum and reversal | 0.06 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.05 |
| rank IC x 100 | 0.32 | -0.06 |
| IC t-stat | 1.52 | -0.43 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.16 |
| Sharpe, gross, best-net half-life | 0.03 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.09 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.06** | -0.14 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.03 | 0.06 | -0.14 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.12 | 0.06 | 0.01 | -0.01 | -0.09 | -0.03 | -0.05 | 0.05 | 0.06 | 0.04 | 0.08 | 0.03 | -0.08 | 0.03 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.03 | -1.32% | 1.35% | 10.7% |
| 2 | -0.30 | -0.14 | -2.38% | 1.01% | 8.0% |
| 5 | -0.36 | -0.22 | -2.71% | 0.83% | 6.6% |
| 10 | -0.35 | -0.20 | -2.31% | 0.70% | 5.6% |
| 20 | -0.29 | -0.15 | -1.68% | 0.57% | 4.6% |
| 40 | -0.37 | -0.22 | -1.81% | 0.47% | 3.7% |
| 60 | -0.46 | -0.30 | -2.01% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.24 | 0.16 | 0.17 | 0.17 | 0.24 | 0.35 | 0.40 | 0.47 | 0.46 | 0.43 | 0.40 | 0.41 | 0.45 | 0.41 | 0.42 | 0.43 | 0.41 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.30 | 0.14 | 0.30 | 0.14 | 0.30 | 0.14 |
| 2013 | 1.18 | -1.06 | -1.32 | -1.06 | -1.32 | -1.06 | -1.32 |
| 2014 | 0.07 | 0.17 | -0.08 | 0.17 | -0.08 | 0.17 | -0.08 |
| 2015 | -0.53 | 0.71 | 0.38 | 0.71 | 0.38 | 0.71 | 0.38 |
| 2016 | -0.55 | 0.81 | 0.65 | 0.81 | 0.65 | 0.81 | 0.65 |
| 2017 | -0.07 | 1.23 | 0.91 | 1.23 | 0.91 | 1.23 | 0.91 |
| 2018 | -0.15 | 1.09 | 0.80 | 1.09 | 0.80 | 1.09 | 0.80 |
| 2019 | 1.59 | 0.57 | 0.37 | 0.57 | 0.37 | 0.57 | 0.37 |
| 2020 | -0.45 | -2.15 | -2.27 | -2.15 | -2.27 | -2.15 | -2.27 |
| 2021 | 2.07 | 0.66 | 0.43 | 0.66 | 0.43 | 0.66 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: 1247% of the gross P&L (54% of the absolute contributions); top 10 names: 165%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.38% against 0.28%).
- Against the market: long side -0.43% a year (Sharpe -0.05), short side 0.66% (Sharpe 0.22; positive = its names lagged the market); long share -178%. Raw: long 7.77%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -108% | -0.30% | -0.07 | 0.28 |
| mid | -74% | -0.21% | -0.03 | 0.36 |
| high | 282% | 0.79% | 0.21 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SWIR@2004-01-02 | SWIR | 1.111% | 395.7% | 1861 |
| AOL@2009-12-10 |  | 0.689% | 245.4% | 876 |
| DGIT@2004-01-02 |  | -0.687% | -244.8% | 540 |
| PDX@2004-01-02 | MD | -0.560% | -199.5% | 2488 |
| CLDR@2017-04-28 |  | 0.528% | 188.1% | 857 |
| EVH@2015-06-05 | EVH | -0.521% | -185.4% | 1274 |
| PRSP@2018-06-01 |  | -0.505% | -179.9% | 488 |
| CRZO@2004-01-02 |  | -0.470% | -167.5% | 1999 |
| DK@2006-05-04 | DK | 0.440% | 156.6% | 2488 |
| FMI@2013-09-25 |  | 0.438% | 156.0% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.17766 | 43.3% | 7.6967% | 274.4% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.20175 | 24.4% | 4.9152% | 175.3% |  |
| 2020-06-08 | SWIR@2004-01-02 | SWIR | 0.31453 | 11.0% | 3.4617% | 123.4% |  |
| 2014-07-28 | FDO@2004-01-02 | FDO | 0.13821 | 24.9% | 3.4360% | 122.5% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.07204 | -45.5% | -3.2769% | -116.8% |  |
| 2019-05-23 | CRZO@2004-01-02 | CRZO | 0.32258 | -9.7% | -3.1445% | -112.1% |  |
| 2016-05-09 | DEPO@2004-01-02 | DEPO | 0.19641 | 15.1% | 2.9632% | 105.7% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | 0.10453 | -28.2% | -2.9450% | -105.0% |  |
| 2019-05-08 | CRZO@2004-01-02 | CRZO | 0.32084 | 8.5% | 2.7385% | 97.6% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.08863 | -29.7% | -2.6339% | -93.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.40 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **65,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
