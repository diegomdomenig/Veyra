# r2_sh12_supplied_rally_reversal__xrev

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 3, raw also residual (cross-sectional OLS among members, inputs winsorised) on up, RR_5 / sigma and RR_21 / sigma: the shorting part beyond reversal.

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 19% / 4% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.69 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -2.03 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.70 |
| residual Sharpe after momentum and reversal | 0.83 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.68 |
| rank IC x 100 | 0.14 | 0.12 |
| IC t-stat | 2.11 | 1.74 |
| P&L t-stat, gross, unsmoothed | 2.15 | 2.17 |
| Sharpe, gross, best-net half-life | 0.08 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.57 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.83** | -0.01 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.72 | 0.83 | -0.01 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.18 | 0.01 | -0.01 | 0.04 | 0.05 | -0.06 | -0.01 | -0.22 | 0.17 | 0.04 | 0.03 | -0.01 | 0.06 | -0.02 | 0.13 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.69 | 0.72 | -11.51% | 12.34% | 97.9% |
| 2 | -4.20 | 0.13 | -5.45% | 5.37% | 42.7% |
| 5 | -2.70 | -0.00 | -3.34% | 3.08% | 24.4% |
| 10 | -1.85 | 0.01 | -2.27% | 2.04% | 16.2% |
| 20 | -1.32 | 0.01 | -1.68% | 1.44% | 11.4% |
| 40 | -0.95 | 0.06 | -1.27% | 1.10% | 8.7% |
| 60 | -0.79 | 0.08 | -1.11% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.07 | -0.02 | 0.02 | 0.00 | -0.01 | -0.01 | -0.06 | -0.02 | -0.04 | 0.05 | 0.10 | 0.21 | 0.25 | 0.18 | 0.16 | 0.17 | 0.23 | 0.11 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -1.73 | -12.52 | -1.73 | -12.52 | -0.64 | -1.73 |
| 2013 | 0.12 | 0.46 | -10.37 | 0.46 | -10.37 | 0.89 | -0.24 |
| 2014 | 0.34 | 2.53 | -8.62 | 2.53 | -8.62 | 1.02 | 0.04 |
| 2015 | 0.33 | 2.25 | -6.84 | 2.25 | -6.84 | -0.70 | -1.59 |
| 2016 | 0.56 | 1.87 | -6.60 | 1.87 | -6.60 | -0.13 | -1.10 |
| 2017 | 0.03 | 1.84 | -8.54 | 1.84 | -8.54 | -0.78 | -1.88 |
| 2018 | 0.23 | 0.53 | -8.38 | 0.53 | -8.38 | 0.04 | -0.90 |
| 2019 | -0.15 | -1.88 | -10.18 | -1.88 | -10.18 | -1.30 | -2.21 |
| 2020 | 0.25 | 1.25 | -4.32 | 1.25 | -4.32 | 0.75 | 0.11 |
| 2021 | -0.05 | 0.30 | -6.47 | 0.30 | -6.47 | 0.92 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 126% of the gross P&L (19% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.03% against 1.08%).
- Against the market: long side -0.45% a year (Sharpe -0.21), short side 1.54% (Sharpe 0.78; positive = its names lagged the market); long share -42%. Raw: long 7.43%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.10% | 0.10 | 0.33 |
| mid | 58% | 0.63% | 0.67 | 0.34 |
| high | 32% | 0.35% | 0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.086% | 8.0% | 2243 |
| MGNX@2013-10-10 | MGNX | -0.049% | -4.5% | 1721 |
| AGIO@2013-07-24 | AGIO | 0.046% | 4.3% | 1847 |
| KPTI@2013-11-06 | KPTI | -0.042% | -3.9% | 1636 |
| PRTA@2012-12-21 | PRTA | 0.039% | 3.6% | 1890 |
| AMC@2013-12-18 | AMC | -0.039% | -3.6% | 1449 |
| SKX@2004-01-02 | SKX | 0.039% | 3.6% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.038% | -3.5% | 1850 |
| LEAP@2005-06-29 |  | 0.038% | 3.5% | 554 |
| CTRN@2005-05-18 | CTRN | -0.038% | -3.5% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00243 | 134.8% | 0.3271% | 3.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00294 | 85.3% | 0.2511% | 2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00260 | 92.7% | 0.2408% | 2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00249 | 95.2% | -0.2375% | -2.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00275 | 83.9% | 0.2307% | 2.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00274 | 81.1% | 0.2221% | 2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00185 | 112.4% | 0.2081% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1983% | -1.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00314 | -60.0% | 0.1884% | 1.7% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00332 | 53.2% | -0.1766% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.25 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **34,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
