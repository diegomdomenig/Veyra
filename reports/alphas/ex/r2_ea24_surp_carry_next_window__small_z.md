# r2_ea24_surp_carry_next_window__small_z

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(3), less liquid half (63-session dollar volume rank through t-1), z-scored.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.69 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 20% / 39% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 3.3% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.91% / -0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.65 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.48 |
| residual Sharpe after momentum and reversal | 0.69 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.67 |
| rank IC x 100 | -0.01 | 0.11 |
| IC t-stat | -0.11 | 1.90 |
| P&L t-stat, gross, unsmoothed | 0.93 | 1.51 |
| Sharpe, gross, best-net half-life | 0.71 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.69** | 0.14 | -0.04 | 0.08 |
| unsmoothed (h0) | 0.30 | 0.29 | -0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | -0.01 | 0.02 | -0.02 | -0.03 | 0.24 | 0.03 | 0.11 | 0.04 | -0.15 | -0.15 | -0.03 | -0.13 | 0.10 | 0.08 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.30 | -1.30% | 4.12% | 32.7% |
| 2 | -0.10 | 0.20 | -0.85% | 2.44% | 19.3% |
| 5 | -0.28 | 0.13 | -1.20% | 1.60% | 12.7% |
| 10 | 0.08 | 0.49 | 0.25% | 1.08% | 8.6% |
| 20 | 0.25 | 0.57 | 0.63% | 0.61% | 4.9% |
| 40 | 0.38 | 0.67 | 0.89% | 0.47% | 3.7% |
| 60 | 0.44 | 0.71 | 1.01% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.08 | 0.08 | 0.01 | -0.04 | -0.05 | -0.04 | -0.04 | 0.01 | -0.06 | 0.02 | 0.04 | 0.06 | 0.05 | 0.10 | 0.10 | 0.02 | 0.04 | 0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.41 | 0.73 | 0.58 | 0.36 | 0.08 | 0.73 | 0.58 |
| 2014 | 0.12 | 0.36 | 0.03 | 0.18 | -0.23 | 0.36 | 0.03 |
| 2015 | -0.23 | 1.14 | 0.83 | -0.98 | -1.48 | 1.14 | 0.83 |
| 2016 | 0.02 | -0.75 | -1.06 | -0.10 | -0.55 | -0.75 | -1.06 |
| 2017 | -0.07 | 1.51 | 1.21 | 0.23 | -0.29 | 1.51 | 1.21 |
| 2018 | -0.12 | 0.61 | 0.25 | 0.72 | 0.21 | 0.61 | 0.25 |
| 2019 | -0.30 | -0.23 | -0.57 | 0.20 | -0.19 | -0.23 | -0.57 |
| 2020 | 0.45 | 1.30 | 1.04 | 1.54 | 1.05 | 1.30 | 1.04 |
| 2021 | -0.02 | 2.00 | 1.69 | 1.16 | 0.47 | 2.00 | 1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: 28% of the gross P&L (20% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.53% against 1.63%).
- Against the market: long side 1.91% a year (Sharpe 0.88), short side -0.27% (Sharpe -0.12; positive = its names lagged the market); long share 117%. Raw: long 7.65%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | 1.95% | 0.96 | 0.53 |
| mid | -18% | -0.29% | -0.21 | 0.28 |
| high | -2% | -0.03% | -0.19 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AF@2004-01-02 |  | 0.169% | 10.3% | 1021 |
| OSUR@2004-01-02 | OSUR | 0.149% | 9.1% | 1176 |
| LPSN@2004-01-02 | LPSN | -0.128% | -7.8% | 2056 |
| ADPT@2014-06-25 | ADPT | 0.096% | 5.9% | 115 |
| LJPC@2004-01-02 | LJPC | 0.096% | 5.8% | 450 |
| RUBI@2014-04-02 | MGNI | -0.092% | -5.6% | 877 |
| IIVI@2004-01-02 | IIVI | 0.090% | 5.5% | 2066 |
| RDEN@2004-01-02 | RDEN | 0.088% | 5.4% | 570 |
| PTCT@2013-06-20 | PTCT | 0.087% | 5.3% | 1476 |
| CLVS@2011-11-16 | CLVS | 0.086% | 5.3% | 1200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-17 | AF@2004-01-02 | AF | 0.35453 | 2.9% | 1.0245% | 6.3% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.02581 | -28.2% | -0.7275% | -4.5% |  |
| 2013-10-23 | USNA@2004-01-02 | USNA | 0.04417 | -13.7% | -0.6059% | -3.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00302 | 193.5% | 0.5843% | 3.6% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | 0.02993 | 18.4% | 0.5505% | 3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00237 | 230.9% | 0.5463% | 3.3% |  |
| 2020-03-09 | ACMR@2017-11-03 | ACMR | 0.03313 | -15.7% | -0.5192% | -3.2% |  |
| 2013-12-12 | UNS@2004-01-02 | UNS | 0.01768 | 28.6% | 0.5054% | 3.1% |  |
| 2013-10-24 | TCBI@2004-01-02 | TCBI | -0.03968 | 12.4% | -0.4939% | -3.0% |  |
| 2020-03-23 | ACMR@2017-11-03 | ACMR | 0.02625 | 18.8% | 0.4936% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 109% of the gross P&L (28% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 2.25% against 2.92%).
- Against the market: long side 0.53% a year (Sharpe 0.07), short side 2.43% (Sharpe 0.33; positive = its names lagged the market); long share 18%. Raw: long 3.76%, short -0.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 2.65% | 0.32 | 0.27 |
| mid | 9% | 0.27% | 0.05 | 0.13 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.936% | 32.0% | 28 |
| FRAN@2011-07-22 | FRAN | 0.863% | 29.5% | 12 |
| ZAGG@2009-11-10 | ZAGG | -0.785% | -26.9% | 61 |
| ASPS@2009-08-10 | ASPS | -0.728% | -24.9% | 115 |
| IRF@2004-01-02 | IRF | 0.636% | 21.7% | 18 |
| ADPT@2014-06-25 | ADPT | 0.506% | 17.3% | 26 |
| FOSL@2004-01-02 | FOSL | 0.460% | 15.7% | 40 |
| ACMR@2017-11-03 | ACMR | -0.432% | -14.8% | 34 |
| VREX@2017-01-30 | VREX | 0.390% | 13.3% | 44 |
| SCSC@2004-01-02 | SCSC | 0.386% | 13.2% | 134 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.15996 | -54.4% | -8.7034% | -29.8% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.13625 | 47.2% | 6.4331% | 22.0% |  |
| 2019-12-05 | DLTH@2015-11-20 | DLTH | -0.17402 | 24.6% | -4.2781% | -14.7% |  |
| 2020-03-12 | OSTK@2004-01-02 | OSTK | -0.15996 | -24.9% | 3.9815% | 13.6% |  |
| 2020-03-06 | ASPS@2009-08-10 | ASPS | 0.14003 | -27.7% | -3.8769% | -13.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.06615 | -57.4% | 3.7972% | 13.0% |  |
| 2014-12-05 | FRAN@2011-07-22 | FRAN | 0.11492 | 30.5% | 3.5092% | 12.0% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.05748 | 58.3% | -3.3485% | -11.5% |  |
| 2020-03-13 | AAVL@2014-07-31 | ADVM | 0.10991 | 29.4% | 3.2366% | 11.1% |  |
| 2016-12-06 | FRAN@2011-07-22 | FRAN | 0.11144 | 28.8% | 3.2056% | 11.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.03 | nan |

## Trials

Trials in this window, every evaluation counted: **62,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
