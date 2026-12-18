# r2_fc22_profit_crossing__mid

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 120 sessions; only events in the middle third of the universe by market cap (previous session); other names 0; no position on sessions with fewer than 30 such events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.03 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -389% / 43% / -51% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0070 / -1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 5.6% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.72% / 1.78% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.14 |
| residual Sharpe after momentum and reversal | -0.03 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.11 |
| rank IC x 100 | -0.14 | 0.02 |
| IC t-stat | -0.71 | 0.15 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.41 |
| Sharpe, gross, best-net half-life | 0.02 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.21 |
| best-net half-life | 2 | 2 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **-0.03** | 0.18 | 0.03 | 0.07 |
| unsmoothed (h0) | 0.10 | -0.03 | 0.18 | 0.03 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | 0.13 | -0.08 | 0.08 | -0.06 | 0.24 | -0.06 | 0.09 | 0.02 | -0.11 | -0.16 | -0.16 | -0.19 | 0.14 | 0.13 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.10 | -1.04% | 1.13% | 8.9% |
| 2 | -0.30 | 0.02 | -0.88% | 0.70% | 5.6% |
| 5 | -0.43 | -0.17 | -1.27% | 0.53% | 4.2% |
| 10 | -0.60 | -0.36 | -1.74% | 0.45% | 3.6% |
| 20 | -0.69 | -0.45 | -1.90% | 0.40% | 3.2% |
| 40 | -0.68 | -0.44 | -1.73% | 0.36% | 2.9% |
| 60 | -0.62 | -0.37 | -1.47% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.05 | -0.05 | -0.00 | 0.07 | 0.05 | 0.03 | 0.02 | 0.04 | 0.04 | -0.01 | -0.03 | -0.01 | 0.01 | 0.09 | 0.09 | 0.08 | 0.11 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.75 | -0.04 | -0.50 | -0.04 | -0.50 | -0.02 | -0.35 |
| 2013 | -0.11 | 0.84 | 0.31 | 0.84 | 0.31 | 0.81 | 0.45 |
| 2014 | -0.04 | 1.10 | 0.57 | 1.10 | 0.57 | 0.94 | 0.54 |
| 2015 | -0.82 | -1.42 | -1.88 | -1.42 | -1.88 | -1.65 | -1.99 |
| 2016 | 0.05 | 0.67 | 0.22 | 0.67 | 0.22 | -0.08 | -0.39 |
| 2017 | -0.25 | -1.02 | -1.51 | -1.02 | -1.51 | -0.84 | -1.19 |
| 2018 | -0.71 | -1.07 | -1.58 | -1.07 | -1.58 | -1.33 | -1.71 |
| 2019 | -0.36 | 0.72 | 0.30 | 0.72 | 0.30 | 1.12 | 0.84 |
| 2020 | -0.37 | 1.50 | 1.12 | 1.50 | 1.12 | 1.41 | 1.13 |
| 2021 | 1.83 | -0.70 | -1.16 | -0.70 | -1.16 | -0.62 | -0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -389% of the gross P&L (43% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.22% against 0.31%).
- Against the market: long side -1.85% a year (Sharpe -0.70), short side 2.18% (Sharpe 0.70; positive = its names lagged the market); long share -546%. Raw: long 4.93%, short -4.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 293% | 0.92% | 0.42 | 0.23 |
| mid | -290% | -0.91% | -0.28 | 0.43 |
| high | 96% | 0.30% | 0.16 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.209% | 66.7% | 2275 |
| ARIA@2004-01-02 |  | 0.170% | 54.5% | 1154 |
| GME@2004-01-02 | GME | -0.161% | -51.3% | 2046 |
| MUR@2004-01-02 | MUR | 0.148% | 47.4% | 2275 |
| PPC@2009-12-29 | PPC | -0.144% | -46.1% | 2252 |
| SBGI@2004-01-02 | SBGI | 0.143% | 45.7% | 2275 |
| TERP@2014-07-18 |  | -0.141% | -45.1% | 1131 |
| DYN@2012-10-03 |  | -0.135% | -43.2% | 976 |
| FGEN@2014-11-14 | FGEN | -0.128% | -40.8% | 1385 |
| CVI@2007-10-23 | CVI | -0.123% | -39.2% | 2275 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01453 | 72.9% | 1.0585% | 33.9% |  |
| 2016-06-01 | DWRE@2012-03-15 | DWRE | 0.01553 | 55.9% | 0.8680% | 27.8% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.01550 | 44.0% | -0.6823% | -21.8% |  |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | 0.01432 | -43.0% | -0.6159% | -19.7% |  |
| 2021-07-20 | SWI@2018-10-19 | SWI | -0.01537 | -39.7% | 0.6103% | 19.5% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01339 | 43.4% | 0.5819% | 18.6% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.01582 | -36.4% | -0.5756% | -18.4% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.01195 | -46.9% | 0.5598% | 17.9% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | -0.01207 | -42.5% | 0.5129% | 16.4% |  |
| 2016-03-07 | SCOR@2007-06-27 | SCOR | 0.01514 | -33.6% | -0.5084% | -16.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.06 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **68,175**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
