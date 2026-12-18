# r2_ea2_surp_in_surprise__ez12_own63_vs

EA2 control: the usual surprise as the median of the previous 12 surprises (at least 4) over EA1's scale, own history, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.23 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.33 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 2.53 |
| IC t-stat (Newey-West, 10 lags) | 7.70 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0060 / 6.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.80 |
| Sharpe, net, traded one session later | 0.84 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 1.00 | 0.45 |
| residual Sharpe after momentum and reversal | 1.23 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 0.77 |
| rank IC x 100 | 0.54 | 0.69 |
| IC t-stat | 7.70 | 6.32 |
| P&L t-stat, gross, unsmoothed | 3.24 | 1.47 |
| Sharpe, gross, best-net half-life | 1.25 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 | 0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.25 | **1.23** | 0.07 | -0.01 | 0.09 |
| unsmoothed (h0) | 1.00 | 0.93 | 0.08 | -0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.05 | 0.10 | -0.02 | -0.02 | 0.27 | 0.05 | 0.34 | 0.05 | -0.24 | -0.23 | -0.03 | -0.19 | 0.16 | 0.21 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 1.00 | 0.30% | 0.63% | 5.0% |
| 2 | 0.54 | 1.12 | 0.61% | 0.42% | 3.4% |
| 5 | 0.63 | 1.14 | 0.70% | 0.36% | 2.8% |
| 10 | 0.68 | 1.16 | 0.75% | 0.32% | 2.5% |
| 20 | 0.72 | 1.18 | 0.80% | 0.30% | 2.4% |
| 40 | 0.78 | 1.23 | 0.86% | 0.28% | 2.3% |
| 60 | 0.80 | 1.25 | 0.89% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.56 | 0.55 | 0.54 | 0.55 | 0.55 | 0.55 | 0.55 | 0.56 | 0.55 | 0.56 | 0.55 | 0.53 | 0.53 | 0.53 | 0.54 | 0.54 | 0.55 | 0.54 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.07 | -0.15 | -0.55 | -0.67 | -1.37 | -0.15 | -0.55 |
| 2014 | 0.52 | 2.04 | 1.44 | 1.70 | 0.68 | 2.04 | 1.44 |
| 2015 | 0.68 | 3.16 | 2.65 | 2.84 | 1.98 | 3.16 | 2.65 |
| 2016 | 0.11 | -0.03 | -0.48 | -0.64 | -1.38 | -0.03 | -0.48 |
| 2017 | 0.92 | 2.33 | 1.82 | 2.57 | 1.71 | 2.33 | 1.82 |
| 2018 | 0.59 | 2.09 | 1.59 | 1.73 | 0.90 | 2.09 | 1.59 |
| 2019 | 0.51 | 0.46 | -0.05 | 0.38 | -0.51 | 0.46 | -0.05 |
| 2020 | 0.37 | 0.79 | 0.33 | 0.85 | 0.14 | 0.79 | 0.33 |
| 2021 | 0.85 | 2.21 | 1.79 | 1.83 | 1.18 | 2.21 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.25

- Top 1% of name-days: 3% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 1.47% against 1.39%).
- Against the market: long side 0.94% a year (Sharpe 0.67), short side 0.45% (Sharpe 0.38; positive = its names lagged the market); long share 68%. Raw: long 7.22%, short -5.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.57% | 0.81 | 0.26 |
| mid | 31% | 0.43% | 0.54 | 0.28 |
| high | 28% | 0.39% | 0.64 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SJM@2004-01-02 | SJM | 0.066% | 4.8% | 2159 |
| ADM@2004-01-02 | ADM | -0.057% | -4.1% | 2159 |
| COO@2004-01-02 | COO | -0.052% | -3.8% | 2158 |
| STMP@2004-01-02 |  | 0.043% | 3.1% | 2078 |
| SPLK@2012-04-19 | SPLK | -0.042% | -3.0% | 2159 |
| TSLA@2010-06-29 | TSLA | -0.041% | -2.9% | 2115 |
| PEGA@2004-01-02 | PEGA | -0.039% | -2.8% | 2159 |
| UNF@2004-01-02 | UNF | 0.037% | 2.7% | 2145 |
| MOV@2004-01-02 | MOV | 0.035% | 2.5% | 2159 |
| NVDA@2004-01-02 | NVDA | 0.033% | 2.3% | 2114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.06332 | -8.6% | 0.5424% | 3.9% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.10552 | -5.1% | -0.5422% | -3.9% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.08598 | 6.1% | 0.5247% | 3.8% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.08314 | 5.6% | -0.4653% | -3.4% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.11942 | 3.1% | 0.3654% | 2.6% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.12288 | -2.8% | 0.3501% | 2.5% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.12751 | -2.4% | -0.3069% | -2.2% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | 0.15806 | -1.8% | -0.2794% | -2.0% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.02370 | -11.2% | -0.2654% | -1.9% |  |
| 2013-06-13 | MOV@2004-01-02 | MOV | 0.10966 | 2.4% | 0.2639% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: -21% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.26% against 1.14%).
- Against the market: long side 0.88% a year (Sharpe 0.61), short side 0.27% (Sharpe 0.22; positive = its names lagged the market); long share 77%. Raw: long 7.16%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.53% | 0.76 | 0.26 |
| mid | 31% | 0.35% | 0.43 | 0.28 |
| high | 23% | 0.27% | 0.39 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNF@2004-01-02 | UNF | 0.057% | 5.0% | 1879 |
| SJM@2004-01-02 | SJM | 0.050% | 4.4% | 2068 |
| NAV@2004-01-02 |  | -0.045% | -3.9% | 1958 |
| LULU@2007-07-30 | LULU | -0.044% | -3.9% | 2037 |
| TSLA@2010-06-29 | TSLA | -0.039% | -3.4% | 2001 |
| ADM@2004-01-02 | ADM | -0.037% | -3.3% | 2125 |
| PKE@2004-01-02 | PKE | -0.036% | -3.2% | 64 |
| STMP@2004-01-02 |  | 0.034% | 3.0% | 1857 |
| MED@2004-01-02 | MED | 0.032% | 2.8% | 1822 |
| BRKS@2004-01-02 | AZTA | 0.032% | 2.8% | 1855 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.10203 | -5.2% | -0.5338% | -4.7% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.09977 | -5.1% | -0.5127% | -4.5% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.08314 | 5.6% | -0.4653% | -4.1% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.14440 | -2.8% | 0.4114% | 3.6% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.11942 | 3.1% | 0.3654% | 3.2% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.04058 | -8.6% | 0.3476% | 3.0% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.12862 | -2.4% | -0.3095% | -2.7% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.04572 | 6.1% | 0.2790% | 2.4% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.08509 | -3.2% | 0.2708% | 2.4% |  |
| 2013-06-12 | ZQK@2004-01-02 | ZQK | -0.10203 | -2.6% | 0.2664% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.51 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **22,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
