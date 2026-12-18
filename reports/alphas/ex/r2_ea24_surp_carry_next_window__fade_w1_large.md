# r2_ea24_surp_carry_next_window__fade_w1_large

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; minus EA1's SZ in W(1) (mostly the reaction rows), more liquid half (63-session dollar volume rank through t-1): the next reaction reverses the last surprise (Milian 2015).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 22% / 7% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -2.62 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 38.0% |
| cost-model cost a year | 24.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.46% / 2.80% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.42.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.42 |
| residual Sharpe after momentum and reversal | 0.75 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.42 |
| rank IC x 100 | 0.09 | 0.02 |
| IC t-stat | 1.14 | 0.21 |
| P&L t-stat, gross, unsmoothed | 2.40 | 1.39 |
| Sharpe, gross, best-net half-life | 0.71 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.75** | -0.10 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.71 | 0.75 | -0.10 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.02 | 0.02 | 0.04 | -0.02 | -0.00 | -0.07 | 0.00 | 0.00 | 0.01 | 0.03 | 0.01 | 0.01 | 0.03 | -0.02 | 0.01 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.71 | 0.32% | 4.79% | 38.0% |
| 2 | -0.41 | 0.09 | -2.02% | 2.32% | 18.4% |
| 5 | -0.62 | -0.06 | -1.99% | 1.65% | 13.1% |
| 10 | -0.72 | -0.18 | -2.13% | 1.41% | 11.2% |
| 20 | -0.99 | -0.62 | -1.96% | 0.53% | 4.2% |
| 40 | -0.87 | -0.54 | -1.60% | 0.40% | 3.2% |
| 60 | -0.79 | -0.48 | -1.45% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.03 | 0.04 | -0.05 | -0.12 | 0.02 | -0.01 | -0.02 | -0.04 | -0.07 | -0.21 | -0.18 | -0.18 | -0.15 | -0.15 | -0.21 | -0.18 | -0.19 | -0.10 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.38 | -0.25 | -0.76 | -0.25 | -0.76 | -0.25 | -0.76 |
| 2014 | -0.09 | 1.04 | 0.23 | 1.04 | 0.23 | 1.04 | 0.23 |
| 2015 | 0.09 | 0.56 | -0.25 | 0.56 | -0.25 | 0.56 | -0.25 |
| 2016 | 0.54 | 0.19 | -0.58 | 0.19 | -0.58 | 0.19 | -0.58 |
| 2017 | 0.23 | 1.37 | 0.67 | 1.37 | 0.67 | 1.37 | 0.67 |
| 2018 | 0.17 | 1.20 | 0.47 | 1.20 | 0.47 | 1.20 | 0.47 |
| 2019 | -0.12 | 0.01 | -0.79 | 0.01 | -0.79 | 0.01 | -0.79 |
| 2020 | 0.17 | 1.18 | 0.60 | 1.18 | 0.60 | 1.18 | 0.60 |
| 2021 | -0.13 | 0.68 | -0.16 | 0.68 | -0.16 | 0.68 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 66% of the gross P&L (22% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 4.81% against 5.20%).
- Against the market: long side 2.46% a year (Sharpe 0.43), short side 2.80% (Sharpe 0.47; positive = its names lagged the market); long share 47%. Raw: long 5.99%, short -0.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -7% | -0.36% | -0.08 | 0.11 |
| high | 107% | 5.56% | 0.91 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPLK@2012-04-19 | SPLK | 0.521% | 10.0% | 65 |
| NVDA@2004-01-02 | NVDA | -0.521% | -10.0% | 85 |
| SFIX@2017-11-17 | SFIX | 0.443% | 8.5% | 1 |
| FOSL@2004-01-02 | FOSL | 0.431% | 8.3% | 48 |
| ATHN@2007-09-20 |  | 0.430% | 8.3% | 88 |
| COTY@2013-06-13 | COTY | 0.353% | 6.8% | 42 |
| SINA@2004-01-02 | SINA | -0.333% | -6.4% | 57 |
| SLXP@2004-01-02 | SLXP | -0.331% | -6.4% | 13 |
| SPWRA@2008-09-30 | SPWR | -0.326% | -6.3% | 72 |
| BBY@2004-01-02 | BBY | -0.304% | -5.8% | 26 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | NVDA@2004-01-02 | NVDA | -0.17007 | 29.8% | -5.0692% | -9.8% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.11287 | 39.2% | 4.4292% | 8.5% |  |
| 2020-05-27 | STNE@2018-10-25 | STNE | 0.11895 | 27.4% | 3.2567% | 6.3% |  |
| 2020-05-15 | FTCH@2018-09-21 | FTCH | -0.27977 | -11.3% | 3.1516% | 6.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.04522 | 62.5% | 2.8279% | 5.4% |  |
| 2020-05-14 | WIX@2013-11-06 | WIX | -0.18542 | 14.1% | -2.6095% | -5.0% |  |
| 2016-08-10 | SPWRA@2008-09-30 | SPWR | 0.08624 | -30.2% | -2.6082% | -5.0% |  |
| 2020-05-29 | ZS@2018-03-16 | ZS | -0.08646 | 29.4% | -2.5425% | -4.9% |  |
| 2021-12-02 | OKTA@2017-04-07 | OKTA | -0.20510 | 11.7% | -2.3919% | -4.6% |  |
| 2020-08-11 | GEB@2004-01-02 | INO | 0.09860 | -23.0% | -2.2690% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.00 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **62,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
