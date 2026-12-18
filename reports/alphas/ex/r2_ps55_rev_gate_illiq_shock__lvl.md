# r2_ps55_rev_gate_illiq_shock__lvl

-Z_3 (1 + R(S_63) + R(-av_5)): the spread level in place of the shock.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.93 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 17.5% |
| cost-model cost a year | 6.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 0.93% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.80 |
| residual Sharpe after momentum and reversal | 0.61 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.83 |
| rank IC x 100 | 0.15 | 0.28 |
| IC t-stat | 0.96 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.40 | 2.29 |
| Sharpe, gross, best-net half-life | 0.58 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.61** | -0.02 | 0.78 | 0.75 |
| unsmoothed (h0) | 0.97 | 0.61 | -0.02 | 0.78 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.02 | -0.11 | 0.06 | 0.24 | -0.45 | -0.53 | -0.14 | -0.33 | 0.22 | 0.32 | 0.22 | 0.22 | -0.08 | 0.63 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.93 | 0.97 | -6.51% | 9.55% | 75.8% |
| 2 | -0.67 | 0.93 | -2.50% | 5.74% | 45.5% |
| 5 | -0.25 | 0.85 | -0.97% | 4.04% | 32.0% |
| 10 | -0.03 | 0.78 | -0.13% | 3.00% | 23.8% |
| 20 | -0.01 | 0.58 | -0.03% | 2.21% | 17.5% |
| 40 | -0.11 | 0.31 | -0.49% | 1.65% | 13.1% |
| 60 | -0.19 | 0.16 | -0.91% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.05 | -0.07 | -0.15 | -0.08 | 0.03 | -0.16 | -0.20 | -0.15 | 0.04 | 0.20 | 0.05 | -0.09 | -0.13 | -0.08 | 0.01 | 0.01 | 0.07 | -0.13 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 3.95 | -2.08 | 3.95 | -2.08 | 2.19 | 1.32 |
| 2013 | 0.37 | 2.36 | -4.79 | 2.36 | -4.79 | 0.19 | -0.92 |
| 2014 | -0.11 | -0.28 | -4.77 | -0.28 | -4.77 | -0.68 | -1.38 |
| 2015 | 0.26 | 0.85 | -3.09 | 0.85 | -3.09 | -1.01 | -1.58 |
| 2016 | -0.45 | 0.03 | -4.09 | 0.03 | -4.09 | 1.19 | 0.37 |
| 2017 | 0.29 | 1.09 | -3.99 | 1.09 | -3.99 | 0.71 | -0.21 |
| 2018 | 0.34 | 1.74 | -2.96 | 1.74 | -2.96 | -0.05 | -0.90 |
| 2019 | -0.70 | -0.95 | -5.36 | -0.95 | -5.36 | 1.91 | 1.08 |
| 2020 | 0.81 | 2.28 | 0.98 | 2.28 | 0.98 | 0.95 | 0.67 |
| 2021 | -0.16 | 0.11 | -2.12 | 0.11 | -2.12 | 1.01 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.28% against 3.29%).
- Against the market: long side 1.86% a year (Sharpe 0.90), short side 1.43% (Sharpe 0.87; positive = its names lagged the market); long share 56%. Raw: long 9.74%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.11% | 0.83 | 0.35 |
| mid | 41% | 1.34% | 0.93 | 0.34 |
| high | 25% | 0.83% | 0.63 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -1.7% | 2285 |
| AVII@2004-01-02 | SRPT | -0.036% | -1.1% | 2327 |
| SLCA@2012-02-01 | SLCA | 0.035% | 1.1% | 1740 |
| XONE@2013-02-07 |  | -0.032% | -1.0% | 1185 |
| PBYI@2012-10-19 | PBYI | 0.029% | 0.9% | 1951 |
| GCO@2004-01-02 | GCO | 0.029% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.029% | 0.9% | 2054 |
| VRX@2004-01-02 | BHC | 0.028% | 0.9% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.027% | 0.8% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.027% | -0.8% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00097 | 295.4% | 0.2859% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00089 | 230.9% | -0.2060% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1889% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00117 | 134.8% | -0.1574% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1571% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00165 | 95.2% | -0.1567% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1545% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00077 | 193.5% | 0.1484% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1419% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00078 | 168.1% | 0.1310% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.19 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **56,968**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
