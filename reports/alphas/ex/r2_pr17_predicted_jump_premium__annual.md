# r2_pr17_predicted_jump_premium__annual

Any event 364 or 728 days back (same weekday, tighter timing), -9..+3.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 152% / 18% / 15% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.97 |
| residual Sharpe after momentum and reversal | 0.88 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.88 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 0.54 | 0.79 |
| P&L t-stat, gross, unsmoothed | 2.78 | 2.70 |
| Sharpe, gross, best-net half-life | 0.27 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.88** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.96 | 0.88 | 0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | -0.06 | 0.01 | -0.00 | 0.09 | -0.12 | -0.05 | -0.26 | 0.09 | 0.04 | 0.05 | 0.17 | 0.06 | -0.10 | 0.12 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.96 | -1.75% | 2.95% | 23.4% |
| 2 | -0.99 | 0.62 | -1.48% | 2.16% | 17.2% |
| 5 | -1.10 | 0.28 | -1.57% | 1.72% | 13.6% |
| 10 | -1.14 | 0.06 | -1.54% | 1.37% | 10.9% |
| 20 | -0.98 | 0.00 | -1.32% | 1.07% | 8.5% |
| 40 | -0.60 | 0.15 | -0.85% | 0.82% | 6.5% |
| 60 | -0.36 | 0.27 | -0.53% | 0.69% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | -0.01 | -0.03 | -0.07 | -0.11 | -0.16 | -0.26 | -0.27 | -0.19 | -0.15 | -0.17 | -0.09 | -0.15 | -0.13 | -0.05 | -0.16 | -0.12 | -0.14 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.37 | -0.05 | 2.37 | -0.05 | -0.14 | -0.85 |
| 2013 | 0.01 | -1.09 | -4.16 | -1.09 | -4.16 | 0.77 | -0.07 |
| 2014 | 0.41 | 1.86 | -0.50 | 1.86 | -0.50 | 0.10 | -0.68 |
| 2015 | 0.62 | 0.99 | -1.34 | 0.99 | -1.34 | 0.51 | -0.08 |
| 2016 | 0.21 | 2.92 | 0.47 | 2.92 | 0.47 | 1.79 | 1.22 |
| 2017 | -0.25 | 1.04 | -1.25 | 1.04 | -1.25 | -0.29 | -1.07 |
| 2018 | -0.55 | -0.94 | -3.38 | -0.94 | -3.38 | -1.34 | -2.10 |
| 2019 | -0.25 | -0.83 | -3.17 | -0.83 | -3.17 | -1.20 | -1.94 |
| 2020 | 0.22 | 2.51 | 1.13 | 2.51 | 1.13 | -0.47 | -0.92 |
| 2021 | -0.22 | -0.17 | -1.96 | -0.17 | -1.96 | 2.31 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 152% of the gross P&L (18% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.21% against 1.45%).
- Against the market: long side 1.57% a year (Sharpe 1.00), short side -0.10% (Sharpe -0.12; positive = its names lagged the market); long share 107%. Raw: long 9.39%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.52% | 0.49 | 0.31 |
| mid | 43% | 0.62% | 0.68 | 0.33 |
| high | 21% | 0.31% | 0.38 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOV@2004-01-02 | MOV | 0.070% | 4.8% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.063% | -4.4% | 2496 |
| GIII@2004-01-02 | GIII | 0.058% | 4.0% | 2517 |
| IDIX@2004-07-22 |  | 0.055% | 3.8% | 314 |
| PLUG@2004-01-02 | PLUG | 0.051% | 3.5% | 442 |
| SIGY@2004-01-02 | SIG | 0.046% | 3.2% | 2517 |
| GME@2004-01-02 | GME | 0.042% | 2.9% | 2285 |
| ATU@2004-01-02 | EPAC | -0.042% | -2.9% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.042% | 2.9% | 2517 |
| SM@2004-01-02 | SM | -0.042% | -2.9% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00270 | 229.0% | 0.6182% | 4.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00336 | 146.0% | 0.4912% | 3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00235 | 171.6% | 0.4040% | 2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00171 | 199.7% | 0.3423% | 2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00252 | 121.7% | 0.3069% | 2.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00293 | 92.4% | 0.2704% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 230.9% | 0.2670% | 1.8% |  |
| 2020-12-21 | EDIT@2016-02-03 | EDIT | 0.00876 | 29.9% | 0.2619% | 1.8% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00316 | 78.7% | 0.2484% | 1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00208 | 114.4% | 0.2383% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.06 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **3,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
