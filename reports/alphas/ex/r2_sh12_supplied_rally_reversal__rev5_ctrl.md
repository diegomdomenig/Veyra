# r2_sh12_supplied_rally_reversal__rev5_ctrl

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; Control: minus the 5-session log return through t-1 (plain 5-day reversal).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.00 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.32 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 18.0% |
| cost-model cost a year | 6.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 1.26% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.66 |
| residual Sharpe after momentum and reversal | 0.00 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.68 |
| rank IC x 100 | 0.02 | 0.12 |
| IC t-stat | 0.14 | 0.59 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.68 |
| Sharpe, gross, best-net half-life | 0.69 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.00** | -0.00 | 1.00 | 1.00 |
| unsmoothed (h0) | 0.78 | 0.00 | -0.00 | 1.00 | 1.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | 0.03 | -0.11 | 0.06 | 0.25 | -0.28 | -0.58 | -0.05 | -0.31 | 0.16 | 0.27 | 0.17 | 0.19 | -0.04 | 0.55 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | 0.78 | -4.94% | 7.61% | 60.4% |
| 2 | -0.42 | 0.76 | -1.60% | 4.22% | 33.5% |
| 5 | -0.12 | 0.73 | -0.44% | 3.02% | 24.0% |
| 10 | 0.05 | 0.69 | 0.20% | 2.27% | 18.0% |
| 20 | 0.01 | 0.47 | 0.04% | 1.70% | 13.5% |
| 40 | -0.14 | 0.20 | -0.63% | 1.29% | 10.3% |
| 60 | -0.23 | 0.06 | -1.09% | 1.13% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | -0.00 | -0.06 | -0.12 | -0.14 | -0.11 | -0.04 | 0.01 | 0.05 | 0.03 | 0.01 | -0.07 | -0.12 | -0.04 | 0.04 | -0.03 | -0.06 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.67 | -1.90 | 2.67 | -1.90 | 1.94 | 0.93 |
| 2013 | 0.44 | 2.21 | -2.77 | 2.21 | -2.77 | -0.11 | -1.36 |
| 2014 | -0.24 | -0.54 | -3.73 | -0.54 | -3.73 | -0.62 | -1.43 |
| 2015 | -0.37 | -0.06 | -3.06 | -0.06 | -3.06 | -0.69 | -1.42 |
| 2016 | -0.61 | -0.92 | -3.96 | -0.92 | -3.96 | 1.19 | 0.34 |
| 2017 | 0.20 | 0.76 | -3.10 | 0.76 | -3.10 | 1.25 | 0.20 |
| 2018 | 0.21 | 1.24 | -2.23 | 1.24 | -2.23 | 0.03 | -0.95 |
| 2019 | -0.58 | -0.60 | -3.75 | -0.60 | -3.75 | 1.66 | 0.76 |
| 2020 | 0.71 | 2.05 | 1.12 | 2.05 | 1.12 | 1.12 | 0.82 |
| 2021 | 0.15 | 0.93 | -0.80 | 0.93 | -0.80 | 1.23 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 71% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.91% against 2.92%).
- Against the market: long side 1.45% a year (Sharpe 0.68), short side 1.47% (Sharpe 0.75; positive = its names lagged the market); long share 50%. Raw: long 9.33%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.56% | 0.40 | 0.35 |
| mid | 45% | 1.32% | 0.87 | 0.34 |
| high | 36% | 1.04% | 0.69 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.051% | -1.7% | 1339 |
| AVII@2004-01-02 | SRPT | -0.047% | -1.6% | 2328 |
| GME@2004-01-02 | GME | -0.043% | -1.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.042% | -1.5% | 2014 |
| CHRS@2014-11-06 | CHRS | 0.039% | 1.3% | 1491 |
| MXWL@2004-01-02 | MXWL | -0.034% | -1.2% | 901 |
| HOLI@2008-08-01 | HOLI | 0.032% | 1.1% | 2390 |
| SGMS@2004-01-02 | SGMS | -0.031% | -1.1% | 2517 |
| VECO@2004-01-02 | VECO | 0.030% | 1.0% | 2517 |
| TEX@2004-01-02 | TEX | 0.028% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2874% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00190 | 140.1% | 0.2658% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00159 | 119.6% | 0.1899% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00131 | 145.0% | 0.1897% | 0.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00215 | 88.3% | 0.1895% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00093 | 199.7% | -0.1854% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1774% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1511% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00137 | 109.7% | 0.1506% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1477% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.03 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **33,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
