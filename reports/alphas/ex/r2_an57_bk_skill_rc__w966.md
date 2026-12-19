# r2_an57_bk_skill_rc__w966

As main with the skill window 966 sessions (the catalogue's longer-memory variant: the longest window that keeps the score, with its 42-session decay, inside the 1,008-session cap).

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 14% / -10% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 9.7% |
| cost-model cost a year | 3.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.34 |
| residual Sharpe after momentum and reversal | 0.41 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.48 |
| rank IC x 100 | 0.11 | 0.18 |
| IC t-stat | 2.34 | 3.66 |
| P&L t-stat, gross, unsmoothed | 1.50 | 1.17 |
| Sharpe, gross, best-net half-life | 0.36 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.41** | 0.09 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.44 | 0.41 | 0.09 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.08 | 0.09 | 0.00 | -0.00 | -0.11 | 0.18 | -0.03 | 0.06 | -0.02 | -0.08 | -0.10 | -0.09 | -0.05 | 0.02 | 0.08 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.44 | -0.85% | 1.74% | 13.8% |
| 2 | -0.24 | 0.36 | -0.60% | 1.23% | 9.7% |
| 5 | -0.24 | 0.28 | -0.57% | 0.98% | 7.8% |
| 10 | -0.35 | 0.13 | -0.76% | 0.79% | 6.3% |
| 20 | -0.41 | 0.03 | -0.80% | 0.61% | 4.8% |
| 40 | -0.39 | 0.02 | -0.68% | 0.47% | 3.7% |
| 60 | -0.36 | 0.04 | -0.60% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.05 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.06 | 0.08 | 0.08 | 0.07 | 0.08 | 0.03 | 0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.86 | 0.13 | 0.86 | 0.13 | 0.80 | 0.22 |
| 2013 | 0.31 | 2.95 | 2.00 | 2.95 | 2.00 | 2.37 | 1.64 |
| 2014 | -0.02 | 1.58 | 0.67 | 1.58 | 0.67 | 1.21 | 0.50 |
| 2015 | 0.05 | 1.47 | 0.68 | 1.47 | 0.68 | 0.90 | 0.29 |
| 2016 | 0.22 | -0.23 | -1.09 | -0.23 | -1.09 | -0.44 | -1.09 |
| 2017 | 0.16 | 0.87 | 0.00 | 0.87 | 0.00 | 1.02 | 0.33 |
| 2018 | -0.16 | -1.44 | -2.25 | -1.44 | -2.25 | -0.88 | -1.51 |
| 2019 | 0.04 | -0.94 | -1.71 | -0.94 | -1.71 | -0.81 | -1.44 |
| 2020 | 0.30 | 0.15 | -0.46 | 0.15 | -0.46 | -0.30 | -0.77 |
| 2021 | 0.22 | -0.01 | -0.61 | -0.01 | -0.61 | 0.39 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -25% of the gross P&L (14% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.41% against 1.14%).
- Against the market: long side 1.23% a year (Sharpe 0.62), short side -0.09% (Sharpe -0.04; positive = its names lagged the market); long share 108%. Raw: long 9.12%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.31% | 0.23 | 0.16 |
| mid | 32% | 0.37% | 0.22 | 0.31 |
| high | 41% | 0.47% | 0.25 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XEC@2004-01-02 |  | 0.152% | 13.3% | 1175 |
| FOLD@2007-05-31 | FOLD | 0.145% | 12.7% | 300 |
| GEOY@2006-09-14 | GEOY | -0.119% | -10.4% | 155 |
| APA@2004-01-02 | APA | -0.114% | -9.9% | 855 |
| URBN@2004-01-02 | URBN | -0.100% | -8.7% | 1110 |
| FSLR@2006-11-17 | FSLR | 0.097% | 8.5% | 1185 |
| GME@2004-01-02 | GME | -0.093% | -8.1% | 636 |
| ENPH@2012-03-30 | ENPH | -0.091% | -8.0% | 409 |
| SPWRA@2008-09-30 | SPWR | 0.090% | 7.8% | 784 |
| DK@2006-05-04 | DK | -0.079% | -6.9% | 1103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01156 | -53.5% | 0.6190% | 5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00442 | 134.8% | -0.5954% | -5.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01053 | 54.5% | -0.5733% | -5.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00421 | 130.4% | -0.5489% | -4.8% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00838 | 62.4% | 0.5227% | 4.6% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00705 | 70.0% | 0.4936% | 4.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00491 | 87.0% | -0.4269% | -3.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00454 | 92.7% | -0.4212% | -3.7% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | -0.00977 | 41.6% | -0.4062% | -3.6% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00644 | 60.2% | 0.3878% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.13 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **93,417**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
