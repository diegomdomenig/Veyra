# r2_ea1_surp_firmz__cap2

EA1: consensus EPS surprise over the close before the release, scaled by the std of the firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; capped at +-2 (variant d), linear decay over 42 sessions, z-scored.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -219% / 17% / -44% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.10 |
| residual Sharpe after momentum and reversal | 0.22 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.34 |
| rank IC x 100 | 0.16 | 0.23 |
| IC t-stat | 2.67 | 2.99 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.30 |
| Sharpe, gross, best-net half-life | 0.29 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **0.22** | 0.17 | -0.04 | 0.16 |
| unsmoothed (h0) | 0.15 | 0.11 | 0.12 | -0.04 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.16 | -0.09 | 0.03 | -0.00 | -0.06 | 0.33 | 0.06 | 0.11 | 0.14 | -0.18 | -0.16 | -0.03 | -0.07 | 0.11 | 0.17 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.15 | -1.87% | 1.98% | 15.7% |
| 2 | -0.89 | -0.14 | -1.84% | 1.31% | 10.4% |
| 5 | -0.80 | -0.20 | -1.54% | 0.92% | 7.3% |
| 10 | -0.61 | -0.13 | -1.15% | 0.66% | 5.3% |
| 20 | -0.37 | 0.02 | -0.72% | 0.51% | 4.0% |
| 40 | -0.14 | 0.19 | -0.27% | 0.41% | 3.3% |
| 60 | -0.02 | 0.29 | -0.04% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.16 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.12 | 0.13 | 0.14 | 0.11 | 0.08 | 0.05 | 0.06 | 0.06 | 0.04 | 0.04 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -0.75 | -0.92 | -0.53 | -0.86 | -0.75 | -0.92 |
| 2013 | 0.22 | 0.55 | 0.04 | 2.44 | 1.03 | 0.55 | 0.04 |
| 2014 | 0.11 | 0.47 | -0.02 | 0.60 | -0.85 | 0.47 | -0.02 |
| 2015 | 0.53 | 2.03 | 1.68 | 2.63 | 1.44 | 2.03 | 1.68 |
| 2016 | 0.14 | -1.70 | -2.05 | -1.18 | -2.39 | -1.70 | -2.05 |
| 2017 | 0.37 | 1.27 | 0.89 | 1.73 | 0.26 | 1.27 | 0.89 |
| 2018 | 0.23 | 1.00 | 0.60 | 0.39 | -0.99 | 1.00 | 0.60 |
| 2019 | -0.35 | -1.29 | -1.70 | -2.80 | -4.10 | -1.29 | -1.70 |
| 2020 | 0.04 | 0.07 | -0.24 | -1.64 | -2.55 | 0.07 | -0.24 |
| 2021 | 0.46 | 2.73 | 2.41 | 2.17 | 0.98 | 2.73 | 2.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: -219% of the gross P&L (17% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.55% against 0.58%).
- Against the market: long side 0.65% a year (Sharpe 0.57), short side -0.09% (Sharpe -0.05; positive = its names lagged the market); long share 115%. Raw: long 8.32%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.39% | 0.35 | 0.33 |
| mid | 61% | 0.36% | 0.32 | 0.32 |
| high | -28% | -0.16% | -0.11 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.145% | -24.9% | 2302 |
| PEGA@2004-01-02 | PEGA | -0.135% | -23.2% | 2409 |
| MODI@2004-01-02 | MOD | 0.110% | 18.8% | 1966 |
| APOL@2004-01-02 |  | -0.105% | -18.0% | 1176 |
| AVII@2004-01-02 | SRPT | 0.084% | 14.4% | 2328 |
| STMP@2004-01-02 |  | 0.069% | 11.8% | 2332 |
| SGMS@2004-01-02 | SGMS | -0.068% | -11.7% | 2366 |
| OCZ@2010-04-23 | OCZ | -0.061% | -10.5% | 57 |
| CWEI@2004-01-02 |  | -0.053% | -9.2% | 1197 |
| OSG@2004-01-02 | OSG | 0.049% | 8.3% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.14381 | 17.6% | -2.5351% | -43.5% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.09709 | -15.2% | 1.4738% | 25.3% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.11246 | 11.0% | -1.2364% | -21.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00549 | 199.7% | 1.0967% | 18.8% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.13284 | 7.6% | -1.0120% | -17.4% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.13504 | 7.3% | -0.9895% | -17.0% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.12851 | -6.8% | 0.8740% | 15.0% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.19747 | -4.0% | -0.7956% | -13.7% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.12343 | -6.0% | 0.7446% | 12.8% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.10310 | 7.2% | -0.7421% | -12.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -145% of the gross P&L (19% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.29% against 0.34%).
- Against the market: long side 1.40% a year (Sharpe 0.74), short side -1.07% (Sharpe -0.48; positive = its names lagged the market); long share 426%. Raw: long 9.08%, short -8.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -61% | -0.21% | -0.16 | 0.32 |
| mid | 41% | 0.14% | 0.10 | 0.31 |
| high | 120% | 0.41% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.261% | -75.7% | 1550 |
| AVII@2004-01-02 | SRPT | 0.216% | 62.7% | 1513 |
| MODI@2004-01-02 | MOD | 0.106% | 30.9% | 1169 |
| WOR@2004-01-02 | WOR | 0.099% | 28.8% | 1470 |
| APOL@2004-01-02 |  | -0.094% | -27.3% | 748 |
| PEGA@2004-01-02 | PEGA | -0.091% | -26.5% | 1490 |
| MJES@2005-01-26 | PTE | 0.078% | 22.7% | 157 |
| SIG@2004-11-16 | SIG | 0.068% | 19.7% | 1526 |
| MW@2004-01-02 | TLRD | -0.066% | -19.1% | 1194 |
| THO@2004-01-02 | THO | -0.063% | -18.4% | 1611 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.18651 | 17.6% | -3.2877% | -95.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01181 | 199.7% | 2.3580% | 68.6% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.13372 | 7.3% | -0.9798% | -28.5% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.05869 | -15.2% | 0.8909% | 25.9% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.11634 | 7.6% | -0.8863% | -25.8% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.07370 | 11.0% | -0.8103% | -23.6% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.19747 | -4.0% | -0.7956% | -23.1% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.13527 | -5.5% | 0.7484% | 21.8% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.10633 | -6.8% | 0.7231% | 21.0% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.18651 | 3.8% | 0.7161% | 20.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.15 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **12,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
