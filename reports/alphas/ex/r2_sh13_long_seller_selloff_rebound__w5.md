# r2_sh13_long_seller_selloff_rebound__w5

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 5 sessions (catalogue window).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 198% / 19% / 4% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.18 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.98 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 9.9% |
| cost-model cost a year | 3.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.35% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.78 |
| residual Sharpe after momentum and reversal | 0.40 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.84 |
| rank IC x 100 | -0.14 | 0.09 |
| IC t-stat | -1.18 | 0.72 |
| P&L t-stat, gross, unsmoothed | 2.21 | 2.01 |
| Sharpe, gross, best-net half-life | 0.66 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.40** | 0.02 | 0.62 | 0.76 |
| unsmoothed (h0) | 0.89 | 0.40 | 0.02 | 0.62 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.26 | 0.01 | -0.10 | 0.05 | 0.25 | -0.32 | -0.51 | -0.08 | -0.16 | 0.16 | 0.25 | 0.18 | 0.20 | -0.03 | 0.46 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | 0.89 | -5.27% | 7.39% | 58.6% |
| 2 | -0.82 | 0.79 | -2.00% | 3.69% | 29.3% |
| 5 | -0.35 | 0.79 | -0.81% | 2.37% | 18.8% |
| 10 | -0.10 | 0.78 | -0.21% | 1.68% | 13.4% |
| 20 | -0.01 | 0.66 | -0.02% | 1.25% | 9.9% |
| 40 | -0.02 | 0.50 | -0.05% | 0.97% | 7.7% |
| 60 | -0.06 | 0.39 | -0.16% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.11 | -0.08 | -0.11 | -0.02 | 0.10 | -0.01 | -0.00 | 0.01 | -0.01 | -0.00 | -0.05 | 0.15 | 0.04 | -0.07 | -0.07 | -0.17 | -0.23 | -0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 2.25 | -2.52 | 2.25 | -2.52 | 2.02 | 1.06 |
| 2013 | 0.04 | 3.50 | -1.75 | 3.50 | -1.75 | 0.36 | -0.90 |
| 2014 | -0.36 | 0.21 | -3.28 | 0.21 | -3.28 | 0.06 | -0.72 |
| 2015 | -0.10 | 0.06 | -3.59 | 0.06 | -3.59 | -1.24 | -1.90 |
| 2016 | -0.04 | 0.26 | -3.88 | 0.26 | -3.88 | 1.64 | 0.75 |
| 2017 | -0.36 | 1.99 | -2.79 | 1.99 | -2.79 | 0.99 | -0.06 |
| 2018 | -0.25 | 1.34 | -2.93 | 1.34 | -2.93 | 0.10 | -0.83 |
| 2019 | -0.24 | -0.71 | -5.02 | -0.71 | -5.02 | 2.15 | 1.22 |
| 2020 | -0.09 | 1.73 | 0.40 | 1.73 | 0.40 | 0.76 | 0.42 |
| 2021 | -0.20 | -0.12 | -2.51 | -0.12 | -2.51 | 1.04 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 198% of the gross P&L (19% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.48% against 2.37%).
- Against the market: long side 2.18% a year (Sharpe 0.79), short side 0.19% (Sharpe 0.19; positive = its names lagged the market); long share 92%. Raw: long 10.06%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.11% | 0.10 | 0.33 |
| mid | 51% | 1.22% | 0.94 | 0.34 |
| high | 44% | 1.04% | 0.83 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVEw@2009-11-17 | CVE | -0.044% | -1.9% | 2302 |
| PCR@2004-01-02 | TPC | 0.044% | 1.9% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.042% | 1.8% | 1730 |
| MXWL@2004-01-02 | MXWL | -0.042% | -1.8% | 901 |
| TCK@2006-06-29 | TECK | 0.042% | 1.8% | 2424 |
| EQT@2004-01-02 | EQT | 0.041% | 1.7% | 2517 |
| MAT@2004-01-02 | MAT | 0.039% | 1.6% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.038% | -1.6% | 578 |
| SPWRA@2008-09-30 | SPWR | 0.038% | 1.6% | 2321 |
| IMPV@2011-11-09 |  | -0.036% | -1.5% | 1554 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00360 | 77.5% | 0.2793% | 1.2% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00310 | 85.2% | 0.2641% | 1.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00285 | 87.0% | 0.2479% | 1.0% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00359 | -62.2% | -0.2234% | -0.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00359 | -61.9% | -0.2222% | -0.9% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00368 | 59.8% | 0.2201% | 0.9% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00322 | 66.0% | 0.2125% | 0.9% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00284 | 73.1% | 0.2080% | 0.9% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00393 | 52.9% | 0.2079% | 0.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00312 | 65.2% | 0.2035% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.05 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **41,498**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
