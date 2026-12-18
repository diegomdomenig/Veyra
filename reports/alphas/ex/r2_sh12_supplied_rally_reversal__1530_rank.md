# r2_sh12_supplied_rally_reversal__1530_rank

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30 form, rank transform.

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.59** |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.53 / 1.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.73 / 1.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 13% / -11% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.80 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.98 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -2.64 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 13.0% |
| cost-model cost a year | 4.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.59 | 1.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.59 | 1.52 |
| residual Sharpe after momentum and reversal | 1.53 | 1.46 |
| Sharpe, gross, returns clipped at ±30% | 1.73 | 1.63 |
| rank IC x 100 | 0.16 | 0.21 |
| IC t-stat | 2.80 | 3.52 |
| P&L t-stat, gross, unsmoothed | 4.71 | 4.57 |
| Sharpe, gross, best-net half-life | 0.62 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.59 | **1.53** | 0.00 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.59 | 1.53 | 0.00 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | -0.04 | 0.02 | -0.02 | 0.04 | 0.09 | -0.17 | -0.03 | 0.16 | -0.07 | -0.01 | 0.03 | 0.02 | 0.05 | 0.10 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.98 | 1.59 | -15.58% | 17.24% | 136.9% |
| 2 | -5.77 | 1.15 | -6.55% | 7.60% | 60.3% |
| 5 | -3.31 | 0.84 | -3.84% | 4.57% | 36.2% |
| 10 | -2.04 | 0.79 | -2.44% | 3.14% | 24.9% |
| 20 | -1.25 | 0.76 | -1.58% | 2.29% | 18.2% |
| 40 | -0.79 | 0.68 | -1.11% | 1.82% | 14.4% |
| 60 | -0.61 | 0.62 | -0.94% | 1.64% | 13.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.09 | -0.03 | -0.08 | -0.07 | 0.04 | -0.00 | -0.03 | -0.03 | -0.02 | 0.04 | -0.03 | 0.01 | 0.09 | 0.01 | 0.01 | 0.02 | 0.06 | 0.15 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 3.50 | -13.36 | 3.50 | -13.36 | 1.63 | 0.36 |
| 2013 | 0.21 | 1.24 | -16.09 | 1.24 | -16.09 | 1.82 | 0.08 |
| 2014 | 0.55 | 3.13 | -13.22 | 3.13 | -13.22 | 0.81 | -0.35 |
| 2015 | 0.25 | 1.12 | -15.53 | 1.12 | -15.53 | -0.78 | -2.35 |
| 2016 | 0.24 | 3.37 | -12.15 | 3.37 | -12.15 | 1.55 | 0.06 |
| 2017 | 0.16 | 2.70 | -14.93 | 2.70 | -14.93 | 0.48 | -1.05 |
| 2018 | -0.13 | -0.39 | -19.14 | -0.39 | -19.14 | -0.40 | -1.94 |
| 2019 | -0.01 | 0.26 | -13.57 | 0.26 | -13.57 | -0.57 | -1.97 |
| 2020 | 0.08 | 0.82 | -8.65 | 0.82 | -8.65 | 0.30 | -0.60 |
| 2021 | 0.02 | 1.24 | -11.33 | 1.24 | -11.33 | 1.07 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.59

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.73 (return a year 1.97% against 1.91%).
- Against the market: long side 0.69% a year (Sharpe 0.45), short side 1.22% (Sharpe 0.78; positive = its names lagged the market); long share 36%. Raw: long 8.58%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.74% | 0.95 | 0.32 |
| mid | 41% | 0.79% | 1.00 | 0.34 |
| high | 20% | 0.39% | 0.61 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.039% | -2.1% | 1742 |
| X@2004-01-02 | X | -0.035% | -1.8% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.034% | -1.8% | 2153 |
| OAS@2010-06-17 | OAS | -0.033% | -1.7% | 1907 |
| ECYT@2011-02-04 |  | -0.032% | -1.7% | 979 |
| WRLD@2004-01-02 | WRLD | -0.030% | -1.6% | 2303 |
| UIS@2004-01-02 | UIS | 0.030% | 1.6% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.030% | -1.6% | 588 |
| KRA@2009-12-17 | KRA | 0.029% | 1.5% | 2516 |
| STRP@2013-08-01 |  | -0.028% | -1.5% | 559 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2913% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00116 | 230.9% | -0.2681% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00133 | 151.2% | -0.2009% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00116 | 171.6% | 0.1983% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00118 | 168.1% | -0.1978% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00129 | 140.1% | 0.1807% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00128 | 130.0% | 0.1665% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00096 | 170.8% | -0.1633% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1544% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00148 | 85.8% | -0.1273% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.22 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **35,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
