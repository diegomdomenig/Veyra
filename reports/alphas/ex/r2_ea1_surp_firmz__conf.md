# r2_ea1_surp_firmz__conf

EA1 main score on releases whose 15:30 announcement reaction has the surprise's sign (the market agreed but has not finished).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -244% / 15% / -11% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.81 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 4.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | -0.06 |
| residual Sharpe after momentum and reversal | 0.25 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.36 |
| rank IC x 100 | 0.32 | 0.36 |
| IC t-stat | 4.64 | 4.90 |
| P&L t-stat, gross, unsmoothed | 0.11 | -0.18 |
| Sharpe, gross, best-net half-life | 0.33 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.25** | 0.20 | -0.04 | 0.26 |
| unsmoothed (h0) | 0.04 | -0.01 | 0.14 | -0.05 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.18 | -0.08 | 0.02 | 0.00 | -0.08 | 0.43 | 0.07 | 0.12 | 0.18 | -0.22 | -0.22 | -0.04 | -0.12 | 0.14 | 0.27 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.04 | -2.13% | 1.98% | 15.7% |
| 2 | -1.01 | -0.23 | -1.95% | 1.27% | 10.1% |
| 5 | -0.82 | -0.21 | -1.49% | 0.87% | 6.9% |
| 10 | -0.63 | -0.15 | -1.13% | 0.63% | 5.0% |
| 20 | -0.41 | -0.01 | -0.75% | 0.49% | 3.9% |
| 40 | -0.13 | 0.22 | -0.24% | 0.40% | 3.2% |
| 60 | 0.00 | 0.33 | 0.01% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.29 | 0.26 | 0.27 | 0.27 | 0.29 | 0.29 | 0.28 | 0.26 | 0.28 | 0.24 | 0.23 | 0.23 | 0.22 | 0.22 | 0.19 | 0.17 | 0.18 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.33 | -0.52 | -0.62 | -1.13 | -0.33 | -0.52 |
| 2013 | 0.32 | 0.38 | -0.10 | 2.17 | 0.83 | 0.38 | -0.10 |
| 2014 | 0.21 | 0.52 | 0.08 | 0.53 | -0.81 | 0.52 | 0.08 |
| 2015 | 0.80 | 1.18 | 0.82 | 2.60 | 1.41 | 1.18 | 0.82 |
| 2016 | 0.42 | -1.56 | -1.92 | -0.29 | -1.51 | -1.56 | -1.92 |
| 2017 | 0.45 | 0.83 | 0.46 | 0.14 | -1.15 | 0.83 | 0.46 |
| 2018 | 0.26 | 1.49 | 1.10 | -1.10 | -2.23 | 1.49 | 1.10 |
| 2019 | -0.08 | -1.49 | -1.88 | -2.20 | -3.43 | -1.49 | -1.88 |
| 2020 | 0.08 | 0.32 | 0.03 | -1.77 | -2.64 | 0.32 | 0.03 |
| 2021 | 0.64 | 2.27 | 1.96 | 2.15 | 1.06 | 2.27 | 1.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -244% of the gross P&L (15% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.64% against 0.61%).
- Against the market: long side 0.83% a year (Sharpe 0.79), short side -0.23% (Sharpe -0.19; positive = its names lagged the market); long share 140%. Raw: long 8.55%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.24% | 0.25 | 0.32 |
| mid | 96% | 0.58% | 0.59 | 0.32 |
| high | -36% | -0.22% | -0.21 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APOL@2004-01-02 |  | -0.160% | -26.3% | 1176 |
| SONC@2004-01-02 |  | 0.091% | 15.0% | 1640 |
| WOR@2004-01-02 | WOR | 0.071% | 11.6% | 2393 |
| AVAV@2007-01-23 | AVAV | -0.063% | -10.4% | 2394 |
| MGNX@2013-10-10 | MGNX | 0.055% | 9.0% | 1613 |
| SGMS@2004-01-02 | SGMS | -0.053% | -8.6% | 2366 |
| OCZ@2010-04-23 | OCZ | -0.045% | -7.4% | 57 |
| MNK@2013-07-01 | MNK | -0.044% | -7.3% | 1276 |
| STMP@2004-01-02 |  | 0.042% | 6.9% | 2267 |
| CMN@2004-01-02 |  | 0.042% | 6.8% | 2269 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.06552 | -15.2% | 0.9945% | 16.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.06849 | 11.0% | -0.7530% | -12.4% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.07369 | -9.4% | -0.6909% | -11.4% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.06762 | 7.2% | -0.4868% | -8.0% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01579 | 30.1% | -0.4760% | -7.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00200 | 230.9% | 0.4621% | 7.6% |  |
| 2012-07-10 | NAV@2004-01-02 | NAV | -0.06055 | -7.3% | 0.4400% | 7.3% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01734 | 23.0% | -0.3993% | -6.6% |  |
| 2012-06-26 | SONC@2004-01-02 | SONC | 0.14054 | 2.6% | 0.3619% | 6.0% |  |
| 2012-06-29 | COO@2004-01-02 | COO | -0.11473 | 3.1% | -0.3605% | -5.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -1665% of the gross P&L (15% of the absolute contributions); top 10 names: -282%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.19% against 0.08%).
- Against the market: long side 1.12% a year (Sharpe 0.67), short side -1.07% (Sharpe -0.58; positive = its names lagged the market); long share 2094%. Raw: long 8.85%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -510% | -0.40% | -0.32 | 0.32 |
| mid | 62% | 0.05% | 0.04 | 0.32 |
| high | 547% | 0.43% | 0.33 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WOR@2004-01-02 | WOR | 0.143% | 181.4% | 988 |
| APOL@2004-01-02 |  | -0.119% | -150.5% | 412 |
| RECN@2004-01-02 | RGP | -0.078% | -98.9% | 882 |
| MIK@2014-06-27 |  | 0.066% | 83.6% | 584 |
| AVAV@2007-01-23 | AVAV | -0.064% | -81.2% | 1064 |
| AZZ@2004-01-02 | AZZ | -0.061% | -76.8% | 781 |
| NAV@2004-01-02 | NAV | -0.059% | -75.5% | 1028 |
| EV@2004-01-02 | EV | 0.055% | 69.8% | 882 |
| PLAB@2004-01-02 | PLAB | -0.054% | -68.2% | 520 |
| HRB@2004-01-02 | HRB | -0.052% | -65.4% | 866 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04698 | -15.2% | 0.7131% | 90.6% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.06212 | 11.0% | -0.6830% | -86.8% |  |
| 2012-07-10 | XRTX@2004-06-24 | XRTX | 0.08437 | -7.7% | -0.6490% | -82.5% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.09046 | 6.7% | 0.6034% | 76.7% |  |
| 2012-07-06 | XRTX@2004-06-24 | XRTX | 0.08233 | 6.0% | 0.4917% | 62.5% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.03473 | -13.8% | 0.4776% | 60.7% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.06301 | 7.2% | -0.4536% | -57.6% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00884 | 48.1% | 0.4256% | 54.1% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.04529 | -9.4% | -0.4246% | -54.0% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01627 | 23.0% | -0.3745% | -47.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.34 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **13,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
