# r2_ow73_activist_track_record__exp2_hold21

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; n >= 2, v, HOLD 21.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 170% / 54% / -79% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 11.0% |
| cost-model cost a year | 9.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.88% / 0.92% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.32 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.36 | 0.30 |
| residual Sharpe after momentum and reversal | 0.47 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.34 |
| rank IC x 100 | 0.55 | 0.15 |
| IC t-stat | 2.32 | 1.02 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.98 |
| Sharpe, gross, best-net half-life | 0.33 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.18 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.47** | -0.09 | -0.25 | 0.01 |
| unsmoothed (h0) | 0.36 | 0.47 | -0.09 | -0.25 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | -0.14 | 0.09 | -0.00 | -0.03 | -0.05 | 0.09 | -0.03 | 0.07 | 0.04 | -0.01 | 0.05 | 0.02 | -0.05 | 0.03 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.36 | 1.01% | 1.82% | 14.5% |
| 2 | 0.14 | 0.33 | 1.15% | 1.39% | 11.0% |
| 5 | -0.01 | 0.17 | -0.08% | 1.15% | 9.1% |
| 10 | -0.15 | 0.00 | -1.12% | 0.90% | 7.1% |
| 20 | -0.12 | 0.04 | -0.69% | 0.66% | 5.3% |
| 40 | -0.21 | -0.05 | -1.02% | 0.51% | 4.1% |
| 60 | -0.29 | -0.13 | -1.26% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.33 | 0.32 | 0.34 | 0.31 | 0.18 | 0.18 | 0.18 | 0.30 | 0.33 | 0.26 | 0.30 | 0.33 | 0.36 | 0.47 | 0.43 | 0.39 | 0.34 | 0.27 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | -0.76 | -0.98 | -0.76 | -0.98 | -0.65 | -0.86 |
| 2013 | 0.63 | -0.33 | -0.68 | -0.33 | -0.68 | -1.06 | -1.33 |
| 2014 | 0.22 | -0.04 | -0.32 | -0.04 | -0.32 | -0.14 | -0.36 |
| 2015 | 1.29 | 0.57 | 0.19 | 0.57 | 0.19 | 0.89 | 0.61 |
| 2016 | 0.03 | 0.79 | 0.62 | 0.79 | 0.62 | 0.95 | 0.81 |
| 2017 | -0.11 | 2.36 | 2.06 | 2.36 | 2.06 | 2.31 | 2.08 |
| 2018 | -0.71 | 1.03 | 0.71 | 1.03 | 0.71 | 1.48 | 1.20 |
| 2019 | 1.74 | 1.13 | 0.89 | 1.13 | 0.89 | 1.65 | 1.47 |
| 2020 | 0.37 | -1.47 | -1.62 | -1.47 | -1.62 | -2.09 | -2.21 |
| 2021 | 2.22 | 1.31 | 1.08 | 1.31 | 1.08 | 1.30 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 170% of the gross P&L (54% of the absolute contributions); top 10 names: -79%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 3.24% against 3.05%).
- Against the market: long side 1.14% a year (Sharpe 0.13), short side 1.93% (Sharpe 0.54; positive = its names lagged the market); long share 37%. Raw: long 6.22%, short -3.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.99% | 0.40 | 0.24 |
| mid | -8% | -0.24% | -0.04 | 0.30 |
| high | 43% | 1.31% | 0.31 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.784% | -58.5% | 2161 |
| GDI@2004-01-02 |  | 0.743% | 24.3% | 352 |
| IDTI@2004-01-02 | IDTI | -0.669% | -21.9% | 1648 |
| HAWK@2013-04-19 |  | 0.650% | 21.3% | 953 |
| PRSP@2018-06-01 |  | -0.647% | -21.2% | 384 |
| NCR@2004-01-02 | NCR | -0.615% | -20.1% | 2161 |
| DGIT@2004-01-02 |  | -0.588% | -19.3% | 489 |
| BLOX@2012-04-20 |  | 0.551% | 18.0% | 817 |
| CRZO@2004-01-02 |  | -0.472% | -15.5% | 1799 |
| AMHC@2004-01-02 | TVTY | 0.429% | 14.0% | 2161 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 26.7% |  |
| 2020-03-12 | PDX@2004-01-02 | MD | 0.34786 | -13.3% | -4.6249% | -15.2% |  |
| 2012-07-27 | GDI@2004-01-02 | GDI | 0.45036 | 10.1% | 4.5606% | 15.0% |  |
| 2020-03-09 | PDX@2004-01-02 | MD | 0.33885 | -10.9% | -3.6993% | -12.1% |  |
| 2014-10-08 | HAWK@2013-04-19 | HAWK | 0.28118 | 12.0% | 3.3656% | 11.0% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | 0.16327 | 19.9% | 3.2544% | 10.7% |  |
| 2012-05-01 | IDTI@2004-01-02 | IDTI | 0.34124 | -9.5% | -3.2487% | -10.7% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.18581 | 17.3% | 3.2108% | 10.5% |  |
| 2019-05-23 | CRZO@2004-01-02 | CRZO | 0.32258 | -9.7% | -3.1445% | -10.3% |  |
| 2016-05-09 | DEPO@2004-01-02 | DEPO | 0.19641 | 15.1% | 2.9632% | 9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.54 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **65,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
