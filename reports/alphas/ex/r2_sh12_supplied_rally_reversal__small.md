# r2_sh12_supplied_rally_reversal__small

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 3, traded in the less liquid half only (63-session dollar volume through t-1; catalogue: stronger in half S).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 19% / -19% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.93 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -2.23 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 7.4% |
| cost-model cost a year | 3.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.52 |
| residual Sharpe after momentum and reversal | 0.46 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.58 |
| rank IC x 100 | 0.04 | 0.01 |
| IC t-stat | 0.61 | 0.08 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.70 |
| Sharpe, gross, best-net half-life | -0.06 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.46** | -0.00 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.53 | 0.46 | -0.00 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | -0.04 | 0.07 | -0.03 | 0.07 | -0.20 | -0.09 | -0.21 | 0.06 | 0.11 | 0.09 | 0.06 | 0.13 | -0.03 | 0.12 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.93 | 0.53 | -11.16% | 12.11% | 96.1% |
| 2 | -2.79 | 0.08 | -5.42% | 5.33% | 42.3% |
| 5 | -1.92 | -0.05 | -3.43% | 3.09% | 24.5% |
| 10 | -1.38 | -0.02 | -2.34% | 2.05% | 16.3% |
| 20 | -1.01 | -0.01 | -1.70% | 1.44% | 11.4% |
| 40 | -0.79 | -0.02 | -1.36% | 1.08% | 8.5% |
| 60 | -0.72 | -0.06 | -1.30% | 0.94% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.05 | -0.07 | -0.08 | -0.05 | 0.00 | -0.03 | -0.12 | -0.03 | -0.06 | 0.09 | 0.04 | 0.07 | 0.10 | 0.03 | 0.10 | 0.07 | 0.16 | 0.07 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.15 | -6.69 | 0.15 | -6.69 | 0.31 | -0.50 |
| 2013 | -0.12 | -0.66 | -8.33 | -0.66 | -8.33 | 0.34 | -0.48 |
| 2014 | -0.16 | 0.61 | -4.68 | 0.61 | -4.68 | 1.43 | 0.87 |
| 2015 | 0.32 | 1.88 | -4.22 | 1.88 | -4.22 | -0.77 | -1.39 |
| 2016 | 0.32 | 0.83 | -4.79 | 0.83 | -4.79 | 0.22 | -0.55 |
| 2017 | 0.14 | 2.06 | -4.34 | 2.06 | -4.34 | -1.58 | -2.29 |
| 2018 | 0.29 | 0.85 | -5.10 | 0.85 | -5.10 | 0.00 | -0.66 |
| 2019 | -0.42 | -0.74 | -5.91 | -0.74 | -5.91 | -0.78 | -1.44 |
| 2020 | 0.33 | 0.74 | -2.94 | 0.74 | -2.94 | 0.68 | 0.13 |
| 2021 | -0.35 | -0.29 | -5.37 | -0.29 | -5.37 | -0.87 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 73% of the gross P&L (19% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.29% against 1.20%).
- Against the market: long side -0.15% a year (Sharpe -0.06), short side 1.36% (Sharpe 0.52; positive = its names lagged the market); long share -12%. Raw: long 7.74%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.26% | 0.14 | 0.65 |
| mid | 80% | 0.96% | 0.69 | 0.35 |
| high | -1% | -0.02% | -0.22 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.120% | -10.0% | 300 |
| MGNX@2013-10-10 | MGNX | -0.096% | -8.0% | 1656 |
| CTMX@2015-10-08 | CTMX | -0.074% | -6.1% | 943 |
| CTRN@2005-05-18 | CTRN | -0.073% | -6.0% | 2480 |
| RVNC@2014-02-06 | RVNC | 0.069% | 5.7% | 1507 |
| KPTI@2013-11-06 | KPTI | -0.069% | -5.7% | 1621 |
| EGHT@2004-01-02 | EGHT | 0.066% | 5.5% | 2111 |
| PRTA@2012-12-21 | PRTA | 0.065% | 5.4% | 1905 |
| FTK@2005-07-27 | FTK | -0.065% | -5.4% | 1381 |
| CEVA@2004-01-02 | CEVA | 0.065% | 5.4% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00439 | 281.1% | -1.2340% | -10.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00629 | 85.3% | 0.5365% | 4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00169 | 230.9% | -0.3911% | -3.3% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00440 | 81.1% | 0.3570% | 3.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00546 | 62.9% | 0.3438% | 2.9% |  |
| 2016-03-07 | AVAN@2008-04-07 | CLDX | -0.00638 | -53.7% | 0.3429% | 2.9% |  |
| 2015-10-29 | LOCK@2012-10-03 | LOCK | 0.00721 | 43.9% | 0.3164% | 2.6% |  |
| 2019-12-16 | WVE@2015-11-11 | WVE | 0.00564 | -55.3% | -0.3122% | -2.6% |  |
| 2018-08-31 | SWB@2004-01-02 | AOBC | -0.00695 | 43.6% | -0.3029% | -2.5% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00608 | 46.6% | 0.2832% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.19 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **34,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
