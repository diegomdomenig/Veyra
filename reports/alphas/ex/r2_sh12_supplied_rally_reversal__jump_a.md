# r2_sh12_supplied_rally_reversal__jump_a

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; jump days only: names whose industry-relative return on d is at least 2 sigma, scored -a of d (shorting on the day of a sharp rise; gated, no hold).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 103% / 16% / 46% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.62 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -2.07 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 8.0% |
| cost-model cost a year | 3.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.76% / 0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.07.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 1.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 1.14 |
| residual Sharpe after momentum and reversal | 0.55 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 1.14 |
| rank IC x 100 | 0.02 | 0.08 |
| IC t-stat | 0.48 | 1.74 |
| P&L t-stat, gross, unsmoothed | 1.53 | 3.60 |
| Sharpe, gross, best-net half-life | 0.13 | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.36 |
| best-net half-life | 20 | 0 |
| style R² | 0.05 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.55** | -0.03 | -0.11 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.55 | -0.03 | -0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.14 | -0.06 | -0.04 | 0.02 | -0.02 | -0.03 | -0.05 | -0.07 | 0.06 | 0.05 | 0.02 | 0.00 | 0.06 | -0.01 | 0.05 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | 0.50 | -10.98% | 14.19% | 112.6% |
| 2 | -1.04 | 0.49 | -4.20% | 5.91% | 46.9% |
| 5 | -0.90 | 0.31 | -2.31% | 2.87% | 22.8% |
| 10 | -0.69 | 0.28 | -1.37% | 1.68% | 13.3% |
| 20 | -0.67 | 0.13 | -1.05% | 1.00% | 8.0% |
| 40 | -0.69 | -0.04 | -1.00% | 0.69% | 5.5% |
| 60 | -0.76 | -0.17 | -1.10% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.03 | 0.07 | -0.02 | -0.02 | 0.02 | -0.07 | 0.05 | 0.08 | 0.00 | -0.02 | -0.00 | -0.04 | 0.03 | 0.03 | -0.03 | 0.02 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.76 | -1.21 | 0.76 | -1.21 | 0.42 | -0.46 |
| 2013 | 0.06 | 0.78 | -1.46 | 0.78 | -1.46 | 0.08 | -0.83 |
| 2014 | -0.02 | 1.16 | -1.62 | 1.16 | -1.62 | 0.76 | -0.13 |
| 2015 | 0.29 | 1.08 | -1.06 | 1.08 | -1.06 | 0.07 | -0.72 |
| 2016 | -0.05 | 1.75 | -0.69 | 1.75 | -0.69 | 1.08 | 0.25 |
| 2017 | 0.06 | -0.79 | -3.68 | -0.79 | -3.68 | 1.11 | 0.19 |
| 2018 | 0.18 | -0.31 | -2.38 | -0.31 | -2.38 | -0.50 | -1.35 |
| 2019 | 0.23 | 2.07 | -0.05 | 2.07 | -0.05 | -0.77 | -1.53 |
| 2020 | -0.32 | -0.66 | -2.03 | -0.66 | -2.03 | -0.46 | -1.07 |
| 2021 | -0.15 | 0.09 | -1.77 | 0.09 | -1.77 | -0.22 | -0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 103% of the gross P&L (16% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 3.39% against 3.36%).
- Against the market: long side 1.18% a year (Sharpe 0.19), short side 2.13% (Sharpe 0.33; positive = its names lagged the market); long share 36%. Raw: long 2.98%, short 0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 4.29% | 0.87 | 0.18 |
| mid | -3% | -0.10% | -0.02 | 0.19 |
| high | -25% | -0.83% | -0.25 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | 0.508% | 15.1% | 49 |
| ICPT@2012-10-11 | ICPT | 0.429% | 12.8% | 19 |
| PRNB@2018-09-14 | PRNB | 0.320% | 9.5% | 2 |
| ADRO@2015-04-15 | ADRO | 0.310% | 9.2% | 6 |
| DNJR@2018-03-20 | BTBT | -0.288% | -8.6% | 4 |
| KYTH@2012-10-11 |  | 0.282% | 8.4% | 10 |
| YELL@2004-01-02 | YRCW | -0.267% | -8.0% | 4 |
| OMER@2009-10-08 | OMER | 0.266% | 7.9% | 21 |
| ISIS@2004-01-02 | IONS | -0.261% | -7.8% | 41 |
| TEN@2004-01-02 | TEN | 0.251% | 7.5% | 8 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-01 | PRNB@2018-09-14 | PRNB | -0.30187 | -10.9% | 3.2790% | 9.8% |  |
| 2018-10-02 | ADRO@2015-04-15 | ADRO | -0.23904 | -13.0% | 3.1128% | 9.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.06167 | -49.7% | 3.0637% | 9.1% |  |
| 2015-06-17 | KYTH@2012-10-11 | KYTH | 0.13808 | 22.1% | 3.0450% | 9.1% |  |
| 2014-11-14 | MOV@2004-01-02 | MOV | -0.08598 | -31.8% | 2.7371% | 8.2% |  |
| 2013-11-13 | YELL@2004-01-02 | YRCW | 0.12935 | -20.7% | -2.6747% | -8.0% |  |
| 2021-07-28 | DNJR@2018-03-20 | BTBT | -0.07174 | 35.8% | -2.5700% | -7.7% |  |
| 2021-02-10 | MSTR@2004-01-02 | MSTR | -0.10704 | -23.4% | 2.5096% | 7.5% |  |
| 2019-09-09 | TEN@2004-01-02 | TEN | 0.17483 | 13.9% | 2.4350% | 7.3% |  |
| 2021-08-25 | FLXN@2014-02-12 | FLXN | -0.16852 | 14.1% | -2.3758% | -7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.09 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **34,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
