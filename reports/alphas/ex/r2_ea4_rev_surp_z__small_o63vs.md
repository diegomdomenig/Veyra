# r2_ea4_rev_surp_z__small_o63vs

EA4 __own63_vs on the less liquid half (63-session dollar volume rank through a-1, fixed at the release).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 11% / -30% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.84% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.37 |
| residual Sharpe after momentum and reversal | 0.16 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.40 |
| rank IC x 100 | 0.21 | 0.28 |
| IC t-stat | 2.95 | 3.76 |
| P&L t-stat, gross, unsmoothed | 0.95 | 1.06 |
| Sharpe, gross, best-net half-life | 0.19 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.16** | 0.20 | -0.00 | 0.30 |
| unsmoothed (h0) | 0.33 | 0.16 | 0.20 | -0.00 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.14 | 0.03 | -0.03 | 0.12 | 0.54 | -0.06 | 0.32 | 0.10 | -0.30 | -0.28 | -0.20 | -0.19 | 0.33 | 0.39 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.33 | -0.47% | 0.79% | 6.3% |
| 2 | -0.25 | 0.22 | -0.42% | 0.56% | 4.4% |
| 5 | -0.23 | 0.18 | -0.39% | 0.49% | 3.9% |
| 10 | -0.23 | 0.15 | -0.39% | 0.44% | 3.5% |
| 20 | -0.21 | 0.14 | -0.37% | 0.40% | 3.2% |
| 40 | -0.15 | 0.17 | -0.27% | 0.37% | 2.9% |
| 60 | -0.11 | 0.19 | -0.20% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.20 | 0.21 | 0.20 | 0.20 | 0.20 | 0.21 | 0.20 | 0.21 | 0.22 | 0.21 | 0.21 | 0.21 | 0.22 | 0.19 | 0.19 | 0.19 | 0.20 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.04 | 0.24 | -0.28 | 0.24 | -0.28 | -0.24 | -0.51 |
| 2014 | 0.00 | -1.07 | -2.01 | -1.07 | -2.01 | 0.40 | -0.07 |
| 2015 | 0.35 | 0.05 | -0.58 | 0.05 | -0.58 | 0.31 | -0.01 |
| 2016 | -0.08 | -2.02 | -2.70 | -2.02 | -2.70 | -1.73 | -2.04 |
| 2017 | 0.40 | 1.39 | 0.61 | 1.39 | 0.61 | 1.38 | 0.97 |
| 2018 | 0.24 | 1.58 | 0.75 | 1.58 | 0.75 | 1.32 | 0.94 |
| 2019 | -0.05 | -0.46 | -1.16 | -0.46 | -1.16 | -1.12 | -1.48 |
| 2020 | 0.47 | 0.93 | 0.48 | 0.93 | 0.48 | 0.49 | 0.27 |
| 2021 | 0.46 | 2.22 | 1.52 | 2.22 | 1.52 | 1.37 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: -107% of the gross P&L (11% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.59% against 0.54%).
- Against the market: long side 1.25% a year (Sharpe 0.68), short side -0.71% (Sharpe -0.34; positive = its names lagged the market); long share 232%. Raw: long 7.54%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.43% | 0.35 | 0.55 |
| mid | 17% | 0.09% | 0.10 | 0.30 |
| high | 2% | 0.01% | 0.37 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESL@2004-01-02 | ESL | -0.111% | -20.7% | 1073 |
| SCS@2004-01-02 | SCS | -0.099% | -18.5% | 2104 |
| BOBE@2004-01-02 | BOBE | 0.093% | 17.4% | 1045 |
| SONC@2004-01-02 | SONC | -0.082% | -15.2% | 690 |
| MLHR@2004-01-02 | MLKN | 0.076% | 14.2% | 2081 |
| WOR@2004-01-02 | WOR | 0.075% | 13.9% | 1915 |
| CMC@2004-01-02 | CMC | -0.061% | -11.3% | 1421 |
| AZZ@2004-01-02 | AZZ | -0.052% | -9.7% | 1772 |
| SANM@2004-01-02 | SANM | -0.045% | -8.4% | 1942 |
| USNA@2004-01-02 | USNA | 0.044% | 8.2% | 2054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.11787 | 4.0% | -0.4677% | -8.7% |  |
| 2013-07-09 | WOR@2004-01-02 | WOR | 0.09862 | 3.5% | 0.3420% | 6.4% |  |
| 2013-07-01 | WOR@2004-01-02 | WOR | 0.09010 | 3.5% | 0.3154% | 5.9% |  |
| 2013-07-05 | SCS@2004-01-02 | SCS | -0.12505 | 2.3% | -0.2824% | -5.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 230.9% | 0.2602% | 4.9% |  |
| 2013-07-05 | MLHR@2004-01-02 | MLHR | 0.12505 | 2.0% | 0.2540% | 4.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00176 | 130.4% | 0.2301% | 4.3% |  |
| 2013-07-01 | BOBE@2004-01-02 | BOBE | 0.11474 | 1.9% | 0.2149% | 4.0% |  |
| 2013-07-02 | BOBE@2004-01-02 | BOBE | 0.11293 | 1.9% | 0.2124% | 4.0% |  |
| 2013-07-12 | SCS@2004-01-02 | SCS | -0.10456 | 2.0% | -0.2113% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.37 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **31,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
