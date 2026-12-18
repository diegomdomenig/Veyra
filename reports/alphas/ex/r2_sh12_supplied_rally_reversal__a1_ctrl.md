# r2_sh12_supplied_rally_reversal__a1_ctrl

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; Control: -a of d alone (the latest file's abnormal short ratio, no price condition).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.56** |
| Sharpe, gross, unsmoothed | 1.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.47 / 1.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.72 / 1.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 11% / -4% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.31 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 11.8% |
| cost-model cost a year | 4.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / -0.09% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.56 | 1.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.56 | 1.40 |
| residual Sharpe after momentum and reversal | 1.47 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.72 | 1.52 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 1.36 | 1.46 |
| P&L t-stat, gross, unsmoothed | 4.20 | 4.07 |
| Sharpe, gross, best-net half-life | 0.50 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.56 | **1.47** | 0.00 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.56 | 1.47 | 0.00 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.21 | -0.06 | 0.02 | 0.01 | 0.01 | 0.01 | -0.15 | -0.05 | 0.19 | -0.03 | -0.03 | -0.01 | -0.01 | 0.03 | 0.12 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.31 | 1.56 | -11.68% | 13.04% | 103.5% |
| 2 | -4.34 | 1.02 | -4.93% | 5.85% | 46.4% |
| 5 | -2.54 | 0.72 | -2.98% | 3.57% | 28.4% |
| 10 | -1.66 | 0.61 | -2.03% | 2.53% | 20.1% |
| 20 | -1.12 | 0.53 | -1.48% | 1.93% | 15.3% |
| 40 | -0.72 | 0.51 | -1.08% | 1.60% | 12.7% |
| 60 | -0.53 | 0.50 | -0.89% | 1.49% | 11.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | -0.07 | -0.10 | -0.13 | -0.04 | -0.00 | -0.10 | -0.07 | -0.04 | 0.04 | -0.03 | 0.00 | 0.02 | 0.03 | 0.01 | 0.01 | -0.05 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 3.50 | -11.36 | 3.50 | -11.36 | 0.92 | -0.09 |
| 2013 | 0.14 | 2.13 | -14.97 | 2.13 | -14.97 | 1.50 | -0.07 |
| 2014 | 0.46 | 3.12 | -11.43 | 3.12 | -11.43 | 0.53 | -0.37 |
| 2015 | 0.58 | 3.50 | -10.70 | 3.50 | -10.70 | -1.04 | -2.38 |
| 2016 | 0.08 | 3.11 | -9.57 | 3.11 | -9.57 | 1.25 | -0.08 |
| 2017 | 0.34 | 3.50 | -12.15 | 3.50 | -12.15 | 0.44 | -0.88 |
| 2018 | -0.33 | -0.88 | -15.07 | -0.88 | -15.07 | 0.86 | -0.35 |
| 2019 | -0.36 | -0.76 | -13.64 | -0.76 | -13.64 | -0.28 | -1.36 |
| 2020 | -0.24 | 0.56 | -8.27 | 0.56 | -8.27 | -0.06 | -0.76 |
| 2021 | -0.23 | -0.38 | -10.99 | -0.38 | -10.99 | 1.16 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.56

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.72 (return a year 1.69% against 1.61%).
- Against the market: long side 1.17% a year (Sharpe 2.00), short side 0.44% (Sharpe 0.75; positive = its names lagged the market); long share 73%. Raw: long 9.06%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.13% | 0.18 | 0.33 |
| mid | 51% | 0.82% | 1.19 | 0.34 |
| high | 41% | 0.66% | 1.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.035% | 2.2% | 1951 |
| MGNX@2013-10-10 | MGNX | -0.033% | -2.1% | 1742 |
| TLRY@2018-07-19 | TLRY | -0.032% | -2.0% | 588 |
| TCK@2006-06-29 | TECK | 0.031% | 1.9% | 2434 |
| KPTI@2013-11-06 | KPTI | -0.029% | -1.8% | 1699 |
| YELL@2004-01-02 | YRCW | -0.029% | -1.8% | 1386 |
| SNTA@2007-02-06 | MDGL | -0.029% | -1.8% | 1319 |
| GB@2004-01-02 | ITGR | 0.028% | 1.8% | 2501 |
| HP@2004-01-02 | HP | 0.025% | 1.6% | 2517 |
| TGI@2004-01-02 | TGI | -0.024% | -1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00078 | 281.1% | -0.2192% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2054% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1796% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00081 | 199.7% | -0.1610% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00104 | 151.2% | -0.1574% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00103 | 145.0% | -0.1500% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1448% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00073 | 168.1% | -0.1231% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00067 | 170.8% | -0.1142% | -0.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00159 | 67.9% | -0.1077% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.21 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **35,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
