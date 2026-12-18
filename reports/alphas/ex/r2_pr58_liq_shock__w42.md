# r2_pr58_liq_shock__w42

LIQU with a 42-session current window against the 12 blocks before it.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.57 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.49 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.47 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.68% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.42 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.41 | 0.32 |
| residual Sharpe after momentum and reversal | 0.57 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.41 |
| rank IC x 100 | 0.54 | 0.68 |
| IC t-stat | 3.47 | 3.54 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.05 |
| Sharpe, gross, best-net half-life | 0.50 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.27 |
| best-net half-life | 60 | 20 |
| style R² | 0.84 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.53 | **0.57** | 0.67 | -0.06 | 0.82 |
| unsmoothed (h0) | 0.41 | 0.37 | 0.62 | -0.10 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.18 | 0.24 | 0.01 | -0.05 | 0.12 | 0.85 | 0.00 | 0.40 | 0.18 | -0.38 | -0.40 | -0.34 | -0.33 | 0.32 | 0.84 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.41 | -0.26% | 1.36% | 10.8% |
| 2 | 0.16 | 0.46 | 0.53% | 0.71% | 5.7% |
| 5 | 0.25 | 0.50 | 0.83% | 0.56% | 4.4% |
| 10 | 0.31 | 0.53 | 1.04% | 0.48% | 3.8% |
| 20 | 0.33 | 0.53 | 1.16% | 0.41% | 3.3% |
| 40 | 0.33 | 0.50 | 1.21% | 0.37% | 2.9% |
| 60 | 0.34 | 0.50 | 1.27% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.54 | 0.55 | 0.57 | 0.57 | 0.59 | 0.59 | 0.59 | 0.59 | 0.60 | 0.60 | 0.61 | 0.62 | 0.63 | 0.65 | 0.65 | 0.66 | 0.66 | 0.66 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | -0.04 | -0.33 | -0.24 | -0.86 | 0.23 | 0.01 |
| 2013 | 0.28 | 0.47 | 0.04 | 0.15 | -0.91 | 0.89 | 0.61 |
| 2014 | 0.63 | 0.56 | 0.12 | 0.96 | -0.06 | 0.67 | 0.36 |
| 2015 | 1.36 | 1.44 | 1.24 | 1.32 | 0.88 | 1.41 | 1.26 |
| 2016 | -0.36 | -1.37 | -1.61 | -1.36 | -1.91 | -1.51 | -1.68 |
| 2017 | 0.45 | 1.29 | 0.96 | 1.05 | 0.25 | 1.39 | 1.16 |
| 2018 | 0.53 | 1.08 | 0.80 | 0.88 | 0.19 | 0.47 | 0.28 |
| 2019 | -0.06 | -0.48 | -0.67 | -0.57 | -0.98 | -0.08 | -0.22 |
| 2020 | 1.13 | 0.91 | 0.79 | 0.73 | 0.48 | 0.94 | 0.84 |
| 2021 | 1.00 | 1.87 | 1.59 | 1.76 | 1.07 | 1.03 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.53

- Top 1% of name-days: -11% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.64% against 1.76%).
- Against the market: long side 1.11% a year (Sharpe 0.58), short side 0.70% (Sharpe 0.44; positive = its names lagged the market); long share 62%. Raw: long 8.94%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.38% | -0.24 | 0.35 |
| mid | 57% | 1.00% | 0.65 | 0.34 |
| high | 65% | 1.15% | 0.96 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.055% | 3.1% | 565 |
| PENN@2004-01-02 | PENN | 0.044% | 2.5% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.040% | 2.3% | 903 |
| TSLA@2010-06-29 | TSLA | 0.040% | 2.3% | 2517 |
| GME@2004-01-02 | GME | 0.039% | 2.2% | 2285 |
| AXSM@2015-11-19 | AXSM | 0.034% | 1.9% | 695 |
| TGTX@2013-05-30 | TGTX | 0.034% | 1.9% | 1579 |
| TDOC@2015-07-01 | TDOC | 0.031% | 1.7% | 1342 |
| IMMU@2004-01-02 |  | 0.030% | 1.7% | 926 |
| MAXR@2017-10-10 | MAXR | 0.029% | 1.7% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00150 | 199.7% | 0.2990% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00156 | 151.2% | 0.2351% | 1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00128 | 140.1% | 0.1788% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00092 | 193.5% | 0.1772% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00126 | 130.0% | -0.1642% | -0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00228 | 68.6% | 0.1563% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00152 | 95.2% | 0.1449% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00077 | 168.1% | -0.1302% | -0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00074 | 172.2% | 0.1269% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00096 | 120.1% | -0.1157% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -41% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.25% against 1.35%).
- Against the market: long side 0.81% a year (Sharpe 0.45), short side 0.56% (Sharpe 0.36; positive = its names lagged the market); long share 59%. Raw: long 8.66%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.29% | -0.18 | 0.35 |
| mid | 52% | 0.70% | 0.48 | 0.34 |
| high | 69% | 0.93% | 0.82 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.049% | 3.6% | 565 |
| GME@2004-01-02 | GME | 0.039% | 2.9% | 2285 |
| PENN@2004-01-02 | PENN | 0.035% | 2.6% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.033% | 2.5% | 903 |
| TSLA@2010-06-29 | TSLA | 0.033% | 2.5% | 2517 |
| IMMU@2004-01-02 |  | 0.033% | 2.4% | 926 |
| TGTX@2013-05-30 | TGTX | 0.031% | 2.3% | 1579 |
| MAXR@2017-10-10 | MAXR | 0.029% | 2.1% | 756 |
| ENPH@2012-03-30 | ENPH | 0.026% | 2.0% | 989 |
| AXSM@2015-11-19 | AXSM | 0.026% | 2.0% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00133 | 199.7% | 0.2656% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00146 | 151.2% | 0.2208% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1729% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00117 | 140.1% | 0.1646% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1562% | 1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00215 | 68.6% | 0.1478% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1456% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00107 | 130.0% | -0.1388% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1310% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00124 | 95.2% | 0.1183% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.46 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **36,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
