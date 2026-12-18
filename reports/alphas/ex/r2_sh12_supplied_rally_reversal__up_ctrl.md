# r2_sh12_supplied_rally_reversal__up_ctrl

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; Control: -up alone (w = 3; the rally reversal with no short flow, 0 where RR_3 <= 0, z transform), on the same names as the main.

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.92 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 14% / -5% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 14.7% |
| cost-model cost a year | 4.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 0.95% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.71 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.69 |
| residual Sharpe after momentum and reversal | 0.45 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.73 |
| rank IC x 100 | 0.17 | 0.29 |
| IC t-stat | 1.28 | 1.47 |
| P&L t-stat, gross, unsmoothed | 2.13 | 1.99 |
| Sharpe, gross, best-net half-life | 0.68 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.88 | **0.45** | -0.04 | 0.84 | 0.84 |
| unsmoothed (h0) | 0.86 | 0.39 | -0.01 | 0.73 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.31 | -0.16 | -0.05 | 0.07 | 0.09 | -0.45 | -0.48 | -0.10 | -0.34 | 0.23 | 0.30 | 0.26 | 0.23 | -0.13 | 0.60 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.23 | 0.86 | -7.26% | 9.82% | 78.0% |
| 2 | -0.78 | 0.88 | -2.68% | 5.42% | 43.0% |
| 5 | -0.29 | 0.87 | -0.96% | 3.62% | 28.7% |
| 10 | -0.01 | 0.86 | -0.02% | 2.60% | 20.6% |
| 20 | 0.05 | 0.68 | 0.17% | 1.86% | 14.7% |
| 40 | -0.00 | 0.45 | -0.01% | 1.33% | 10.6% |
| 60 | -0.06 | 0.32 | -0.21% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.08 | 0.05 | -0.07 | 0.12 | 0.11 | -0.04 | -0.10 | 0.02 | 0.07 | 0.22 | 0.08 | 0.03 | 0.00 | 0.08 | 0.09 | 0.12 | 0.05 | -0.09 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.09 | 2.10 | -1.31 | 3.24 | -3.21 | 2.27 | 1.32 |
| 2013 | 0.18 | 1.37 | -2.62 | 1.36 | -5.97 | 0.13 | -1.01 |
| 2014 | -0.26 | 0.39 | -2.35 | -0.37 | -5.53 | 0.42 | -0.45 |
| 2015 | 0.48 | 0.89 | -1.31 | 1.47 | -2.81 | 0.01 | -0.73 |
| 2016 | -0.45 | 0.06 | -2.36 | 0.41 | -4.07 | 1.31 | 0.48 |
| 2017 | 0.56 | 0.83 | -1.91 | 0.68 | -4.65 | 0.38 | -0.49 |
| 2018 | 0.20 | 1.41 | -1.40 | 1.52 | -3.41 | 0.03 | -0.80 |
| 2019 | -0.46 | 0.02 | -2.39 | -0.68 | -5.35 | 1.78 | 0.99 |
| 2020 | 0.54 | 1.77 | 1.03 | 1.96 | 0.58 | 0.59 | 0.29 |
| 2021 | -0.22 | 0.62 | -0.60 | 0.03 | -2.27 | 0.77 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.88

- Top 1% of name-days: 10% of the gross P&L (14% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.09% against 3.00%).
- Against the market: long side 1.25% a year (Sharpe 0.98), short side 1.74% (Sharpe 0.72; positive = its names lagged the market); long share 42%. Raw: long 9.13%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.70% | 0.54 | 0.33 |
| mid | 45% | 1.35% | 0.99 | 0.34 |
| high | 32% | 0.95% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.044% | -1.5% | 2279 |
| CWEI@2004-01-02 |  | -0.041% | -1.4% | 1336 |
| SGMS@2004-01-02 | SGMS | -0.036% | -1.2% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.034% | 1.1% | 1589 |
| TSLA@2010-06-29 | TSLA | -0.033% | -1.1% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.033% | -1.1% | 542 |
| AMC@2013-12-18 | AMC | -0.030% | -1.0% | 1485 |
| AMBA@2012-10-10 | AMBA | -0.028% | -0.9% | 2075 |
| WVE@2015-11-11 | WVE | 0.027% | 0.9% | 629 |
| FRO@2004-01-02 | FRO | 0.027% | 0.9% | 917 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00227 | 134.8% | -0.3057% | -1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00322 | 85.8% | -0.2766% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00258 | 95.2% | -0.2452% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00211 | 112.4% | -0.2367% | -0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00230 | -84.5% | 0.1941% | 0.6% | yes |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00319 | -60.0% | 0.1912% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00130 | 140.1% | 0.1823% | 0.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00260 | 67.9% | -0.1766% | -0.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00190 | 92.7% | -0.1763% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00171 | 95.1% | -0.1628% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: -15% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.89% against 2.81%).
- Against the market: long side 1.01% a year (Sharpe 0.88), short side 1.80% (Sharpe 0.71; positive = its names lagged the market); long share 36%. Raw: long 8.89%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.98% | 0.78 | 0.33 |
| mid | 37% | 1.05% | 0.76 | 0.34 |
| high | 28% | 0.78% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -2.4% | 2279 |
| ESPR@2013-06-26 | ESPR | -0.035% | -1.2% | 1759 |
| SGMS@2004-01-02 | SGMS | -0.034% | -1.2% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.033% | 1.2% | 1589 |
| VRX@2004-01-02 | BHC | 0.032% | 1.1% | 2517 |
| QUAD@2010-07-06 | QUAD | -0.031% | -1.1% | 1972 |
| CLF@2004-01-02 | CLF | -0.030% | -1.1% | 2211 |
| AMC@2013-12-18 | AMC | -0.030% | -1.1% | 1485 |
| CSTM@2013-05-23 | CSTM | 0.030% | 1.1% | 1693 |
| HZNP@2011-07-28 | HZNP | 0.029% | 1.0% | 2007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00205 | 134.8% | -0.2769% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00259 | 95.2% | -0.2466% | -0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00213 | 95.1% | -0.2026% | -0.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00232 | 85.3% | -0.1982% | -0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00200 | 92.7% | -0.1858% | -0.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00206 | 85.8% | -0.1768% | -0.6% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00332 | -51.9% | 0.1719% | 0.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00226 | 71.6% | -0.1615% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00057 | 281.1% | -0.1605% | -0.6% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00256 | 62.1% | -0.1591% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.17 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **33,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
