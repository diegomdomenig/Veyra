# r2_pr37_max_on_vs_id__w63_k10

As the main one, 10 largest in a 63-session window (slower reputation).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 12% / -14% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.52% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.37 |
| residual Sharpe after momentum and reversal | 0.11 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.39 |
| rank IC x 100 | 0.21 | 0.14 |
| IC t-stat | 1.65 | 0.95 |
| P&L t-stat, gross, unsmoothed | 1.27 | 1.13 |
| Sharpe, gross, best-net half-life | 0.36 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.03 |
| best-net half-life | 2 | 2 |
| style R² | 0.43 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.11** | -0.16 | 0.45 | 0.43 |
| unsmoothed (h0) | 0.46 | 0.11 | -0.16 | 0.45 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.22 | -0.10 | -0.09 | 0.07 | 0.20 | -0.29 | -0.46 | -0.02 | -0.22 | 0.15 | 0.24 | 0.26 | 0.22 | 0.00 | 0.43 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.46 | -0.78% | 1.82% | 14.4% |
| 2 | -0.10 | 0.36 | -0.25% | 0.93% | 7.4% |
| 5 | -0.12 | 0.26 | -0.31% | 0.69% | 5.4% |
| 10 | -0.19 | 0.15 | -0.45% | 0.57% | 4.5% |
| 20 | -0.30 | -0.01 | -0.76% | 0.48% | 3.8% |
| 40 | -0.46 | -0.20 | -1.21% | 0.42% | 3.3% |
| 60 | -0.55 | -0.32 | -1.52% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.18 | 0.18 | 0.14 | 0.14 | 0.14 | 0.11 | 0.09 | 0.06 | 0.03 | 0.03 | 0.01 | -0.00 | -0.02 | -0.01 | 0.00 | 0.01 | -0.01 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 1.39 | 0.12 | 1.39 | 0.12 | 1.07 | 0.37 |
| 2013 | 0.11 | -1.09 | -2.59 | -1.09 | -2.59 | -0.90 | -1.73 |
| 2014 | 0.21 | -0.29 | -1.32 | -0.29 | -1.32 | -0.08 | -0.67 |
| 2015 | -0.08 | -0.05 | -1.15 | -0.05 | -1.15 | -0.04 | -0.67 |
| 2016 | 0.63 | 1.04 | 0.02 | 1.04 | 0.02 | 1.33 | 0.74 |
| 2017 | 0.22 | -0.17 | -1.36 | -0.17 | -1.36 | -0.24 | -0.92 |
| 2018 | -0.32 | -0.85 | -1.96 | -0.85 | -1.96 | -1.22 | -1.85 |
| 2019 | 0.16 | 0.54 | -0.56 | 0.54 | -0.56 | 0.60 | -0.02 |
| 2020 | 0.34 | 1.10 | 0.74 | 1.10 | 0.74 | 0.72 | 0.49 |
| 2021 | 0.32 | 1.47 | 0.66 | 1.47 | 0.66 | 1.36 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 7% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.42% against 1.29%).
- Against the market: long side 0.64% a year (Sharpe 0.47), short side 0.68% (Sharpe 0.44; positive = its names lagged the market); long share 48%. Raw: long 8.48%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.39% | 0.39 | 0.34 |
| mid | 56% | 0.72% | 0.62 | 0.34 |
| high | 14% | 0.18% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.035% | -2.7% | 1491 |
| AVII@2004-01-02 | SRPT | -0.034% | -2.7% | 2328 |
| LXU@2004-01-02 | LXU | -0.033% | -2.6% | 1592 |
| SRNE@2013-10-25 | SRNE | 0.033% | 2.6% | 885 |
| LRN@2007-12-13 | LRN | 0.030% | 2.3% | 2517 |
| WTW@2004-01-02 | WW | -0.029% | -2.2% | 2411 |
| UNFI@2004-01-02 | UNFI | -0.029% | -2.2% | 2517 |
| MNK@2013-07-01 | MNK | -0.028% | -2.2% | 1302 |
| SGMS@2004-01-02 | SGMS | -0.027% | -2.1% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.026% | -2.0% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00124 | 199.7% | -0.2472% | -1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00184 | 95.2% | -0.1752% | -1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00117 | 140.1% | -0.1639% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1439% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00110 | 121.7% | 0.1342% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00088 | 151.2% | 0.1335% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1245% | 1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00169 | 68.6% | -0.1161% | -0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00091 | 120.1% | -0.1088% | -0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00099 | 99.8% | 0.0992% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.23 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **18,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
