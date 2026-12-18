# r2_ea4_rev_surp_z__own63

EA4 on releases with their own scale, held 63 sessions (rank sizing): lever by lever.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -93% / 12% / -15% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.13 |
| IC t-stat (Newey-West, 10 lags) | 5.78 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0063 / 5.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / -0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.46 |
| residual Sharpe after momentum and reversal | 0.49 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.55 |
| rank IC x 100 | 0.57 | 0.63 |
| IC t-stat | 5.78 | 5.89 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.40 |
| Sharpe, gross, best-net half-life | 0.55 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.49** | 0.26 | -0.01 | 0.49 |
| unsmoothed (h0) | 0.60 | 0.49 | 0.26 | -0.01 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.16 | 0.07 | -0.06 | 0.06 | 0.68 | -0.01 | 0.42 | 0.11 | -0.38 | -0.34 | -0.28 | -0.25 | 0.42 | 0.60 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.60 | 0.14% | 0.67% | 5.3% |
| 2 | 0.08 | 0.49 | 0.14% | 0.49% | 3.9% |
| 5 | 0.10 | 0.45 | 0.17% | 0.43% | 3.4% |
| 10 | 0.13 | 0.45 | 0.24% | 0.38% | 3.0% |
| 20 | 0.19 | 0.48 | 0.37% | 0.34% | 2.7% |
| 40 | 0.28 | 0.53 | 0.58% | 0.30% | 2.4% |
| 60 | 0.32 | 0.55 | 0.68% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.55 | 0.53 | 0.53 | 0.52 | 0.53 | 0.53 | 0.52 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.49 | 0.48 | 0.48 | 0.49 | 0.49 | 0.48 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.28 | 0.93 | 0.35 | 0.93 | 0.35 | 0.36 | 0.04 |
| 2014 | 0.26 | 0.25 | -0.68 | 0.25 | -0.68 | 2.21 | 1.75 |
| 2015 | 0.97 | 1.85 | 1.30 | 1.85 | 1.30 | 1.42 | 1.17 |
| 2016 | 0.08 | -2.43 | -3.02 | -2.43 | -3.02 | -2.57 | -2.83 |
| 2017 | 0.78 | 1.52 | 0.86 | 1.52 | 0.86 | 1.88 | 1.59 |
| 2018 | 0.65 | 1.58 | 0.93 | 1.58 | 0.93 | 1.40 | 1.11 |
| 2019 | 0.22 | -0.31 | -0.83 | -0.31 | -0.83 | -0.78 | -1.04 |
| 2020 | 0.73 | 0.91 | 0.51 | 0.91 | 0.51 | 0.76 | 0.59 |
| 2021 | 1.02 | 1.33 | 0.82 | 1.33 | 0.82 | 1.53 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -93% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.15% against 1.02%).
- Against the market: long side 1.35% a year (Sharpe 1.44), short side -0.33% (Sharpe -0.30; positive = its names lagged the market); long share 133%. Raw: long 7.58%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.14% | 0.20 | 0.27 |
| mid | 41% | 0.42% | 0.49 | 0.28 |
| high | 46% | 0.47% | 0.57 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PKE@2004-01-02 | PKE | -0.055% | -5.4% | 64 |
| BOBE@2004-01-02 |  | 0.055% | 5.4% | 1085 |
| SONC@2004-01-02 |  | -0.046% | -4.5% | 1215 |
| GME@2004-01-02 | GME | -0.045% | -4.5% | 1728 |
| ADSK@2004-01-02 | ADSK | 0.040% | 4.0% | 2102 |
| SNX@2004-01-02 | SNX | 0.038% | 3.7% | 1989 |
| IHS@2005-11-11 | INFO | -0.036% | -3.6% | 1960 |
| SCS@2004-01-02 | SCS | -0.036% | -3.5% | 2104 |
| WAG@2004-01-02 | WBA | -0.036% | -3.5% | 2020 |
| ESL@2004-01-02 |  | -0.033% | -3.3% | 1233 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.09282 | 5.7% | 0.5284% | 5.2% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.03329 | 10.2% | 0.3392% | 3.3% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.05190 | 5.7% | -0.2958% | -2.9% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.13110 | -2.2% | 0.2886% | 2.8% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.12471 | -2.2% | -0.2761% | -2.7% |  |
| 2013-06-26 | ZQK@2004-01-02 | ZQK | -0.08051 | 3.3% | -0.2631% | -2.6% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.13967 | 1.8% | 0.2543% | 2.5% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.09420 | -2.7% | 0.2507% | 2.5% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.07918 | -3.2% | -0.2499% | -2.5% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.07850 | 2.9% | -0.2248% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.58 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **30,928**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
