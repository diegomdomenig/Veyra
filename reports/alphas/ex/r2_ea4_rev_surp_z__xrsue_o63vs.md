# r2_ea4_rev_surp_z__xrsue_o63vs

EA4 __own63_vs less its cross-sectional fit on the SEC seasonal revenue surprise revenue_sue (held 63 from the session it changes): what the consensus surprise adds.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 11% / -13% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.84 |
| IC t-stat (Newey-West, 10 lags) | 4.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 4.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / -0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.61 |
| residual Sharpe after momentum and reversal | 0.66 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.67 |
| rank IC x 100 | 0.39 | 0.44 |
| IC t-stat | 4.82 | 4.96 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.85 |
| Sharpe, gross, best-net half-life | 0.52 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.66** | 0.15 | -0.01 | 0.33 |
| unsmoothed (h0) | 0.74 | 0.66 | 0.15 | -0.01 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.14 | 0.06 | -0.06 | 0.05 | 0.63 | -0.02 | 0.31 | 0.12 | -0.32 | -0.27 | -0.23 | -0.20 | 0.32 | 0.47 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.74 | -0.07% | 0.76% | 6.1% |
| 2 | -0.05 | 0.55 | -0.07% | 0.54% | 4.3% |
| 5 | -0.05 | 0.47 | -0.07% | 0.47% | 3.7% |
| 10 | -0.03 | 0.43 | -0.04% | 0.42% | 3.3% |
| 20 | 0.01 | 0.43 | 0.02% | 0.38% | 3.0% |
| 40 | 0.11 | 0.48 | 0.16% | 0.35% | 2.8% |
| 60 | 0.17 | 0.52 | 0.27% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.37 | 0.36 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.32 | 0.33 | 0.34 | 0.33 | 0.32 | 0.31 | 0.30 | 0.31 | 0.33 | 0.32 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.18 | 0.64 | -0.12 | 0.64 | -0.12 | -0.28 | -0.69 |
| 2014 | 0.11 | 0.58 | -0.70 | 0.58 | -0.70 | 2.20 | 1.59 |
| 2015 | 0.80 | 2.37 | 1.52 | 2.37 | 1.52 | 1.79 | 1.42 |
| 2016 | 0.26 | -1.12 | -2.06 | -1.12 | -2.06 | -1.80 | -2.17 |
| 2017 | 0.37 | 0.92 | -0.12 | 0.92 | -0.12 | 1.60 | 1.14 |
| 2018 | 0.35 | 1.34 | 0.41 | 1.34 | 0.41 | 0.94 | 0.50 |
| 2019 | 0.15 | -0.17 | -0.90 | -0.17 | -0.90 | -0.70 | -1.07 |
| 2020 | 0.37 | 0.53 | -0.14 | 0.53 | -0.14 | 0.36 | 0.11 |
| 2021 | 0.85 | 2.00 | 1.21 | 2.00 | 1.21 | 2.01 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: -54% of the gross P&L (11% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.95% against 0.91%).
- Against the market: long side 1.44% a year (Sharpe 0.92), short side -0.54% (Sharpe -0.38; positive = its names lagged the market); long share 160%. Raw: long 7.67%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.14% | 0.25 | 0.23 |
| mid | 35% | 0.32% | 0.50 | 0.27 |
| high | 49% | 0.44% | 0.67 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.075% | 8.2% | 1084 |
| SONC@2004-01-02 |  | -0.057% | -6.3% | 1215 |
| PKE@2004-01-02 | PKE | -0.050% | -5.5% | 64 |
| SNX@2004-01-02 | SNX | 0.048% | 5.3% | 1989 |
| IHS@2005-11-11 | INFO | -0.035% | -3.9% | 774 |
| MLHR@2004-01-02 | MLKN | 0.035% | 3.8% | 2081 |
| WAG@2004-01-02 | WBA | -0.034% | -3.8% | 1846 |
| SCS@2004-01-02 | SCS | -0.034% | -3.8% | 2104 |
| FO@2004-01-02 |  | -0.032% | -3.5% | 219 |
| CAG@2004-01-02 | CAG | -0.030% | -3.3% | 2024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.08297 | 5.7% | 0.4724% | 5.2% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.13114 | 1.8% | 0.2388% | 2.6% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02253 | 10.2% | 0.2295% | 2.5% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.10145 | -2.2% | -0.2246% | -2.5% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.09838 | -2.2% | 0.2166% | 2.4% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.06270 | -3.3% | -0.2072% | -2.3% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.06443 | -3.2% | -0.2034% | -2.2% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.07902 | 2.5% | -0.1988% | -2.2% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.04976 | 4.0% | -0.1974% | -2.2% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.05974 | 2.9% | -0.1711% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.34 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **32,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
