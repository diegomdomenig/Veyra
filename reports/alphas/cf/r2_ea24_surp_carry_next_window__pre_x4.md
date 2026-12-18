# r2_ea24_surp_carry_next_window__pre_x4

EA24: the latest release's SZ (own scale) held from X - 12 to X - 4 only (X: the next fiscal quarter's release date a year earlier + 364 days), ended by any release; the run-up before the expected date (fewer early reactions inside the window); ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 138% / 31% / 32% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0043 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -7.59 |
| annual return, net of 5 bps | -3.14% |
| daily turnover | 48.3% |
| cost-model cost a year | 51.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.06% / 0.02% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.23.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.07 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.60 | 0.04 |
| residual Sharpe after momentum and reversal | 0.58 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.08 |
| rank IC x 100 | 0.05 | 0.03 |
| IC t-stat | 0.44 | 0.20 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.08 |
| Sharpe, gross, best-net half-life | 0.60 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.20 |
| best-net half-life | 0 | 60 |
| style R² | 0.04 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.58** | 0.08 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.60 | 0.58 | 0.08 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.03 | -0.03 | -0.01 | 0.02 | -0.05 | 0.03 | -0.02 | -0.07 | 0.09 | -0.02 | -0.08 | -0.01 | -0.03 | 0.06 | 0.04 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.60 | -3.14% | 6.09% | 48.3% |
| 2 | -0.92 | -0.27 | -4.87% | 3.19% | 25.3% |
| 5 | -1.18 | -0.49 | -3.25% | 1.64% | 13.0% |
| 10 | -1.08 | -0.35 | -1.93% | 1.05% | 8.3% |
| 20 | -0.97 | -0.37 | -1.60% | 0.74% | 5.8% |
| 40 | -0.78 | -0.32 | -1.35% | 0.55% | 4.4% |
| 60 | -0.70 | -0.30 | -1.27% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.01 | -0.03 | -0.01 | -0.03 | -0.03 | 0.05 | 0.09 | 0.11 | 0.17 | 0.16 | 0.12 | 0.12 | 0.14 | 0.27 | 0.16 | 0.20 | 0.13 | 0.20 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.31 | 1.58 | 0.35 | 1.58 | 0.35 | 1.58 | 0.35 |
| 2023 | -0.20 | -0.37 | -1.53 | -0.37 | -1.53 | -0.37 | -1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 138% of the gross P&L (31% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 3.40% against 3.17%).
- Against the market: long side 3.06% a year (Sharpe 0.61), short side 0.02% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 4.11%, short -0.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.47% | 0.35 | 0.29 |
| mid | -47% | -1.50% | -0.42 | 0.28 |
| high | 101% | 3.21% | 1.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADBE@2004-01-02 | ADBE | 1.902% | 59.9% | 54 |
| WOR@2004-01-02 | WOR | 1.588% | 50.0% | 34 |
| CMC@2004-01-02 | CMC | -1.477% | -46.5% | 49 |
| CHWY@2019-06-14 | CHWY | -1.435% | -45.2% | 68 |
| GDRX@2020-09-23 | GDRX | 1.406% | 44.3% | 34 |
| PHR@2019-07-18 | PHR | -1.388% | -43.7% | 71 |
| ASO@2020-10-02 | ASO | 1.298% | 40.9% | 68 |
| MAXN@2020-08-27 | MAXN | -1.002% | -31.6% | 28 |
| GME@2004-01-02 | GME | 0.927% | 29.2% | 70 |
| PDCO@2004-01-02 | PDCO | -0.795% | -25.1% | 77 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-01 | GDRX@2020-09-23 | GDRX | -0.05257 | -38.9% | 2.0452% | 32.4% |  |
| 2023-03-08 | MAXN@2020-08-27 | MAXN | -0.03789 | 44.0% | -1.6670% | -26.4% |  |
| 2022-08-30 | GME@2004-01-02 | GME | -0.30313 | -5.4% | 1.6430% | 26.0% |  |
| 2023-06-13 | METH@2004-01-09 | MEI | -0.08532 | -18.1% | 1.5466% | 24.5% |  |
| 2023-08-18 | FTCH@2018-09-21 | FTCH | 0.03024 | -45.2% | -1.3658% | -21.6% |  |
| 2023-03-01 | MQ@2021-06-09 | MQ | -0.05700 | -22.4% | 1.2775% | 20.2% |  |
| 2022-08-31 | GME@2004-01-02 | GME | -0.29843 | -4.0% | 1.2001% | 19.0% |  |
| 2022-05-25 | GME@2004-01-02 | GME | -0.03972 | 29.2% | -1.1593% | -18.4% |  |
| 2022-06-10 | ADBE@2004-01-02 | ADBE | -0.13676 | -7.6% | 1.0449% | 16.6% |  |
| 2023-06-06 | CXM@2021-06-23 | CXM | 0.11431 | 9.0% | 1.0253% | 16.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | -0.27 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **4,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
