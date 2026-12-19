# r2_sh76_constraint_x_disagreement__in_dis20

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); inside the fifth with the most disagreement only (DIS >= 0.3; gated): -xr(CI) (does the constraint sort high-disagreement stocks?).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.33 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -232% / 19% / -18% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.05 |
| residual Sharpe after momentum and reversal | 0.33 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.24 |
| rank IC x 100 | 0.16 | 0.31 |
| IC t-stat | 2.65 | 4.01 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.16 |
| Sharpe, gross, best-net half-life | 0.28 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.33** | -0.06 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.24 | -0.07 | 0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.02 | -0.39 | 0.01 | 0.10 | -0.53 | -0.11 | -0.04 | -0.02 | 0.14 | 0.09 | 0.16 | 0.26 | 0.15 | -0.20 | 0.42 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.27 | -1.29% | 1.91% | 15.1% |
| 2 | -0.30 | 0.19 | -0.92% | 1.27% | 10.1% |
| 5 | -0.28 | 0.13 | -0.84% | 0.98% | 7.8% |
| 10 | -0.21 | 0.14 | -0.61% | 0.77% | 6.1% |
| 20 | -0.10 | 0.19 | -0.30% | 0.59% | 4.7% |
| 40 | -0.00 | 0.26 | -0.01% | 0.47% | 3.7% |
| 60 | 0.03 | 0.28 | 0.09% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.16 | 0.13 | 0.15 | 0.14 | 0.15 | 0.16 | 0.16 | 0.17 | 0.20 | 0.16 | 0.16 | 0.17 | 0.16 | 0.14 | 0.13 | 0.13 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.52 | 0.23 | 1.57 | 0.67 | 0.52 | 0.23 |
| 2013 | 0.07 | -1.74 | -2.07 | -0.88 | -1.79 | -1.74 | -2.07 |
| 2014 | 0.20 | 2.84 | 2.53 | 1.32 | 0.40 | 2.84 | 2.53 |
| 2015 | 0.15 | 2.91 | 2.57 | 1.98 | 1.05 | 2.91 | 2.57 |
| 2016 | 0.08 | 1.41 | 1.13 | 0.87 | 0.09 | 1.41 | 1.13 |
| 2017 | 0.22 | -0.01 | -0.34 | 0.58 | -0.24 | -0.01 | -0.34 |
| 2018 | -0.25 | -1.79 | -2.11 | -1.23 | -2.08 | -1.79 | -2.11 |
| 2019 | 0.19 | 0.21 | -0.08 | 0.82 | 0.08 | 0.21 | -0.08 |
| 2020 | -0.10 | -2.13 | -2.32 | -1.54 | -1.98 | -2.13 | -2.32 |
| 2021 | 0.67 | 1.61 | 1.45 | 0.76 | 0.31 | 1.61 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -232% of the gross P&L (19% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.80% against 0.77%).
- Against the market: long side 0.90% a year (Sharpe 0.45), short side -0.14% (Sharpe -0.05; positive = its names lagged the market); long share 119%. Raw: long 8.75%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 265% | 2.04% | 0.89 | 0.28 |
| mid | -23% | -0.17% | -0.10 | 0.42 |
| high | -142% | -1.10% | -0.64 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADPT@2014-06-25 | ADPT | 0.113% | 14.7% | 442 |
| TSLA@2010-06-29 | TSLA | -0.104% | -13.4% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.097% | -12.5% | 1338 |
| GPRO@2014-06-26 | GPRO | 0.085% | 11.1% | 1244 |
| SGMS@2004-01-02 | SGMS | 0.078% | 10.1% | 2517 |
| ERI@2014-09-22 | CZR | -0.073% | -9.5% | 1135 |
| Z@2011-07-20 | Z | -0.072% | -9.4% | 2380 |
| CWH@2016-10-07 | CWH | -0.072% | -9.3% | 876 |
| X@2004-01-02 | X | -0.064% | -8.3% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.064% | 8.3% | 1705 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00395 | 140.1% | 0.5530% | 7.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00609 | 85.8% | -0.5225% | -6.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00295 | 171.6% | -0.5064% | -6.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00475 | 83.0% | 0.3942% | 5.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00551 | -68.0% | 0.3749% | 4.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00321 | 101.1% | 0.3248% | 4.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00317 | -92.8% | 0.2940% | 3.8% | yes |
| 2020-03-19 | CZR@2012-02-08 | CZR | -0.00612 | 42.6% | -0.2608% | -3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00129 | 199.7% | -0.2581% | -3.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00279 | 87.7% | -0.2449% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -142% of the gross P&L (12% of the absolute contributions); top 10 names: -79%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.61% against 0.87%).
- Against the market: long side 1.85% a year (Sharpe 0.76), short side -1.04% (Sharpe -0.32; positive = its names lagged the market); long share 230%. Raw: long 9.70%, short -8.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 340% | 2.95% | 1.21 | 0.25 |
| mid | -102% | -0.89% | -0.47 | 0.43 |
| high | -137% | -1.19% | -0.60 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | -0.120% | -13.8% | 511 |
| STRP@2013-08-01 |  | -0.114% | -13.1% | 296 |
| SGMS@2004-01-02 | SGMS | 0.097% | 11.1% | 988 |
| NVTA@2015-02-12 | NVTA | -0.093% | -10.7% | 431 |
| PENN@2004-01-02 | PENN | -0.080% | -9.2% | 1299 |
| SEDG@2015-03-26 | SEDG | -0.079% | -9.2% | 763 |
| CPE@2004-01-02 | CPE | -0.076% | -8.7% | 1210 |
| OIS@2004-01-02 | OIS | -0.075% | -8.6% | 1169 |
| AEOS@2004-01-02 | AEO | -0.074% | -8.5% | 1696 |
| X@2004-01-02 | X | -0.073% | -8.4% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00195 | 295.4% | 0.5766% | 6.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00440 | 130.4% | 0.5745% | 6.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00356 | 151.2% | -0.5389% | -6.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00622 | 83.0% | 0.5160% | 5.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00302 | 170.8% | 0.5158% | 5.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00291 | 171.6% | -0.4993% | -5.8% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00680 | 68.7% | 0.4672% | 5.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00541 | 85.8% | -0.4639% | -5.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00454 | 101.1% | 0.4594% | 5.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00259 | 172.2% | 0.4453% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.09 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **79,781**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
