# r2_sh12_supplied_rally_reversal__1530_lose_a

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30: among the bottom fifth of z1530 only, score -a of d (mirror; gated).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.23 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.97 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.10 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -2.60 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 9.7% |
| cost-model cost a year | 3.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 1.04 |
| residual Sharpe after momentum and reversal | 1.02 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 1.17 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.53 | 1.25 |
| P&L t-stat, gross, unsmoothed | 3.39 | 3.43 |
| Sharpe, gross, best-net half-life | -0.06 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.97 | -0.83 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **1.02** | -0.03 | 0.08 | 0.02 |
| unsmoothed (h0) | 1.08 | 1.02 | -0.03 | 0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.01 | -0.02 | 0.04 | 0.01 | -0.07 | -0.14 | -0.04 | 0.04 | 0.02 | 0.01 | -0.02 | -0.02 | 0.00 | 0.04 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.10 | 1.08 | -20.53% | 22.72% | 180.3% |
| 2 | -4.88 | 0.85 | -6.68% | 7.59% | 60.3% |
| 5 | -3.01 | 0.48 | -3.72% | 4.06% | 32.3% |
| 10 | -2.09 | 0.23 | -2.58% | 2.62% | 20.8% |
| 20 | -1.50 | 0.07 | -1.96% | 1.80% | 14.3% |
| 40 | -1.12 | -0.02 | -1.64% | 1.37% | 10.8% |
| 60 | -0.97 | -0.06 | -1.56% | 1.22% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | -0.10 | 0.06 | -0.07 | -0.04 | 0.06 | -0.08 | -0.14 | -0.05 | -0.01 | -0.00 | 0.07 | -0.03 | -0.02 | 0.05 | -0.03 | -0.04 | 0.01 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.65 | -9.52 | 0.65 | -9.52 | -0.40 | -0.93 |
| 2013 | 0.20 | 2.38 | -10.63 | 2.38 | -10.63 | 1.06 | -0.30 |
| 2014 | 0.18 | 0.63 | -10.99 | 0.63 | -10.99 | 1.17 | -0.08 |
| 2015 | 0.31 | 1.84 | -8.40 | 1.84 | -8.40 | -1.55 | -2.73 |
| 2016 | 0.28 | 3.23 | -7.33 | 3.23 | -7.33 | 0.34 | -0.88 |
| 2017 | 0.03 | 1.99 | -9.56 | 1.99 | -9.56 | 0.30 | -1.06 |
| 2018 | 0.00 | 1.04 | -10.27 | 1.04 | -10.27 | 0.48 | -0.58 |
| 2019 | -0.29 | -1.00 | -11.01 | -1.00 | -11.01 | -0.25 | -1.29 |
| 2020 | -0.07 | 0.90 | -6.12 | 0.90 | -6.12 | -0.67 | -1.40 |
| 2021 | -0.08 | -0.19 | -10.62 | -0.19 | -10.62 | 0.05 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 2.62% against 2.44%).
- Against the market: long side 0.73% a year (Sharpe 0.22), short side 1.72% (Sharpe 0.53; positive = its names lagged the market); long share 30%. Raw: long 8.61%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.27% | -0.17 | 0.33 |
| mid | 53% | 1.29% | 0.82 | 0.34 |
| high | 58% | 1.43% | 1.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | -0.091% | -3.7% | 382 |
| AVII@2004-01-02 | SRPT | -0.079% | -3.2% | 398 |
| IMMU@2004-01-02 | IMMU | 0.076% | 3.1% | 161 |
| KRA@2009-12-17 | KRA | -0.072% | -2.9% | 569 |
| EPZM@2013-05-31 | EPZM | -0.069% | -2.8% | 402 |
| TCK@2006-06-29 | TECK | 0.068% | 2.8% | 612 |
| TNK@2007-12-13 | TNK | -0.066% | -2.7% | 211 |
| CRC@2014-12-01 | CRC | 0.065% | 2.7% | 173 |
| KPTI@2013-11-06 | KPTI | -0.064% | -2.6% | 340 |
| CAND@2004-01-02 | ICON | -0.064% | -2.6% | 242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00497 | 199.7% | -0.9935% | -4.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00434 | 146.0% | -0.6330% | -2.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00552 | 99.8% | 0.5504% | 2.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00565 | 71.9% | -0.4064% | -1.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00419 | 86.9% | -0.3642% | -1.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00520 | 67.9% | -0.3531% | -1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00284 | 124.5% | 0.3531% | 1.4% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00573 | -59.7% | 0.3417% | 1.4% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00540 | -62.3% | -0.3363% | -1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00254 | 130.4% | -0.3310% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.10 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **35,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
