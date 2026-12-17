# r2_pr17_predicted_jump_premium__vol

As the main one on volume-only events (dv > 3 x its 63-session median).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 250% / 18% / 40% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.17% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.51 |
| residual Sharpe after momentum and reversal | 0.60 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.41 |
| rank IC x 100 | 0.26 | -0.08 |
| IC t-stat | 1.81 | -0.63 |
| P&L t-stat, gross, unsmoothed | 1.92 | 1.45 |
| Sharpe, gross, best-net half-life | 0.14 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.60** | 0.19 | -0.05 | 0.17 |
| unsmoothed (h0) | 0.64 | 0.60 | 0.19 | -0.05 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.15 | 0.37 | -0.09 | 0.00 | 0.28 | 0.64 | 0.05 | 0.40 | -0.07 | -0.26 | -0.42 | -0.42 | -0.19 | 0.39 | 0.65 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.64 | -2.40% | 3.51% | 27.9% |
| 2 | -0.67 | 0.52 | -1.46% | 2.35% | 18.7% |
| 5 | -0.58 | 0.33 | -1.29% | 1.76% | 14.0% |
| 10 | -0.56 | 0.15 | -1.27% | 1.36% | 10.8% |
| 20 | -0.42 | 0.10 | -1.01% | 0.99% | 7.8% |
| 40 | -0.26 | 0.11 | -0.66% | 0.70% | 5.5% |
| 60 | -0.18 | 0.14 | -0.47% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.18 | 0.17 | 0.22 | 0.16 | 0.13 | 0.03 | 0.05 | 0.01 | -0.04 | -0.02 | 0.05 | 0.10 | 0.13 | 0.19 | 0.24 | 0.19 | 0.19 | 0.18 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.98 | -1.11 | 0.98 | -1.11 | -0.02 | -0.46 |
| 2013 | 0.39 | 2.24 | -0.47 | 2.24 | -0.47 | -0.19 | -0.77 |
| 2014 | 0.74 | 0.87 | -1.70 | 0.87 | -1.70 | 0.44 | -0.09 |
| 2015 | 0.58 | 1.62 | -0.36 | 1.62 | -0.36 | 0.21 | -0.12 |
| 2016 | 0.08 | 1.36 | -0.68 | 1.36 | -0.68 | -1.11 | -1.45 |
| 2017 | 0.18 | 1.13 | -0.84 | 1.13 | -0.84 | 1.09 | 0.65 |
| 2018 | -0.05 | 0.93 | -1.20 | 0.93 | -1.20 | 0.71 | 0.36 |
| 2019 | 0.16 | -0.85 | -2.85 | -0.85 | -2.85 | -0.86 | -1.20 |
| 2020 | -0.17 | 0.82 | -0.26 | 0.82 | -0.26 | 1.05 | 0.83 |
| 2021 | 0.60 | -1.10 | -2.43 | -1.10 | -2.43 | -0.20 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: 250% of the gross P&L (18% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.20% against 1.36%).
- Against the market: long side 1.50% a year (Sharpe 0.65), short side -0.11% (Sharpe -0.10; positive = its names lagged the market); long share 108%. Raw: long 9.32%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.41% | -0.29 | 0.36 |
| mid | 58% | 0.80% | 0.63 | 0.35 |
| high | 71% | 0.97% | 0.83 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.175% | 12.8% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.087% | 6.4% | 985 |
| STRP@2013-08-01 |  | 0.078% | 5.7% | 382 |
| GIII@2004-01-02 | GIII | 0.068% | 5.0% | 2517 |
| GME@2004-01-02 | GME | 0.067% | 4.9% | 2285 |
| OMER@2009-10-08 | OMER | 0.056% | 4.1% | 1559 |
| NAV@2004-01-02 |  | 0.056% | 4.1% | 2411 |
| SGH@2017-05-24 | SGH | 0.056% | 4.1% | 720 |
| MGNX@2013-10-10 | MGNX | -0.052% | -3.8% | 1559 |
| XON@2013-08-08 |  | -0.050% | -3.7% | 1160 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00320 | 199.7% | 0.6396% | 4.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00422 | 151.2% | 0.6374% | 4.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00229 | 229.0% | 0.5247% | 3.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00356 | 108.0% | 0.3844% | 2.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00393 | 72.9% | 0.2863% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00189 | 145.0% | 0.2744% | 2.0% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00411 | 58.7% | 0.2409% | 1.8% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.00548 | 40.7% | 0.2226% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00164 | 130.0% | 0.2138% | 1.6% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00303 | -69.6% | -0.2107% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.15 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **3,558**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
