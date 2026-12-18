# r2_sh13_long_seller_selloff_rebound__1530

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30 form: dn = max(-industry-relative return from the close of t-1 to 15:30 of t / sigma (through t-1), 0); A = a of d = t-1 (the latest FINRA file).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.86 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 137% / 15% / -5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.98 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.67 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 11.9% |
| cost-model cost a year | 4.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.23% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.52 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.58 | 0.29 |
| residual Sharpe after momentum and reversal | 0.30 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.60 |
| rank IC x 100 | 0.11 | 0.28 |
| IC t-stat | 0.85 | 2.28 |
| P&L t-stat, gross, unsmoothed | 1.79 | 0.99 |
| Sharpe, gross, best-net half-life | 0.32 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.44 |
| best-net half-life | 40 | 40 |
| style R² | 0.54 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.76 | **0.30** | 0.01 | 0.45 | 0.46 |
| unsmoothed (h0) | 0.58 | 0.30 | 0.02 | 0.28 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | 0.18 | -0.10 | 0.02 | 0.29 | -0.36 | -0.54 | -0.16 | -0.19 | 0.14 | 0.26 | 0.10 | 0.16 | -0.01 | 0.54 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.11 | 0.58 | -14.32% | 15.70% | 124.6% |
| 2 | -1.98 | 0.76 | -4.86% | 6.48% | 51.4% |
| 5 | -1.11 | 0.73 | -2.48% | 3.87% | 30.7% |
| 10 | -0.70 | 0.67 | -1.49% | 2.69% | 21.3% |
| 20 | -0.50 | 0.52 | -1.07% | 1.95% | 15.5% |
| 40 | -0.45 | 0.32 | -1.02% | 1.50% | 11.9% |
| 60 | -0.47 | 0.19 | -1.11% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.04 | -0.18 | -0.25 | -0.28 | -0.05 | 0.14 | 0.00 | -0.15 | -0.10 | 0.11 | 0.02 | -0.01 | -0.01 | -0.05 | 0.18 | 0.06 | 0.11 | -0.12 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.75 | -4.01 | -0.90 | -10.14 | 1.03 | -0.04 |
| 2013 | 0.03 | 1.51 | -4.26 | 0.59 | -9.70 | 0.26 | -1.11 |
| 2014 | 0.05 | -0.32 | -3.86 | -0.80 | -8.57 | -0.82 | -1.68 |
| 2015 | 0.99 | 0.72 | -2.69 | 1.24 | -5.67 | -2.01 | -2.62 |
| 2016 | 0.73 | 2.03 | -1.87 | 2.70 | -3.89 | 1.74 | 0.84 |
| 2017 | -0.15 | 1.94 | -2.72 | 1.69 | -6.58 | 0.93 | -0.31 |
| 2018 | -0.32 | 2.51 | -1.97 | 2.18 | -5.93 | 0.69 | -0.34 |
| 2019 | -0.53 | -1.45 | -5.21 | -1.10 | -8.60 | 1.11 | -0.04 |
| 2020 | 0.78 | 1.17 | -0.09 | 0.35 | -2.34 | 1.14 | 0.71 |
| 2021 | -0.45 | 0.42 | -1.79 | 0.56 | -4.52 | 0.12 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.76

- Top 1% of name-days: 137% of the gross P&L (15% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.99% against 1.87%).
- Against the market: long side 1.16% a year (Sharpe 0.55), short side 0.72% (Sharpe 0.92; positive = its names lagged the market); long share 62%. Raw: long 9.03%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.01 | 0.33 |
| mid | 54% | 1.02% | 0.89 | 0.34 |
| high | 45% | 0.85% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVI@2004-01-02 | VVI | -0.044% | -2.4% | 2517 |
| CVEw@2009-11-17 | CVE | -0.038% | -2.0% | 2307 |
| MPET@2004-01-02 | TELL | -0.037% | -2.0% | 522 |
| ASPS@2009-08-10 | ASPS | -0.036% | -1.9% | 2189 |
| IPOA@2017-09-29 | SPCE | -0.034% | -1.8% | 545 |
| GES@2004-01-02 | GES | 0.033% | 1.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.031% | 1.7% | 1951 |
| OSG@2004-01-02 | OSG | -0.030% | -1.6% | 210 |
| HP@2004-01-02 | HP | 0.030% | 1.6% | 2517 |
| FNV@2011-09-08 | FNV | 0.028% | 1.5% | 2347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00554 | -54.0% | -0.2992% | -1.6% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00413 | -58.4% | -0.2413% | -1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00194 | 124.5% | 0.2413% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00142 | 168.1% | 0.2392% | 1.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00434 | 52.9% | 0.2297% | 1.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00285 | 77.5% | 0.2211% | 1.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00230 | 86.9% | 0.1998% | 1.1% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00324 | 60.8% | 0.1971% | 1.1% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00311 | -62.2% | -0.1931% | -1.0% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00345 | 53.7% | 0.1853% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 144% of the gross P&L (21% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.74% against 1.63%).
- Against the market: long side 0.86% a year (Sharpe 0.31), short side 0.76% (Sharpe 0.76; positive = its names lagged the market); long share 53%. Raw: long 8.75%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.19% | 0.15 | 0.33 |
| mid | 50% | 0.81% | 0.60 | 0.34 |
| high | 38% | 0.62% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.056% | 3.5% | 2517 |
| BAS@2005-12-09 | BAS | -0.051% | -3.1% | 1383 |
| ESPR@2013-06-26 | ESPR | 0.050% | 3.1% | 1762 |
| ASPS@2009-08-10 | ASPS | -0.050% | -3.1% | 2153 |
| TCK@2006-06-29 | TECK | 0.048% | 3.0% | 2434 |
| KRA@2009-12-17 | KRA | -0.047% | -2.9% | 2516 |
| MPET@2004-01-02 | TELL | -0.044% | -2.7% | 522 |
| KPTI@2013-11-06 | KPTI | -0.044% | -2.7% | 1678 |
| PBYI@2012-10-19 | PBYI | 0.043% | 2.7% | 1951 |
| NKTR@2004-01-02 | NKTR | 0.042% | 2.6% | 2514 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00373 | 108.0% | 0.4031% | 2.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00359 | 99.8% | 0.3585% | 2.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00245 | 124.5% | 0.3045% | 1.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00379 | 74.1% | 0.2813% | 1.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00480 | 57.0% | 0.2738% | 1.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00428 | 62.9% | 0.2695% | 1.7% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | 0.00446 | -56.4% | -0.2514% | -1.5% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00369 | -68.0% | -0.2508% | -1.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00285 | 86.9% | 0.2480% | 1.5% |  |
| 2013-06-04 | ET@2012-03-22 | ET | 0.00453 | 52.4% | 0.2374% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.10 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **42,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
