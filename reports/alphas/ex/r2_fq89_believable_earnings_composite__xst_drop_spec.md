# r2_fq89_believable_earnings_composite__xst_drop_spec

__xst without serial special items: CBOP / A_lag, cash backing and -loss frequency, at least 2 present.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 2.56 |
| IC t-stat (Newey-West, 10 lags) | 7.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 7.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.79% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.24 |
| residual Sharpe after momentum and reversal | 0.94 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.38 |
| rank IC x 100 | 0.65 | 0.95 |
| IC t-stat | 7.33 | 5.64 |
| P&L t-stat, gross, unsmoothed | 2.55 | 0.69 |
| Sharpe, gross, best-net half-life | 0.91 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.07 |
| best-net half-life | 0 | 0 |
| style R² | 0.32 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.94** | 0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.91 | 0.94 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.38 | 0.04 | 0.06 | -0.23 | 0.00 | 0.08 | -0.06 | 0.16 | 0.10 | -0.07 | 0.41 | 0.01 | -0.12 | 0.32 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.54 | 0.91 | 0.92% | 0.38% | 3.0% |
| 2 | 0.48 | 0.81 | 0.81% | 0.31% | 2.5% |
| 5 | 0.43 | 0.75 | 0.74% | 0.29% | 2.3% |
| 10 | 0.40 | 0.71 | 0.67% | 0.28% | 2.2% |
| 20 | 0.39 | 0.71 | 0.65% | 0.27% | 2.1% |
| 40 | 0.43 | 0.74 | 0.70% | 0.26% | 2.1% |
| 60 | 0.47 | 0.78 | 0.75% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.63 | 0.61 | 0.60 | 0.59 | 0.59 | 0.59 | 0.58 | 0.58 | 0.58 | 0.57 | 0.57 | 0.56 | 0.56 | 0.56 | 0.57 | 0.57 | 0.56 | 0.56 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | -0.04 | -0.50 | -0.04 | -0.50 | -0.04 | -0.50 |
| 2013 | 0.20 | -0.81 | -1.32 | -0.81 | -1.32 | -0.81 | -1.32 |
| 2014 | 0.98 | 0.73 | 0.25 | 0.73 | 0.25 | 0.73 | 0.25 |
| 2015 | 0.75 | 2.54 | 2.10 | 2.54 | 2.10 | 2.54 | 2.10 |
| 2016 | 0.59 | 2.28 | 1.82 | 2.28 | 1.82 | 2.28 | 1.82 |
| 2017 | 0.75 | 0.15 | -0.31 | 0.15 | -0.31 | 0.15 | -0.31 |
| 2018 | 1.05 | 2.33 | 1.90 | 2.33 | 1.90 | 2.33 | 1.90 |
| 2019 | 0.19 | -0.56 | -1.00 | -0.56 | -1.00 | -0.56 | -1.00 |
| 2020 | -0.15 | -1.07 | -1.37 | -1.07 | -1.37 | -1.07 | -1.37 |
| 2021 | 1.62 | 3.23 | 2.98 | 3.23 | 2.98 | 3.23 | 2.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: -20% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.76% against 1.55%).
- Against the market: long side 0.74% a year (Sharpe 0.62), short side 0.79% (Sharpe 0.58; positive = its names lagged the market); long share 48%. Raw: long 8.61%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.80% | 0.93 | 0.31 |
| mid | 27% | 0.42% | 0.46 | 0.34 |
| high | 22% | 0.33% | 0.40 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.065% | 4.2% | 2465 |
| TSLA@2010-06-29 | TSLA | -0.064% | -4.2% | 2456 |
| CD@2004-01-02 | CAR | 0.063% | 4.1% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.054% | 3.5% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.048% | -3.1% | 2517 |
| MANH@2004-01-02 | MANH | 0.047% | 3.1% | 2480 |
| GME@2004-01-02 | GME | -0.042% | -2.7% | 2285 |
| EXAS@2004-01-02 | EXAS | -0.042% | -2.7% | 2469 |
| UBNT@2011-10-14 | UI | 0.042% | 2.7% | 2307 |
| MPWR@2004-11-19 | MPWR | 0.042% | 2.7% | 2468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00128 | 171.6% | -0.2197% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00093 | 172.2% | -0.1603% | -1.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00148 | 108.3% | 0.1602% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1524% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00095 | 145.0% | -0.1372% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00048 | 281.1% | 0.1339% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1302% | -0.8% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00186 | -69.2% | -0.1287% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00116 | 110.5% | -0.1278% | -0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00125 | 99.8% | 0.1251% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.54 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **90,155**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
