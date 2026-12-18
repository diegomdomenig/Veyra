# r2_sh12_supplied_rally_reversal__1530_large

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30 form, more liquid half only.

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 20% / -4% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.85 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 9.5% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.72 |
| residual Sharpe after momentum and reversal | 0.70 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.70 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 0.79 | 0.71 |
| P&L t-stat, gross, unsmoothed | 2.29 | 2.29 |
| Sharpe, gross, best-net half-life | 0.44 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.70** | -0.00 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.74 | 0.70 | -0.00 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | -0.04 | -0.03 | 0.05 | -0.02 | 0.10 | -0.15 | -0.01 | 0.13 | -0.08 | 0.02 | 0.03 | 0.02 | 0.03 | 0.07 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.85 | 0.74 | -17.87% | 19.11% | 151.7% |
| 2 | -4.23 | 0.49 | -6.64% | 7.16% | 56.8% |
| 5 | -2.52 | 0.36 | -3.69% | 3.96% | 31.4% |
| 10 | -1.62 | 0.34 | -2.36% | 2.60% | 20.6% |
| 20 | -1.06 | 0.33 | -1.58% | 1.82% | 14.4% |
| 40 | -0.62 | 0.40 | -0.99% | 1.37% | 10.9% |
| 60 | -0.40 | 0.44 | -0.69% | 1.20% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.01 | 0.14 | -0.01 | -0.06 | 0.07 | 0.00 | 0.07 | -0.06 | -0.10 | 0.11 | -0.09 | -0.03 | -0.04 | 0.06 | 0.00 | 0.03 | -0.01 | 0.07 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 2.35 | -9.24 | 2.35 | -9.24 | 1.73 | 0.70 |
| 2013 | 0.12 | 0.95 | -11.60 | 0.95 | -11.60 | 1.15 | -0.12 |
| 2014 | 0.14 | 2.67 | -8.91 | 2.67 | -8.91 | 0.73 | -0.56 |
| 2015 | 0.08 | 0.79 | -10.98 | 0.79 | -10.98 | 0.52 | -0.71 |
| 2016 | 0.01 | 1.77 | -8.56 | 1.77 | -8.56 | 0.57 | -0.45 |
| 2017 | -0.05 | 2.39 | -10.27 | 2.39 | -10.27 | 1.28 | -0.01 |
| 2018 | 0.04 | -0.12 | -11.32 | -0.12 | -11.32 | -0.18 | -1.13 |
| 2019 | 0.06 | -1.03 | -11.62 | -1.03 | -11.62 | -0.20 | -1.14 |
| 2020 | 0.45 | 0.24 | -6.41 | 0.24 | -6.41 | -1.36 | -2.03 |
| 2021 | -0.28 | -0.62 | -6.83 | -0.62 | -6.83 | 1.07 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 32% of the gross P&L (20% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.38% against 1.49%).
- Against the market: long side 1.26% a year (Sharpe 0.44), short side 0.23% (Sharpe 0.08; positive = its names lagged the market); long share 85%. Raw: long 9.15%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.01% | -0.27 | 0.00 |
| mid | 73% | 1.10% | 0.83 | 0.34 |
| high | 27% | 0.40% | 0.25 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.100% | -6.7% | 586 |
| SAVE@2011-05-26 | SAVE | -0.083% | -5.6% | 2121 |
| OAS@2010-06-17 | OAS | -0.071% | -4.7% | 1907 |
| INCY@2004-01-02 | INCY | -0.071% | -4.7% | 2517 |
| BC@2004-01-02 | BC | 0.070% | 4.7% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.069% | 4.6% | 324 |
| MRO@2004-01-02 | MRO | 0.064% | 4.3% | 2452 |
| IPOA@2017-09-29 | SPCE | -0.058% | -3.9% | 518 |
| OPHT@2013-09-25 | OPHT | 0.057% | 3.8% | 185 |
| FNSR@2004-01-02 |  | 0.057% | 3.8% | 1548 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00756 | 85.8% | -0.6492% | -4.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00455 | 134.8% | 0.6133% | 4.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00684 | -86.4% | 0.5905% | 4.0% | yes |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00714 | 65.5% | -0.4677% | -3.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00501 | 92.7% | 0.4641% | 3.1% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00752 | 50.9% | -0.3830% | -2.6% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | 0.00679 | 52.4% | 0.3554% | 2.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00566 | -57.8% | 0.3272% | 2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00230 | 140.1% | 0.3220% | 2.2% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00511 | 62.5% | -0.3193% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | 0.11 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **35,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
