# r2_ea2_surp_in_surprise__ez_own63_vs

EA2 control: the firm's usual surprise on releases with their own history, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.09 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.19 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0049 / 5.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.78 | 0.34 |
| residual Sharpe after momentum and reversal | 1.09 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.67 |
| rank IC x 100 | 0.44 | 0.61 |
| IC t-stat | 6.40 | 5.63 |
| P&L t-stat, gross, unsmoothed | 2.42 | 1.05 |
| Sharpe, gross, best-net half-life | 1.13 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.13 | **1.09** | 0.06 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.78 | 0.69 | 0.08 | -0.00 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | -0.08 | 0.10 | -0.01 | -0.02 | 0.22 | 0.04 | 0.30 | 0.04 | -0.20 | -0.21 | -0.00 | -0.17 | 0.13 | 0.17 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.78 | 0.03% | 0.63% | 5.0% |
| 2 | 0.30 | 0.88 | 0.33% | 0.43% | 3.4% |
| 5 | 0.39 | 0.92 | 0.43% | 0.36% | 2.9% |
| 10 | 0.46 | 0.95 | 0.50% | 0.32% | 2.6% |
| 20 | 0.52 | 1.00 | 0.57% | 0.30% | 2.4% |
| 40 | 0.62 | 1.08 | 0.67% | 0.29% | 2.3% |
| 60 | 0.67 | 1.13 | 0.73% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.46 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 0.46 | 0.46 | 0.45 | 0.45 | 0.43 | 0.44 | 0.44 | 0.45 | 0.45 | 0.46 | 0.45 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.07 | -0.15 | -0.55 | -0.67 | -1.37 | -0.15 | -0.55 |
| 2014 | 0.52 | 2.02 | 1.43 | 1.73 | 0.70 | 2.02 | 1.43 |
| 2015 | 0.74 | 3.24 | 2.73 | 3.09 | 2.23 | 3.24 | 2.73 |
| 2016 | -0.07 | 0.07 | -0.39 | -1.10 | -1.87 | 0.07 | -0.39 |
| 2017 | 0.76 | 1.93 | 1.39 | 2.07 | 1.14 | 1.93 | 1.39 |
| 2018 | 0.50 | 1.99 | 1.49 | 1.59 | 0.74 | 1.99 | 1.49 |
| 2019 | 0.30 | 0.16 | -0.37 | -0.52 | -1.44 | 0.16 | -0.37 |
| 2020 | 0.22 | 0.02 | -0.48 | 0.44 | -0.26 | 0.02 | -0.48 |
| 2021 | 0.80 | 2.42 | 1.98 | 1.71 | 1.05 | 2.42 | 1.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.13

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.28% against 1.22%).
- Against the market: long side 0.85% a year (Sharpe 0.61), short side 0.38% (Sharpe 0.31; positive = its names lagged the market); long share 69%. Raw: long 7.13%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.55% | 0.78 | 0.26 |
| mid | 29% | 0.36% | 0.45 | 0.28 |
| high | 26% | 0.32% | 0.52 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SJM@2004-01-02 | SJM | 0.061% | 5.0% | 2159 |
| ADM@2004-01-02 | ADM | -0.057% | -4.6% | 2159 |
| COO@2004-01-02 | COO | -0.052% | -4.3% | 2158 |
| STMP@2004-01-02 |  | 0.044% | 3.6% | 2078 |
| PEGA@2004-01-02 | PEGA | -0.041% | -3.4% | 2159 |
| SPLK@2012-04-19 | SPLK | -0.041% | -3.3% | 2159 |
| TSLA@2010-06-29 | TSLA | -0.039% | -3.2% | 2115 |
| UNF@2004-01-02 | UNF | 0.038% | 3.1% | 2145 |
| THO@2004-01-02 | THO | -0.034% | -2.8% | 2156 |
| PKE@2004-01-02 | PKE | -0.031% | -2.6% | 67 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.06332 | -8.6% | 0.5424% | 4.4% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.10552 | -5.1% | -0.5422% | -4.4% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.08598 | 6.1% | 0.5247% | 4.3% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.08314 | 5.6% | -0.4653% | -3.8% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.11942 | 3.1% | 0.3654% | 3.0% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.12288 | -2.8% | 0.3501% | 2.9% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.12751 | -2.4% | -0.3069% | -2.5% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | 0.15806 | -1.8% | -0.2794% | -2.3% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.02370 | -11.2% | -0.2654% | -2.2% |  |
| 2013-06-13 | MOV@2004-01-02 | MOV | 0.10966 | 2.4% | 0.2639% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: -28% of the gross P&L (11% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 0.96% against 0.88%).
- Against the market: long side 0.72% a year (Sharpe 0.49), short side 0.15% (Sharpe 0.12; positive = its names lagged the market); long share 82%. Raw: long 7.01%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.49% | 0.71 | 0.26 |
| mid | 33% | 0.29% | 0.36 | 0.28 |
| high | 11% | 0.10% | 0.15 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNF@2004-01-02 | UNF | 0.056% | 6.3% | 1879 |
| LULU@2007-07-30 | LULU | -0.045% | -5.2% | 2037 |
| SJM@2004-01-02 | SJM | 0.045% | 5.1% | 2068 |
| ADM@2004-01-02 | ADM | -0.044% | -5.1% | 2125 |
| NAV@2004-01-02 |  | -0.042% | -4.8% | 1958 |
| TSLA@2010-06-29 | TSLA | -0.040% | -4.6% | 2001 |
| GME@2004-01-02 | GME | -0.037% | -4.3% | 1728 |
| HRB@2004-01-02 | HRB | -0.037% | -4.2% | 2034 |
| PKE@2004-01-02 | PKE | -0.036% | -4.1% | 64 |
| STMP@2004-01-02 |  | 0.035% | 4.0% | 1857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.10203 | -5.2% | -0.5338% | -6.1% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.09977 | -5.1% | -0.5127% | -5.9% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.08314 | 5.6% | -0.4653% | -5.3% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.14440 | -2.8% | 0.4114% | 4.7% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.11942 | 3.1% | 0.3654% | 4.2% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.04058 | -8.6% | 0.3476% | 4.0% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.12862 | -2.4% | -0.3095% | -3.5% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.04572 | 6.1% | 0.2790% | 3.2% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.08509 | -3.2% | 0.2708% | 3.1% |  |
| 2013-06-12 | ZQK@2004-01-02 | ZQK | -0.10203 | -2.6% | 0.2664% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.37 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **22,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
