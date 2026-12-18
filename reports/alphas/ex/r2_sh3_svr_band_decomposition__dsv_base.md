# r2_sh3_svr_band_decomposition__dsv_base

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; base band on dsv (E168 of dsv ⟂ K).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.44 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.70 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 11% / -13% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.69 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.65 | 0.68 |
| residual Sharpe after momentum and reversal | 0.44 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.74 |
| rank IC x 100 | 0.05 | 0.13 |
| IC t-stat | 0.64 | 1.54 |
| P&L t-stat, gross, unsmoothed | 1.94 | 2.05 |
| Sharpe, gross, best-net half-life | 0.67 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.41 |
| best-net half-life | 10 | 10 |
| style R² | 0.29 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.67 | **0.44** | 0.06 | 0.11 | 0.09 |
| unsmoothed (h0) | 0.65 | 0.45 | 0.06 | 0.09 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.03 | -0.15 | -0.01 | 0.11 | -0.22 | 0.16 | -0.35 | 0.16 | 0.09 | -0.09 | 0.09 | 0.13 | 0.07 | 0.03 | 0.29 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.65 | 0.44% | 0.40% | 3.1% |
| 2 | 0.34 | 0.67 | 0.57% | 0.30% | 2.3% |
| 5 | 0.36 | 0.67 | 0.61% | 0.27% | 2.1% |
| 10 | 0.37 | 0.67 | 0.61% | 0.25% | 2.0% |
| 20 | 0.35 | 0.65 | 0.58% | 0.24% | 1.9% |
| 40 | 0.31 | 0.61 | 0.50% | 0.24% | 1.9% |
| 60 | 0.27 | 0.57 | 0.43% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.07 | 0.06 | 0.06 | 0.05 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.07 | 1.61 | 2.04 | 1.48 | 2.08 | 1.63 |
| 2013 | -0.02 | -0.28 | -0.75 | -0.20 | -0.78 | -0.31 | -0.77 |
| 2014 | 0.15 | 2.05 | 1.63 | 2.15 | 1.64 | 1.98 | 1.57 |
| 2015 | 0.02 | 1.40 | 0.94 | 1.41 | 0.86 | 1.39 | 0.95 |
| 2016 | 0.39 | 1.66 | 1.32 | 1.69 | 1.28 | 1.66 | 1.33 |
| 2017 | 0.07 | 2.02 | 1.61 | 2.15 | 1.62 | 1.94 | 1.54 |
| 2018 | -0.69 | -0.60 | -0.96 | -0.60 | -1.06 | -0.60 | -0.94 |
| 2019 | 0.15 | 1.89 | 1.50 | 1.91 | 1.43 | 1.86 | 1.48 |
| 2020 | -0.42 | -1.11 | -1.33 | -1.46 | -1.73 | -1.04 | -1.25 |
| 2021 | 0.52 | 0.98 | 0.76 | 0.96 | 0.69 | 0.97 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.67

- Top 1% of name-days: 5% of the gross P&L (11% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.15% against 1.13%).
- Against the market: long side 1.03% a year (Sharpe 0.98), short side 0.11% (Sharpe 0.11; positive = its names lagged the market); long share 90%. Raw: long 8.89%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 1.45% | 0.91 | 0.32 |
| mid | -29% | -0.32% | -0.25 | 0.34 |
| high | 0% | 0.00% | 0.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.051% | -4.5% | 2517 |
| WAL@2005-06-30 | WAL | 0.038% | 3.4% | 2411 |
| PRTA@2012-12-21 | PRTA | 0.038% | 3.4% | 1743 |
| TWP@2004-01-02 | TREX | -0.036% | -3.2% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.036% | -3.2% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.035% | -3.1% | 2517 |
| LOGI@2004-01-02 | LOGI | -0.033% | -2.9% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.033% | 2.9% | 2508 |
| W@2014-10-02 | W | -0.033% | -2.9% | 1406 |
| USNA@2004-01-02 | USNA | -0.031% | -2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 230.9% | 0.2200% | 1.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00112 | 112.2% | -0.1261% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00112 | 112.4% | -0.1258% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00102 | 121.7% | -0.1242% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00098 | 120.1% | -0.1182% | -1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00094 | 124.5% | -0.1168% | -1.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00107 | 108.3% | -0.1154% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00065 | 172.2% | 0.1125% | 1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00102 | 106.0% | 0.1086% | 1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00094 | 114.4% | -0.1073% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: -0% of the gross P&L (11% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.12% against 1.08%).
- Against the market: long side 1.00% a year (Sharpe 0.95), short side 0.09% (Sharpe 0.09; positive = its names lagged the market); long share 92%. Raw: long 8.88%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | 1.42% | 0.88 | 0.32 |
| mid | -32% | -0.35% | -0.27 | 0.34 |
| high | 1% | 0.01% | 0.02 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.052% | -4.8% | 2517 |
| WAL@2005-06-30 | WAL | 0.038% | 3.5% | 2411 |
| PRTA@2012-12-21 | PRTA | 0.038% | 3.5% | 1743 |
| TWP@2004-01-02 | TREX | -0.036% | -3.3% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.035% | -3.2% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.035% | -3.2% | 2516 |
| LOGI@2004-01-02 | LOGI | -0.033% | -3.0% | 2517 |
| W@2014-10-02 | W | -0.032% | -3.0% | 1406 |
| CTRN@2005-05-18 | CTRN | 0.032% | 3.0% | 2498 |
| AMD@2004-01-02 | AMD | -0.031% | -2.9% | 1364 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2179% | 2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00114 | 112.2% | -0.1277% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00113 | 112.4% | -0.1269% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00101 | 121.7% | -0.1229% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00093 | 124.5% | -0.1159% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00096 | 120.1% | -0.1154% | -1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00106 | 108.3% | -0.1145% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00064 | 172.2% | 0.1110% | 1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00102 | 106.0% | 0.1084% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00063 | 171.6% | -0.1076% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.04 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **24,866**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
