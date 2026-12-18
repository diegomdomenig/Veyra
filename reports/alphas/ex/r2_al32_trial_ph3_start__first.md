# r2_al32_trial_ph3_start__first

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; only a company's first Phase 3 registration in the previous 945 sessions, x = 1, held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 177% / 39% / 95% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 3.88% |
| daily turnover | 4.6% |
| cost-model cost a year | 9.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 6.32% / -1.77% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.50 |
| residual Sharpe after momentum and reversal | 0.49 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.50 |
| rank IC x 100 | 0.46 | 0.71 |
| IC t-stat | 0.80 | 1.31 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.69 |
| Sharpe, gross, best-net half-life | 0.51 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.45 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.49** | 0.08 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.49 | 0.08 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.00 | -0.01 | -0.00 | 0.02 | 0.04 | -0.00 | 0.02 | 0.00 | 0.02 | 0.02 | 0.01 | -0.00 | -0.03 | 0.01 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.51 | 3.88% | 0.58% | 4.6% |
| 2 | 0.35 | 0.42 | 3.20% | 0.50% | 4.0% |
| 5 | 0.39 | 0.45 | 3.59% | 0.47% | 3.7% |
| 10 | 0.14 | 0.20 | 1.36% | 0.44% | 3.5% |
| 20 | 0.21 | 0.27 | 2.11% | 0.44% | 3.5% |
| 40 | 0.30 | 0.37 | 2.83% | 0.43% | 3.4% |
| 60 | 0.21 | 0.28 | 1.94% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.16 | 0.25 | 0.26 | 0.20 | 0.30 | 0.41 | 0.52 | 0.68 | 0.59 | 0.23 | 0.31 | 0.45 | 0.58 | 0.81 | 0.54 | 0.50 | 0.40 | 0.27 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.53 | 1.24 | 1.22 | 1.24 | 1.22 | 1.24 | 1.22 |
| 2013 | 0.81 | 1.32 | 1.27 | 1.32 | 1.27 | 1.32 | 1.27 |
| 2014 | -0.67 | 0.06 | -0.03 | 0.06 | -0.03 | 0.06 | -0.03 |
| 2015 | -0.39 | 0.49 | 0.35 | 0.49 | 0.35 | 0.49 | 0.35 |
| 2016 | 0.87 | -1.74 | -1.84 | -1.74 | -1.84 | -1.74 | -1.84 |
| 2017 | 2.43 | 1.28 | 1.17 | 1.28 | 1.17 | 1.28 | 1.17 |
| 2018 | 0.80 | 0.48 | 0.38 | 0.48 | 0.38 | 0.48 | 0.38 |
| 2019 | 1.76 | 1.27 | 1.21 | 1.27 | 1.21 | 1.27 | 1.21 |
| 2020 | -0.54 | 1.10 | 1.01 | 1.10 | 1.01 | 1.10 | 1.01 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 177% of the gross P&L (39% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 3.81% against 4.56%).
- Against the market: long side 6.32% a year (Sharpe 0.58), short side -1.77% (Sharpe -0.28; positive = its names lagged the market); long share 139%. Raw: long 9.20%, short -4.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 2.31% | 0.32 | 0.14 |
| mid | 57% | 2.60% | 0.45 | 0.15 |
| high | -8% | -0.36% | -0.16 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARX@2016-10-26 |  | 1.518% | 33.3% | 128 |
| ISIS@2004-01-02 | IONS | 1.465% | 32.1% | 1004 |
| KPTI@2013-11-06 | KPTI | -0.799% | -17.5% | 733 |
| GTHX@2017-05-17 | GTHX | 0.751% | 16.5% | 330 |
| ALNY@2004-05-28 | ALNY | 0.687% | 15.1% | 1004 |
| ALLK@2018-07-19 | ALLK | 0.627% | 13.7% | 147 |
| BTAI@2018-03-08 | BTAI | 0.564% | 12.4% | 108 |
| INSM@2004-01-02 | INSM | 0.536% | 11.8% | 948 |
| NVAX@2004-01-02 | NVAX | -0.509% | -11.2% | 429 |
| AVII@2004-01-02 | SRPT | -0.496% | -10.9% | 1004 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.14846 | 101.1% | 15.0091% | 33.0% |  |
| 2018-12-11 | CORT@2004-04-14 | CORT | 0.17213 | 32.3% | 5.5564% | 12.2% |  |
| 2014-10-27 | AVII@2004-01-02 | SRPT | 0.15867 | -32.5% | -5.1520% | -11.3% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.12049 | 40.9% | 4.9264% | 10.8% |  |
| 2020-11-30 | GTHX@2017-05-17 | GTHX | 0.12012 | 27.7% | 3.3263% | 7.3% |  |
| 2020-05-11 | ALLK@2018-07-19 | ALLK | 0.14795 | 19.4% | 2.8732% | 6.3% |  |
| 2013-01-08 | ISIS@2004-01-02 | ISIS | 0.23342 | 12.0% | 2.8069% | 6.2% |  |
| 2020-11-09 | VIR@2019-10-11 | VIR | 0.11694 | -21.4% | -2.4982% | -5.5% |  |
| 2018-01-30 | CRBP@2015-04-16 | CRBP | 0.20134 | -11.9% | -2.3943% | -5.3% |  |
| 2013-01-10 | ISIS@2004-01-02 | ISIS | 0.22917 | 10.3% | 2.3510% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.28 | 0.41 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **33,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
