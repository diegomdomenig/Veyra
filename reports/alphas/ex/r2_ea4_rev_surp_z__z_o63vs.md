# r2_ea4_rev_surp_z__z_o63vs

EA4 __own63_vs with the z transform instead of rank (does magnitude matter?).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 5.49 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0059 / 5.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.67 |
| residual Sharpe after momentum and reversal | 0.89 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.73 |
| rank IC x 100 | 0.49 | 0.57 |
| IC t-stat | 5.49 | 5.77 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.08 |
| Sharpe, gross, best-net half-life | 0.63 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.89** | 0.25 | -0.01 | 0.50 |
| unsmoothed (h0) | 0.88 | 0.89 | 0.25 | -0.01 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.18 | 0.07 | -0.08 | 0.08 | 0.67 | -0.02 | 0.41 | 0.11 | -0.38 | -0.33 | -0.29 | -0.24 | 0.41 | 0.59 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.88 | 0.43% | 0.75% | 6.0% |
| 2 | 0.24 | 0.70 | 0.40% | 0.54% | 4.3% |
| 5 | 0.21 | 0.61 | 0.35% | 0.47% | 3.7% |
| 10 | 0.20 | 0.56 | 0.35% | 0.43% | 3.4% |
| 20 | 0.23 | 0.56 | 0.42% | 0.39% | 3.1% |
| 40 | 0.31 | 0.60 | 0.58% | 0.35% | 2.8% |
| 60 | 0.35 | 0.63 | 0.67% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.45 | 0.45 | 0.44 | 0.44 | 0.44 | 0.44 | 0.42 | 0.41 | 0.41 | 0.42 | 0.41 | 0.41 | 0.40 | 0.40 | 0.41 | 0.41 | 0.41 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.28 | 0.70 | -0.02 | 0.70 | -0.02 | -0.22 | -0.60 |
| 2014 | 0.28 | 1.47 | 0.34 | 1.47 | 0.34 | 2.44 | 1.89 |
| 2015 | 0.87 | 2.04 | 1.39 | 2.04 | 1.39 | 1.68 | 1.36 |
| 2016 | 0.10 | -2.10 | -2.83 | -2.10 | -2.83 | -2.13 | -2.44 |
| 2017 | 0.71 | 2.10 | 1.27 | 2.10 | 1.27 | 2.29 | 1.91 |
| 2018 | 0.53 | 1.93 | 1.16 | 1.93 | 1.16 | 1.90 | 1.55 |
| 2019 | 0.16 | -0.09 | -0.69 | -0.09 | -0.69 | -0.79 | -1.09 |
| 2020 | 0.59 | 1.01 | 0.59 | 1.01 | 0.59 | 0.64 | 0.44 |
| 2021 | 0.84 | 1.83 | 1.22 | 1.83 | 1.22 | 1.67 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: -30% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.50% against 1.40%).
- Against the market: long side 1.56% a year (Sharpe 0.98), short side -0.18% (Sharpe -0.12; positive = its names lagged the market); long share 113%. Raw: long 7.80%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.27% | 0.41 | 0.24 |
| mid | 41% | 0.57% | 0.76 | 0.28 |
| high | 40% | 0.56% | 0.63 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.107% | 7.7% | 1085 |
| SONC@2004-01-02 |  | -0.084% | -6.0% | 1215 |
| WAG@2004-01-02 | WBA | -0.049% | -3.5% | 2020 |
| DBRN@2004-01-02 | ASNA | 0.046% | 3.3% | 730 |
| CMC@2004-01-02 | CMC | -0.043% | -3.1% | 1938 |
| PKE@2004-01-02 | PKE | -0.038% | -2.7% | 64 |
| MLHR@2004-01-02 | MLKN | 0.035% | 2.5% | 2081 |
| VEEV@2013-10-16 | VEEV | 0.035% | 2.5% | 1752 |
| SCS@2004-01-02 | SCS | -0.034% | -2.4% | 2104 |
| FIVN@2014-04-04 | FIVN | 0.034% | 2.4% | 1228 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.15858 | 5.7% | 0.9028% | 6.5% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.18309 | -2.2% | -0.4053% | -2.9% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.06722 | 5.7% | -0.3831% | -2.7% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.20161 | 1.8% | 0.3671% | 2.6% |  |
| 2013-06-20 | ZQK@2004-01-02 | ZQK | -0.07043 | -4.6% | 0.3255% | 2.3% |  |
| 2013-06-24 | DBRN@2004-01-02 | ASNA | -0.15628 | -2.1% | 0.3226% | 2.3% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.12209 | 2.5% | -0.3071% | -2.2% |  |
| 2013-06-14 | MW@2004-01-02 | MW | 0.18452 | -1.6% | -0.2944% | -2.1% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.07376 | 4.0% | -0.2927% | -2.1% |  |
| 2013-06-24 | MW@2004-01-02 | MW | 0.15628 | -1.8% | -0.2882% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.52 | 0.77 |

## Trials

Trials in this window, every evaluation counted: **32,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
