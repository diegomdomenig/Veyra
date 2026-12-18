# r2_sh12_supplied_rally_reversal__1530_w3

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30 form with A = mean of a over d-2 .. d (3 files).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.36 / 1.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 21% / -11% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.78 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.88 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.89 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 1.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 1.10 |
| residual Sharpe after momentum and reversal | 1.06 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.27 |
| rank IC x 100 | 0.06 | 0.11 |
| IC t-stat | 0.78 | 1.75 |
| P&L t-stat, gross, unsmoothed | 3.38 | 3.31 |
| Sharpe, gross, best-net half-life | 0.33 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **1.06** | 0.03 | 0.05 | 0.02 |
| unsmoothed (h0) | 1.16 | 1.06 | 0.03 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.02 | 0.01 | 0.01 | -0.01 | 0.07 | -0.17 | -0.04 | 0.14 | -0.05 | -0.03 | 0.00 | -0.00 | 0.04 | 0.08 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.88 | 1.16 | -15.66% | 17.46% | 138.6% |
| 2 | -4.10 | 0.55 | -5.55% | 6.05% | 48.0% |
| 5 | -2.41 | 0.39 | -3.05% | 3.29% | 26.1% |
| 10 | -1.54 | 0.38 | -1.93% | 2.16% | 17.2% |
| 20 | -1.02 | 0.35 | -1.34% | 1.55% | 12.3% |
| 40 | -0.68 | 0.35 | -0.99% | 1.24% | 9.9% |
| 60 | -0.54 | 0.33 | -0.87% | 1.14% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.01 | 0.04 | -0.11 | -0.02 | -0.03 | -0.12 | -0.01 | -0.04 | -0.07 | 0.08 | -0.03 | 0.08 | 0.03 | 0.07 | 0.08 | 0.13 | 0.08 | 0.11 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 2.64 | -9.32 | 2.64 | -9.32 | 1.28 | 0.03 |
| 2013 | 0.50 | 3.44 | -9.34 | 3.44 | -9.34 | 0.46 | -0.74 |
| 2014 | 0.56 | 3.66 | -7.69 | 3.66 | -7.69 | 0.55 | -0.08 |
| 2015 | -0.03 | 1.49 | -10.99 | 1.49 | -10.99 | 0.09 | -1.02 |
| 2016 | 0.05 | 0.48 | -10.41 | 0.48 | -10.41 | 0.41 | -0.76 |
| 2017 | 0.09 | 1.31 | -11.12 | 1.31 | -11.12 | 0.06 | -1.10 |
| 2018 | -0.35 | 0.80 | -11.32 | 0.80 | -11.32 | 0.59 | -0.57 |
| 2019 | 0.06 | 0.48 | -10.47 | 0.48 | -10.47 | -0.65 | -1.69 |
| 2020 | 0.23 | -0.03 | -6.32 | -0.03 | -6.32 | -0.24 | -0.90 |
| 2021 | -0.60 | -0.28 | -7.99 | -0.28 | -7.99 | 0.82 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 58% of the gross P&L (21% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 2.24% against 2.05%).
- Against the market: long side 0.73% a year (Sharpe 0.35), short side 1.31% (Sharpe 0.61; positive = its names lagged the market); long share 36%. Raw: long 8.62%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.78% | 0.68 | 0.32 |
| mid | 52% | 1.06% | 0.97 | 0.34 |
| high | 10% | 0.21% | 0.23 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.067% | -3.3% | 564 |
| TLRY@2018-07-19 | TLRY | -0.061% | -3.0% | 588 |
| MGNX@2013-10-10 | MGNX | -0.056% | -2.8% | 1742 |
| ASPS@2009-08-10 | ASPS | -0.056% | -2.7% | 2169 |
| SAVE@2011-05-26 | SAVE | -0.053% | -2.6% | 2412 |
| UIS@2004-01-02 | UIS | 0.052% | 2.6% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.051% | 2.5% | 1913 |
| CONN@2004-01-02 | CONN | 0.050% | 2.4% | 1970 |
| AAVL@2014-07-31 | ADVM | -0.048% | -2.3% | 650 |
| LBIO@2015-02-26 | IOVA | -0.046% | -2.2% | 946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00236 | 230.9% | -0.5446% | -2.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00193 | 281.1% | -0.5427% | -2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00340 | 151.2% | -0.5140% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00263 | 134.8% | 0.3542% | 1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00371 | 95.2% | -0.3535% | -1.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00357 | 95.9% | -0.3429% | -1.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00343 | 96.0% | -0.3294% | -1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00352 | -89.9% | -0.3167% | -1.5% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00366 | 85.8% | -0.3142% | -1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00355 | 87.7% | 0.3111% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.23 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **35,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
