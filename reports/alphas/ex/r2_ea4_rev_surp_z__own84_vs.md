# r2_ea4_rev_surp_z__own84_vs

EA4 on releases with their own scale, held 84 sessions (in practice until the next release), inverse-volatility sizing (plateau of the hold).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 5.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0063 / 5.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.65 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.68 |
| residual Sharpe after momentum and reversal | 0.91 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.73 |
| rank IC x 100 | 0.58 | 0.64 |
| IC t-stat | 5.82 | 5.93 |
| P&L t-stat, gross, unsmoothed | 2.65 | 2.11 |
| Sharpe, gross, best-net half-life | 0.89 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.31 |
| best-net half-life | 0 | 60 |
| style R² | 0.52 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.91** | 0.23 | -0.01 | 0.50 |
| unsmoothed (h0) | 0.89 | 0.91 | 0.23 | -0.01 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.18 | 0.06 | -0.05 | 0.03 | 0.64 | 0.01 | 0.34 | 0.14 | -0.36 | -0.31 | -0.27 | -0.25 | 0.35 | 0.52 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.89 | 0.52% | 0.56% | 4.5% |
| 2 | 0.25 | 0.70 | 0.37% | 0.46% | 3.6% |
| 5 | 0.20 | 0.62 | 0.31% | 0.42% | 3.4% |
| 10 | 0.19 | 0.58 | 0.30% | 0.40% | 3.2% |
| 20 | 0.22 | 0.57 | 0.38% | 0.37% | 3.0% |
| 40 | 0.30 | 0.62 | 0.54% | 0.34% | 2.7% |
| 60 | 0.35 | 0.65 | 0.65% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.54 | 0.52 | 0.52 | 0.52 | 0.53 | 0.52 | 0.52 | 0.51 | 0.50 | 0.50 | 0.51 | 0.50 | 0.49 | 0.49 | 0.49 | 0.50 | 0.49 | 0.49 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.28 | 1.22 | 0.59 | 1.22 | 0.59 | 1.22 | 0.59 |
| 2014 | 0.32 | 1.25 | 0.23 | 1.25 | 0.23 | 1.25 | 0.23 |
| 2015 | 0.97 | 1.76 | 1.20 | 1.76 | 1.20 | 1.76 | 1.20 |
| 2016 | 0.09 | -1.82 | -2.44 | -1.82 | -2.44 | -1.82 | -2.44 |
| 2017 | 0.80 | 2.18 | 1.47 | 2.18 | 1.47 | 2.18 | 1.47 |
| 2018 | 0.66 | 1.64 | 0.99 | 1.64 | 0.99 | 1.64 | 0.99 |
| 2019 | 0.15 | -0.44 | -0.96 | -0.44 | -0.96 | -0.44 | -0.96 |
| 2020 | 0.77 | 1.06 | 0.68 | 1.06 | 0.68 | 1.06 | 0.68 |
| 2021 | 1.03 | 2.15 | 1.59 | 2.15 | 1.59 | 2.15 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: -29% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.35% against 1.29%).
- Against the market: long side 1.36% a year (Sharpe 0.94), short side -0.09% (Sharpe -0.06; positive = its names lagged the market); long share 107%. Raw: long 7.60%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.30% | 0.50 | 0.25 |
| mid | 36% | 0.47% | 0.66 | 0.28 |
| high | 40% | 0.52% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.067% | 5.2% | 1157 |
| SONC@2004-01-02 |  | -0.052% | -4.0% | 1329 |
| IHS@2005-11-11 | INFO | -0.046% | -3.5% | 2073 |
| PKE@2004-01-02 | PKE | -0.044% | -3.4% | 67 |
| SNX@2004-01-02 | SNX | 0.044% | 3.4% | 2083 |
| SCS@2004-01-02 | SCS | -0.036% | -2.8% | 2127 |
| WAG@2004-01-02 | WBA | -0.035% | -2.7% | 2145 |
| ADSK@2004-01-02 | ADSK | 0.035% | 2.7% | 2154 |
| FO@2004-01-02 |  | -0.033% | -2.6% | 243 |
| AYI@2004-01-02 | AYI | 0.032% | 2.5% | 2141 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.08592 | 5.7% | 0.4891% | 3.8% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.12807 | -2.2% | 0.2820% | 2.2% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.08619 | -3.2% | 0.2743% | 2.1% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.11688 | -2.2% | -0.2587% | -2.0% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.09023 | 2.9% | -0.2584% | -2.0% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02472 | 10.2% | 0.2518% | 1.9% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.13041 | 1.8% | 0.2374% | 1.8% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.06973 | -3.3% | -0.2304% | -1.8% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.07288 | -3.2% | -0.2300% | -1.8% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.03947 | 5.7% | -0.2250% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.57 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **31,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
