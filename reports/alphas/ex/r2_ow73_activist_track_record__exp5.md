# r2_ow73_activist_track_record__exp5

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; experience only: v if n >= 5 (b).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.10 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.14 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -460% / 54% / -291% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -1.82% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -1.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | 0.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.17 | -0.07 |
| residual Sharpe after momentum and reversal | -0.10 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | 0.00 |
| rank IC x 100 | -0.13 | -0.32 |
| IC t-stat | -0.66 | -1.98 |
| P&L t-stat, gross, unsmoothed | -0.55 | -0.24 |
| Sharpe, gross, best-net half-life | -0.14 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.08 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.14 | **-0.10** | -0.21 | 0.01 | 0.02 |
| unsmoothed (h0) | -0.17 | -0.11 | -0.21 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.12 | 0.05 | 0.00 | 0.01 | -0.14 | -0.02 | -0.06 | 0.03 | 0.07 | 0.10 | 0.11 | 0.09 | -0.08 | 0.04 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.17 | -2.18% | 0.76% | 6.1% |
| 2 | -0.27 | -0.14 | -1.82% | 0.62% | 4.9% |
| 5 | -0.31 | -0.18 | -1.98% | 0.55% | 4.4% |
| 10 | -0.37 | -0.25 | -2.30% | 0.50% | 4.0% |
| 20 | -0.47 | -0.35 | -2.79% | 0.46% | 3.7% |
| 40 | -0.54 | -0.42 | -2.96% | 0.42% | 3.3% |
| 60 | -0.55 | -0.43 | -2.85% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.15 | -0.17 | -0.14 | -0.14 | -0.19 | -0.18 | -0.15 | -0.11 | -0.10 | -0.11 | -0.12 | -0.13 | -0.13 | -0.14 | -0.11 | -0.12 | -0.10 | -0.10 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.83 | 0.72 | 0.96 | 0.84 | 0.83 | 0.72 |
| 2013 | 0.29 | 0.42 | 0.27 | 0.39 | 0.22 | 0.42 | 0.27 |
| 2014 | -0.30 | -1.08 | -1.23 | -1.23 | -1.43 | -1.08 | -1.23 |
| 2015 | -0.47 | -0.26 | -0.45 | -0.10 | -0.32 | -0.26 | -0.45 |
| 2016 | -0.04 | -0.17 | -0.29 | -0.31 | -0.44 | -0.17 | -0.29 |
| 2017 | -0.55 | 1.33 | 1.18 | 1.57 | 1.40 | 1.33 | 1.18 |
| 2018 | -1.32 | -0.64 | -0.84 | -0.83 | -1.08 | -0.64 | -0.84 |
| 2019 | 1.00 | 1.17 | 1.04 | 1.05 | 0.90 | 1.17 | 1.04 |
| 2020 | -1.08 | -1.76 | -1.87 | -1.88 | -2.00 | -1.76 | -1.87 |
| 2021 | 1.03 | -0.63 | -0.74 | -0.82 | -0.94 | -0.63 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.14

- Top 1% of name-days: -460% of the gross P&L (54% of the absolute contributions); top 10 names: -291%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.90% against -0.95%).
- Against the market: long side 0.33% a year (Sharpe 0.05), short side -1.17% (Sharpe -0.48; positive = its names lagged the market); long share -39%. Raw: long 8.20%, short -9.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 137% | -1.30% | -0.35 | 0.25 |
| mid | -249% | 2.37% | 0.42 | 0.37 |
| high | 213% | -2.02% | -0.47 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GDI@2004-01-02 |  | 1.119% | -117.9% | 397 |
| NFLX@2004-01-02 | NFLX | 0.715% | -75.3% | 2516 |
| LNG@2004-01-02 | LNG | -0.666% | 70.1% | 2516 |
| CLDR@2017-04-28 |  | 0.617% | -65.0% | 882 |
| EHTH@2006-10-13 | EHTH | -0.616% | 64.8% | 1823 |
| HUN@2005-02-11 | HUN | 0.564% | -59.4% | 2516 |
| CSTR@2004-01-02 |  | 0.505% | -53.2% | 1196 |
| EVH@2015-06-05 | EVH | 0.501% | -52.7% | 1299 |
| GDOT@2010-07-22 | GDOT | 0.429% | -45.2% | 2516 |
| MTW@2004-01-02 | MTW | -0.402% | 42.3% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-27 | GDI@2004-01-02 | GDI | 0.43095 | 10.1% | 4.3641% | -46.0% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | 0.18473 | 20.5% | 3.7959% | -40.0% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.09430 | -34.7% | -3.2703% | 34.5% |  |
| 2014-07-28 | FDO@2004-01-02 | FDO | 0.12995 | 24.9% | 3.2305% | -34.1% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.09164 | 32.8% | 3.0072% | -31.7% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | 0.06559 | 42.2% | 2.7692% | -29.2% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.08990 | -29.7% | -2.6718% | 28.2% |  |
| 2012-07-20 | GDI@2004-01-02 | GDI | 0.32601 | 7.7% | 2.5063% | -26.4% |  |
| 2020-03-12 | GDOT@2010-07-22 | GDOT | 0.09449 | -25.6% | -2.4170% | 25.5% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | 0.07144 | 33.7% | 2.4072% | -25.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: -353% of the gross P&L (55% of the absolute contributions); top 10 names: -129%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -1.11% against -1.16%).
- Against the market: long side -0.04% a year (Sharpe -0.01), short side -1.01% (Sharpe -0.40; positive = its names lagged the market); long share 4%. Raw: long 7.62%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | -1.53% | -0.42 | 0.25 |
| mid | -171% | 1.99% | 0.35 | 0.37 |
| high | 140% | -1.62% | -0.37 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GDI@2004-01-02 |  | 1.245% | -107.1% | 397 |
| EHTH@2006-10-13 | EHTH | -0.942% | 81.0% | 1819 |
| NFLX@2004-01-02 | NFLX | 0.699% | -60.2% | 2512 |
| LNG@2004-01-02 | LNG | -0.698% | 60.0% | 2512 |
| CLDR@2017-04-28 |  | 0.601% | -51.7% | 878 |
| HUN@2005-02-11 | HUN | 0.542% | -46.6% | 2512 |
| EVH@2015-06-05 | EVH | 0.473% | -40.6% | 1295 |
| CSTR@2004-01-02 |  | 0.452% | -38.9% | 1196 |
| MTW@2004-01-02 | MTW | -0.444% | 38.2% | 2407 |
| TEN@2004-01-02 | TEN | -0.431% | 37.1% | 2176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-27 | GDI@2004-01-02 | GDI | 0.45036 | 10.1% | 4.5606% | -39.3% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | 0.18487 | 20.5% | 3.7986% | -32.7% |  |
| 2012-07-20 | GDI@2004-01-02 | GDI | 0.48349 | 7.7% | 3.7169% | -32.0% |  |
| 2014-07-28 | FDO@2004-01-02 | FDO | 0.13011 | 24.9% | 3.2346% | -27.9% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.09056 | -34.7% | -3.1406% | 27.0% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | 0.06591 | 42.2% | 2.7828% | -24.0% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.08983 | -29.7% | -2.6696% | 23.0% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.08026 | 32.8% | 2.6337% | -22.7% |  |
| 2020-03-12 | GDOT@2010-07-22 | GDOT | 0.09763 | -25.6% | -2.4973% | 21.5% |  |
| 2021-08-26 | EHTH@2006-10-13 | EHTH | 0.27768 | -8.8% | -2.4495% | 21.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.11 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **64,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
