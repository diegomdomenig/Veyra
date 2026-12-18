# r2_xs18_ea_drift_news_silence__eps_a0_base

Control: eps_sue only, entry at a, no multiplier (EA1's SUE pair in this frame); decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 20% / -1% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.42 |
| residual Sharpe after momentum and reversal | 0.35 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.47 |
| rank IC x 100 | 0.23 | 0.35 |
| IC t-stat | 3.17 | 4.06 |
| P&L t-stat, gross, unsmoothed | 1.43 | 1.24 |
| Sharpe, gross, best-net half-life | 0.04 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.35** | 0.24 | -0.01 | 0.23 |
| unsmoothed (h0) | 0.47 | 0.35 | 0.24 | -0.01 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.21 | -0.06 | 0.03 | 0.00 | -0.08 | 0.53 | -0.00 | 0.18 | 0.20 | -0.22 | -0.26 | 0.03 | -0.14 | 0.29 | 0.43 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.47 | -1.52% | 2.34% | 18.6% |
| 2 | -0.79 | 0.03 | -1.69% | 1.50% | 11.9% |
| 5 | -0.76 | -0.12 | -1.52% | 1.03% | 8.2% |
| 10 | -0.65 | -0.16 | -1.28% | 0.72% | 5.7% |
| 20 | -0.49 | -0.09 | -0.96% | 0.53% | 4.2% |
| 40 | -0.35 | -0.01 | -0.68% | 0.41% | 3.3% |
| 60 | -0.29 | 0.04 | -0.55% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.16 | 0.12 | 0.13 | 0.13 | 0.15 | 0.14 | 0.13 | 0.14 | 0.11 | 0.15 | 0.15 | 0.16 | 0.12 | 0.14 | 0.13 | 0.10 | 0.06 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.81 | 0.15 | 1.81 | 0.15 | 0.72 | 0.26 |
| 2013 | -0.06 | -0.95 | -2.68 | -0.95 | -2.68 | -1.36 | -1.83 |
| 2014 | 0.07 | 1.15 | -0.58 | 1.15 | -0.58 | 0.44 | -0.13 |
| 2015 | 0.52 | 1.86 | 0.69 | 1.86 | 0.69 | 1.33 | 1.01 |
| 2016 | 0.43 | -0.55 | -1.70 | -0.55 | -1.70 | -0.86 | -1.14 |
| 2017 | 0.61 | 2.04 | 0.93 | 2.04 | 0.93 | 0.69 | 0.37 |
| 2018 | 0.45 | 0.94 | -0.41 | 0.94 | -0.41 | -1.01 | -1.41 |
| 2019 | -0.16 | -0.69 | -1.94 | -0.69 | -1.94 | -1.55 | -1.91 |
| 2020 | -0.31 | -2.15 | -2.85 | -2.15 | -2.85 | -0.62 | -0.85 |
| 2021 | 0.54 | 3.18 | 2.19 | 3.18 | 2.19 | 2.33 | 2.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -66% of the gross P&L (20% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.11% against 1.07%).
- Against the market: long side 0.89% a year (Sharpe 0.44), short side 0.16% (Sharpe 0.08; positive = its names lagged the market); long share 85%. Raw: long 8.77%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.95% | 0.74 | 0.30 |
| mid | -65% | -0.70% | -0.53 | 0.33 |
| high | 76% | 0.81% | 0.60 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.102% | -9.5% | 343 |
| QSC@2004-01-02 |  | 0.080% | 7.5% | 386 |
| AA@2016-11-01 | AA | 0.080% | 7.5% | 600 |
| ADBE@2004-01-02 | ADBE | 0.079% | 7.4% | 1601 |
| PAY@2005-04-29 | PAY | -0.078% | -7.3% | 1040 |
| EV@2004-01-02 | EV | -0.073% | -6.8% | 1432 |
| CVM@2004-01-02 | CVM | 0.071% | 6.6% | 314 |
| FIZ@2004-01-02 | FIZZ | -0.070% | -6.6% | 654 |
| CMTL@2004-01-02 | CMTL | -0.070% | -6.6% | 1600 |
| JCP@2004-01-02 | JCP | 0.068% | 6.3% | 876 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00481 | 151.2% | -0.7270% | -6.8% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.01871 | 31.5% | 0.5885% | 5.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00407 | 112.2% | -0.4563% | -4.3% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00895 | 48.1% | -0.4307% | -4.0% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01431 | 27.8% | -0.3975% | -3.7% |  |
| 2018-01-18 | ADTN@2004-01-02 | ADTN | -0.03296 | -11.5% | 0.3803% | 3.6% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | -0.01249 | 28.3% | -0.3533% | -3.3% |  |
| 2016-01-12 | APOL@2004-01-02 | APOL | -0.02229 | 15.8% | -0.3528% | -3.3% |  |
| 2012-01-24 | SMTC@2004-01-02 | SMTC | 0.04204 | 8.4% | 0.3518% | 3.3% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.01740 | 20.1% | 0.3489% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.10 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **27,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
