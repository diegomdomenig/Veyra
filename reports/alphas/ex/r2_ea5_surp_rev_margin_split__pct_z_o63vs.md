# r2_ea5_surp_rev_margin_split__pct_z_o63vs

EA5 __pct_o63vs with the z transform instead of rank (does magnitude matter?).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.66 |
| IC t-stat (Newey-West, 10 lags) | 4.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 5.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.75 |
| residual Sharpe after momentum and reversal | 0.97 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.78 |
| rank IC x 100 | 0.36 | 0.40 |
| IC t-stat | 4.50 | 4.61 |
| P&L t-stat, gross, unsmoothed | 2.82 | 2.25 |
| Sharpe, gross, best-net half-life | 0.72 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.97** | 0.21 | 0.00 | 0.44 |
| unsmoothed (h0) | 0.98 | 0.97 | 0.21 | 0.00 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.20 | 0.05 | -0.05 | 0.08 | 0.66 | -0.02 | 0.40 | 0.08 | -0.39 | -0.34 | -0.30 | -0.28 | 0.37 | 0.56 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.98 | 0.43% | 0.75% | 6.0% |
| 2 | 0.24 | 0.76 | 0.35% | 0.53% | 4.2% |
| 5 | 0.19 | 0.64 | 0.28% | 0.47% | 3.7% |
| 10 | 0.17 | 0.58 | 0.27% | 0.42% | 3.3% |
| 20 | 0.21 | 0.58 | 0.35% | 0.38% | 3.0% |
| 40 | 0.33 | 0.66 | 0.56% | 0.34% | 2.7% |
| 60 | 0.41 | 0.72 | 0.71% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.32 | 0.30 | 0.29 | 0.30 | 0.29 | 0.28 | 0.28 | 0.28 | 0.28 | 0.30 | 0.28 | 0.27 | 0.27 | 0.26 | 0.26 | 0.27 | 0.27 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.27 | 1.17 | 0.42 | 1.17 | 0.42 | 0.54 | 0.15 |
| 2014 | 0.17 | 1.27 | 0.15 | 1.27 | 0.15 | 2.07 | 1.53 |
| 2015 | 0.79 | 2.18 | 1.49 | 2.18 | 1.49 | 1.89 | 1.56 |
| 2016 | 0.12 | -1.68 | -2.48 | -1.68 | -2.48 | -1.94 | -2.27 |
| 2017 | 0.55 | 2.37 | 1.56 | 2.37 | 1.56 | 2.38 | 2.00 |
| 2018 | 0.50 | 1.55 | 0.73 | 1.55 | 0.73 | 1.21 | 0.82 |
| 2019 | -0.08 | -0.48 | -1.15 | -0.48 | -1.15 | -0.90 | -1.24 |
| 2020 | 0.37 | 1.10 | 0.59 | 1.10 | 0.59 | 0.77 | 0.54 |
| 2021 | 0.55 | 2.14 | 1.44 | 2.14 | 1.44 | 1.84 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: -15% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.44% against 1.40%).
- Against the market: long side 1.46% a year (Sharpe 0.74), short side -0.08% (Sharpe -0.04; positive = its names lagged the market); long share 106%. Raw: long 7.84%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.24% | 0.39 | 0.23 |
| mid | 35% | 0.50% | 0.71 | 0.27 |
| high | 47% | 0.66% | 0.80 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.189% | 13.5% | 1085 |
| SONC@2004-01-02 |  | -0.139% | -9.9% | 1215 |
| ESL@2004-01-02 |  | -0.098% | -7.0% | 1225 |
| RHAT@2004-01-02 |  | 0.061% | 4.3% | 1389 |
| CMC@2004-01-02 | CMC | -0.056% | -4.0% | 1938 |
| PKE@2004-01-02 | PKE | -0.051% | -3.6% | 64 |
| WOR@2004-01-02 | WOR | 0.050% | 3.6% | 1915 |
| VEEV@2013-10-16 | VEEV | 0.041% | 3.0% | 1693 |
| BBBY@2004-01-02 | BBBY | -0.041% | -2.9% | 1870 |
| CONN@2004-01-02 | CONN | 0.041% | 2.9% | 1153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.14408 | 4.0% | -0.5717% | -4.1% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.17969 | 2.5% | -0.4521% | -3.2% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.23680 | 1.6% | 0.3819% | 2.7% |  |
| 2013-06-26 | BOBE@2004-01-02 | BOBE | 0.17969 | 2.0% | 0.3506% | 2.5% |  |
| 2013-07-01 | BOBE@2004-01-02 | BOBE | 0.17231 | 1.9% | 0.3228% | 2.3% |  |
| 2013-07-02 | BOBE@2004-01-02 | BOBE | 0.16342 | 1.9% | 0.3073% | 2.2% |  |
| 2013-07-01 | SONC@2004-01-02 | SONC | -0.17231 | 1.6% | -0.2842% | -2.0% |  |
| 2013-07-01 | WOR@2004-01-02 | WOR | 0.06941 | 3.5% | 0.2430% | 1.7% |  |
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.06244 | 3.6% | 0.2242% | 1.6% |  |
| 2013-07-09 | WOR@2004-01-02 | WOR | 0.05965 | 3.5% | 0.2069% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.36 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **40,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
