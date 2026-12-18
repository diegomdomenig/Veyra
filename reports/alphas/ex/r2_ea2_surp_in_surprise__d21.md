# r2_ea2_surp_in_surprise__d21

EA2: consensus EPS surprise over the close before the release less the firm's usual surprise (median of its previous 8, at least 4; else the median of all releases in the trailing 252 sessions), over EA1's scale (std of the previous 8 surprises), clipped at +-6, from the release's known session; linear decay over 21 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.09 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 362% / 22% / 192% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.33 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.87% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | -0.03 |
| residual Sharpe after momentum and reversal | -0.09 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.03 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 2.67 | 2.86 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.09 |
| Sharpe, gross, best-net half-life | -0.45 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.10 | **-0.09** | 0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.10 | -0.09 | 0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.08 | -0.04 | 0.02 | -0.06 | 0.16 | 0.08 | -0.15 | 0.13 | -0.04 | -0.04 | 0.03 | 0.06 | -0.01 | 0.10 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | -0.10 | -3.70% | 3.17% | 25.2% |
| 2 | -1.43 | -0.40 | -3.12% | 2.00% | 15.8% |
| 5 | -1.28 | -0.34 | -2.04% | 1.27% | 10.1% |
| 10 | -1.27 | -0.49 | -1.72% | 0.81% | 6.5% |
| 20 | -1.16 | -0.55 | -1.54% | 0.58% | 4.6% |
| 40 | -0.98 | -0.48 | -1.38% | 0.47% | 3.7% |
| 60 | -0.90 | -0.45 | -1.32% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.09 | 0.08 | 0.04 | 0.03 | 0.07 | 0.11 | 0.09 | 0.10 | 0.09 | 0.11 | 0.09 | 0.05 | 0.03 | 0.01 | -0.02 | 0.04 | -0.00 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -1.55 | -2.21 | -1.55 | -2.21 | -1.10 | -1.34 |
| 2013 | 0.20 | 0.27 | -1.27 | 0.27 | -1.27 | 0.10 | -0.53 |
| 2014 | 0.21 | 1.54 | -0.11 | 1.54 | -0.11 | -0.35 | -1.02 |
| 2015 | 0.33 | 1.15 | -0.39 | 1.15 | -0.39 | 0.28 | -0.31 |
| 2016 | 0.43 | 0.28 | -0.91 | 0.28 | -0.91 | -2.00 | -2.58 |
| 2017 | 0.26 | 1.59 | 0.12 | 1.59 | 0.12 | 0.40 | -0.22 |
| 2018 | 0.08 | 0.77 | -0.65 | 0.77 | -0.65 | -1.53 | -2.07 |
| 2019 | -0.12 | -1.64 | -2.93 | -1.64 | -2.93 | -1.82 | -2.37 |
| 2020 | -0.16 | -2.47 | -3.42 | -2.47 | -3.42 | -0.36 | -0.76 |
| 2021 | 0.31 | 1.19 | -0.13 | 1.19 | -0.13 | 1.51 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.10

- Top 1% of name-days: 362% of the gross P&L (22% of the absolute contributions); top 10 names: 192%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.31% against -0.29%).
- Against the market: long side 0.78% a year (Sharpe 0.30), short side -1.07% (Sharpe -0.38; positive = its names lagged the market); long share -267%. Raw: long 8.48%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -73% | 0.21% | 0.11 | 0.31 |
| mid | 89% | -0.25% | -0.15 | 0.31 |
| high | 84% | -0.24% | -0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.213% | 74.3% | 777 |
| SGH@2017-05-24 | SGH | -0.209% | 73.0% | 294 |
| SFIX@2017-11-17 | SFIX | -0.178% | 62.1% | 244 |
| MW@2004-01-02 | TLRD | -0.177% | 61.8% | 598 |
| AZZ@2004-01-02 | AZZ | -0.165% | 57.4% | 735 |
| CONN@2004-01-02 | CONN | 0.142% | -49.4% | 634 |
| ZUMZ@2005-05-06 | ZUMZ | 0.139% | -48.3% | 747 |
| PLCE@2004-01-02 | PLCE | -0.131% | 45.8% | 775 |
| STRP@2013-08-01 | STRP | 0.123% | -42.8% | 59 |
| WGO@2004-01-02 | WGO | 0.119% | -41.3% | 631 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.11964 | 17.6% | -2.1089% | 73.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01475 | 81.1% | -1.1959% | 41.7% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.04227 | 27.8% | -1.1743% | 41.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00764 | 151.2% | 1.1557% | -40.3% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | 0.03684 | 21.6% | 0.7950% | -27.7% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02921 | 24.8% | -0.7248% | 25.3% |  |
| 2016-01-12 | SHLM@2004-01-02 | SHLM | -0.04448 | 15.1% | -0.6706% | 23.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00928 | 64.4% | -0.5973% | 20.8% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.01769 | 32.9% | -0.5819% | 20.3% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03741 | -15.2% | 0.5679% | -19.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.13 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **22,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
