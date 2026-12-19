# r2_an57_bk_skill_rc__d63

As main, DECAY over 63 sessions.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 14% / -0% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.24 |
| residual Sharpe after momentum and reversal | 0.25 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.35 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 1.65 | 2.07 |
| P&L t-stat, gross, unsmoothed | 1.03 | 0.81 |
| Sharpe, gross, best-net half-life | 0.26 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.23 |
| best-net half-life | 2 | 2 |
| style R² | 0.12 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.25** | 0.11 | -0.02 | 0.05 |
| unsmoothed (h0) | 0.30 | 0.25 | 0.11 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.08 | 0.08 | 0.02 | -0.02 | -0.12 | 0.23 | -0.03 | 0.07 | -0.02 | -0.10 | -0.11 | -0.12 | -0.06 | 0.02 | 0.12 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.30 | -0.79% | 1.23% | 9.8% |
| 2 | -0.27 | 0.26 | -0.58% | 0.91% | 7.2% |
| 5 | -0.28 | 0.20 | -0.59% | 0.76% | 6.1% |
| 10 | -0.36 | 0.09 | -0.72% | 0.65% | 5.1% |
| 20 | -0.39 | 0.03 | -0.73% | 0.53% | 4.2% |
| 40 | -0.36 | 0.04 | -0.61% | 0.43% | 3.4% |
| 60 | -0.31 | 0.08 | -0.51% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.09 | 0.09 | 0.06 | 0.06 | 0.04 | 0.03 | 0.04 | 0.03 | 0.05 | 0.01 | 0.00 | -0.00 | 0.01 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.98 | 0.38 | 0.98 | 0.38 | 1.07 | 0.59 |
| 2013 | 0.27 | 2.51 | 1.71 | 2.51 | 1.71 | 2.02 | 1.37 |
| 2014 | 0.01 | 1.38 | 0.61 | 1.38 | 0.61 | 1.25 | 0.63 |
| 2015 | 0.09 | 1.12 | 0.40 | 1.12 | 0.40 | 0.65 | 0.07 |
| 2016 | 0.09 | -0.87 | -1.61 | -0.87 | -1.61 | -0.87 | -1.46 |
| 2017 | 0.17 | 0.30 | -0.45 | 0.30 | -0.45 | 0.50 | -0.10 |
| 2018 | -0.14 | -1.38 | -2.05 | -1.38 | -2.05 | -0.86 | -1.42 |
| 2019 | 0.04 | 0.44 | -0.18 | 0.44 | -0.18 | 0.42 | -0.10 |
| 2020 | 0.14 | -0.49 | -1.00 | -0.49 | -1.00 | -0.96 | -1.39 |
| 2021 | 0.05 | -0.09 | -0.61 | -0.09 | -0.61 | 0.22 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: -25% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.87% against 0.69%).
- Against the market: long side 0.92% a year (Sharpe 0.53), short side -0.23% (Sharpe -0.12; positive = its names lagged the market); long share 134%. Raw: long 8.79%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.29% | 0.28 | 0.16 |
| mid | 39% | 0.27% | 0.20 | 0.31 |
| high | 18% | 0.13% | 0.08 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XEC@2004-01-02 |  | 0.138% | 20.0% | 1452 |
| APA@2004-01-02 | APA | -0.118% | -17.2% | 1184 |
| GME@2004-01-02 | GME | -0.098% | -14.2% | 888 |
| GEOY@2006-09-14 | GEOY | -0.093% | -13.4% | 176 |
| FOLD@2007-05-31 | FOLD | 0.091% | 13.2% | 426 |
| SPWRA@2008-09-30 | SPWR | 0.080% | 11.6% | 1046 |
| DK@2006-05-04 | DK | -0.079% | -11.4% | 1349 |
| GPRO@2014-06-26 | GPRO | 0.077% | 11.2% | 420 |
| FSLR@2006-11-17 | FSLR | 0.076% | 11.0% | 1443 |
| URBN@2004-01-02 | URBN | -0.075% | -10.9% | 1666 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00662 | 97.6% | -0.6466% | -9.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00366 | 134.8% | -0.4933% | -7.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00883 | 54.5% | -0.4812% | -7.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00438 | 106.0% | 0.4640% | 6.7% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00743 | -53.9% | -0.4002% | -5.8% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00744 | -53.5% | 0.3982% | 5.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00289 | 130.4% | -0.3772% | -5.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00530 | 70.0% | 0.3709% | 5.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00390 | 92.7% | -0.3619% | -5.3% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00565 | 62.4% | 0.3526% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.07 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **93,571**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
