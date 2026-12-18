# r2_ow73_activist_track_record__drift_hold21

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; drift record, HOLD 21.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.08 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 246% / 53% / -50% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.01 |
| residual Sharpe after momentum and reversal | 0.08 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.12 |
| rank IC x 100 | 0.11 | -0.23 |
| IC t-stat | 0.49 | -1.55 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.02 |
| Sharpe, gross, best-net half-life | 0.15 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.08** | 0.11 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.04 | 0.09 | 0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | 0.02 | -0.01 | 0.02 | 0.03 | 0.11 | -0.05 | 0.01 | 0.04 | -0.03 | 0.01 | -0.04 | -0.01 | -0.01 | 0.03 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.12 | -1.07% | 1.84% | 14.6% |
| 2 | -0.15 | 0.05 | -1.23% | 1.43% | 11.4% |
| 5 | -0.07 | 0.10 | -0.61% | 1.19% | 9.5% |
| 10 | -0.08 | 0.08 | -0.62% | 0.95% | 7.5% |
| 20 | -0.05 | 0.10 | -0.32% | 0.71% | 5.7% |
| 40 | -0.02 | 0.14 | -0.09% | 0.56% | 4.4% |
| 60 | -0.01 | 0.15 | -0.04% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.21 | 0.29 | 0.16 | 0.12 | 0.08 | 0.23 | 0.32 | 0.23 | 0.13 | 0.07 | 0.00 | -0.04 | 0.12 | 0.24 | 0.15 | 0.02 | -0.08 | -0.14 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.28 | 0.13 | -2.12 | -2.35 | 0.28 | 0.13 |
| 2013 | -0.72 | -1.09 | -1.25 | 1.24 | 0.87 | -1.09 | -1.25 |
| 2014 | 0.23 | 0.14 | -0.06 | -0.88 | -1.17 | 0.14 | -0.06 |
| 2015 | 0.47 | -0.34 | -0.55 | 0.21 | -0.17 | -0.34 | -0.55 |
| 2016 | -0.14 | 1.14 | 0.97 | 0.78 | 0.62 | 1.14 | 0.97 |
| 2017 | -0.07 | -0.13 | -0.28 | 0.53 | 0.25 | -0.13 | -0.28 |
| 2018 | -0.08 | 0.15 | -0.02 | -0.05 | -0.40 | 0.15 | -0.02 |
| 2019 | 1.11 | -0.44 | -0.60 | -0.03 | -0.27 | -0.44 | -0.60 |
| 2020 | -0.34 | 0.65 | 0.53 | 1.55 | 1.39 | 0.65 | 0.53 |
| 2021 | 0.93 | 0.77 | 0.61 | -0.54 | -0.76 | 0.77 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: 246% of the gross P&L (53% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.65% against 0.71%).
- Against the market: long side 0.68% a year (Sharpe 0.17), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.51%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.12% | 0.04 | 0.29 |
| mid | 141% | 1.00% | 0.26 | 0.37 |
| high | -59% | -0.42% | -0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REZI@2018-10-29 | REZI | 0.607% | 85.6% | 103 |
| NFLX@2004-01-02 | NFLX | -0.450% | -63.5% | 2517 |
| SWIR@2004-01-02 | SWIR | 0.376% | 53.1% | 1887 |
| AOL@2009-12-10 |  | 0.375% | 53.0% | 879 |
| FMI@2013-09-25 |  | -0.368% | -51.9% | 862 |
| OXY@2004-01-02 | OXY | -0.338% | -47.7% | 2517 |
| CLDR@2017-04-28 |  | -0.303% | -42.7% | 883 |
| BETR@2015-08-05 |  | 0.291% | 41.1% | 356 |
| CSTR@2004-01-02 |  | -0.288% | -40.7% | 1196 |
| CBB@2004-01-02 |  | -0.259% | -36.6% | 902 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.03662 | 71.6% | 2.6206% | 37.0% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.05813 | 43.3% | 2.5183% | 35.6% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.04638 | -45.5% | -2.1097% | -29.8% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.07149 | -28.2% | 2.0143% | 28.5% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.05744 | 32.8% | 1.8850% | 26.6% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.03802 | 42.2% | -1.6051% | -22.7% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.05387 | -29.7% | -1.6008% | -22.6% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.04096 | -37.6% | -1.5397% | -21.8% |  |
| 2020-03-12 | GDOT@2010-07-22 | GDOT | 0.05767 | -25.6% | -1.4751% | -20.8% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.04186 | 33.7% | -1.4105% | -19.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 263% of the gross P&L (54% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.78% against 0.98%).
- Against the market: long side 1.09% a year (Sharpe 0.16), short side -0.07% (Sharpe -0.01; positive = its names lagged the market); long share 106%. Raw: long 7.35%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.82% | 0.16 | 0.24 |
| mid | 14% | 0.13% | 0.02 | 0.30 |
| high | 3% | 0.03% | 0.01 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GDI@2004-01-02 |  | -0.750% | -76.4% | 352 |
| IDTI@2004-01-02 | IDTI | -0.652% | -66.4% | 1648 |
| HAWK@2013-04-19 |  | -0.650% | -66.2% | 953 |
| PRSP@2018-06-01 |  | 0.640% | 65.2% | 380 |
| DGIT@2004-01-02 |  | 0.561% | 57.2% | 489 |
| BLOX@2012-04-20 |  | 0.547% | 55.8% | 817 |
| NCR@2004-01-02 | NCR | 0.540% | 55.0% | 2157 |
| CRZO@2004-01-02 |  | -0.486% | -49.5% | 1799 |
| FSCT@2017-10-27 |  | -0.409% | -41.7% | 355 |
| CZR@2012-02-08 | CZR | 0.409% | 41.7% | 1615 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 83.1% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | -0.25980 | 19.9% | -5.1785% | -52.8% |  |
| 2012-07-27 | GDI@2004-01-02 | GDI | -0.45036 | 10.1% | -4.5606% | -46.5% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | -0.24503 | -15.7% | 3.8490% | 39.3% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.21466 | 17.3% | -3.7093% | -37.8% |  |
| 2014-10-08 | HAWK@2013-04-19 | HAWK | -0.28118 | 12.0% | -3.3656% | -34.3% |  |
| 2012-05-01 | IDTI@2004-01-02 | IDTI | 0.34124 | -9.5% | -3.2487% | -33.1% |  |
| 2019-05-23 | CRZO@2004-01-02 | CRZO | 0.32258 | -9.7% | -3.1445% | -32.1% |  |
| 2016-05-09 | DEPO@2004-01-02 | DEPO | 0.19641 | 15.1% | 2.9632% | 30.2% |  |
| 2014-09-17 | RAX@2008-08-08 | RAX | 0.16113 | -17.7% | -2.8466% | -29.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.08 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **66,033**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
