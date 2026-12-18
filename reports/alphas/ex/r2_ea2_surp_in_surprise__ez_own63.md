# r2_ea2_surp_in_surprise__ez_own63

EA2 control: the firm's usual surprise on releases with their own history, held 63 sessions (rank sizing).

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.89 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.05 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 13% / -16% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0049 / 5.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.67 | 0.27 |
| residual Sharpe after momentum and reversal | 0.89 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.62 |
| rank IC x 100 | 0.44 | 0.61 |
| IC t-stat | 6.40 | 5.63 |
| P&L t-stat, gross, unsmoothed | 2.08 | 0.84 |
| Sharpe, gross, best-net half-life | 0.94 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.94 | **0.89** | 0.07 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.67 | 0.57 | 0.09 | 0.00 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.12 | 0.12 | -0.02 | -0.02 | 0.20 | 0.03 | 0.30 | 0.04 | -0.19 | -0.18 | 0.05 | -0.14 | 0.13 | 0.18 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.67 | 0.10% | 0.59% | 4.7% |
| 2 | 0.29 | 0.75 | 0.39% | 0.40% | 3.2% |
| 5 | 0.37 | 0.78 | 0.49% | 0.33% | 2.6% |
| 10 | 0.42 | 0.80 | 0.54% | 0.29% | 2.3% |
| 20 | 0.47 | 0.83 | 0.61% | 0.26% | 2.1% |
| 40 | 0.55 | 0.90 | 0.70% | 0.24% | 1.9% |
| 60 | 0.59 | 0.94 | 0.75% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.46 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 0.46 | 0.46 | 0.45 | 0.45 | 0.43 | 0.44 | 0.44 | 0.45 | 0.45 | 0.46 | 0.45 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.07 | 0.09 | -0.25 | -0.66 | -1.26 | 0.09 | -0.25 |
| 2014 | 0.52 | 1.77 | 1.33 | 1.74 | 0.95 | 1.77 | 1.33 |
| 2015 | 0.74 | 2.89 | 2.48 | 2.85 | 2.13 | 2.89 | 2.48 |
| 2016 | -0.07 | -0.23 | -0.57 | -1.10 | -1.68 | -0.23 | -0.57 |
| 2017 | 0.76 | 1.23 | 0.85 | 1.65 | 0.93 | 1.23 | 0.85 |
| 2018 | 0.50 | 1.98 | 1.60 | 1.82 | 1.12 | 1.98 | 1.60 |
| 2019 | 0.30 | -0.27 | -0.67 | -0.87 | -1.60 | -0.27 | -0.67 |
| 2020 | 0.22 | -0.28 | -0.70 | 0.29 | -0.28 | -0.28 | -0.70 |
| 2021 | 0.80 | 2.33 | 2.01 | 1.51 | 1.02 | 2.33 | 2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.94

- Top 1% of name-days: -28% of the gross P&L (13% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.32% against 1.21%).
- Against the market: long side 0.82% a year (Sharpe 0.94), short side 0.39% (Sharpe 0.55; positive = its names lagged the market); long share 68%. Raw: long 7.11%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.68% | 0.80 | 0.28 |
| mid | 33% | 0.40% | 0.43 | 0.29 |
| high | 10% | 0.13% | 0.19 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | -5.6% | 1873 |
| STMP@2004-01-02 |  | 0.061% | 5.1% | 2078 |
| TSLA@2010-06-29 | TSLA | -0.057% | -4.7% | 2115 |
| SJM@2004-01-02 | SJM | 0.046% | 3.8% | 2159 |
| COO@2004-01-02 | COO | -0.046% | -3.8% | 2158 |
| ADM@2004-01-02 | ADM | -0.045% | -3.7% | 2159 |
| THO@2004-01-02 | THO | -0.044% | -3.7% | 2156 |
| SPLK@2012-04-19 | SPLK | -0.041% | -3.4% | 2159 |
| PEGA@2004-01-02 | PEGA | -0.036% | -3.0% | 2159 |
| UNF@2004-01-02 | UNF | 0.036% | 3.0% | 2145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.12125 | -5.1% | -0.6231% | -5.2% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.10105 | 6.1% | 0.6166% | 5.1% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.05355 | -8.6% | 0.4587% | 3.8% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.06644 | 5.6% | -0.3719% | -3.1% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.14615 | -2.4% | -0.3517% | -2.9% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.02735 | -11.2% | -0.3063% | -2.5% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.10341 | -2.8% | 0.2946% | 2.4% |  |
| 2013-06-13 | MOV@2004-01-02 | MOV | 0.12150 | 2.4% | 0.2924% | 2.4% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.09513 | 3.1% | 0.2910% | 2.4% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | 0.15347 | -1.8% | -0.2713% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.06% against 0.91%).
- Against the market: long side 0.80% a year (Sharpe 0.83), short side 0.11% (Sharpe 0.14; positive = its names lagged the market); long share 88%. Raw: long 7.09%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.63% | 0.75 | 0.28 |
| mid | 36% | 0.33% | 0.35 | 0.29 |
| high | -5% | -0.05% | -0.06 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -9.1% | 1728 |
| NAV@2004-01-02 |  | -0.064% | -7.1% | 1958 |
| TSLA@2010-06-29 | TSLA | -0.056% | -6.1% | 2001 |
| UNF@2004-01-02 | UNF | 0.051% | 5.6% | 1879 |
| LULU@2007-07-30 | LULU | -0.047% | -5.2% | 2037 |
| STMP@2004-01-02 |  | 0.045% | 5.0% | 1857 |
| MOV@2004-01-02 | MOV | -0.042% | -4.6% | 1942 |
| PKE@2004-01-02 | PKE | -0.040% | -4.4% | 64 |
| HRB@2004-01-02 | HRB | -0.037% | -4.0% | 2034 |
| AVII@2004-01-02 | SRPT | 0.036% | 4.0% | 1900 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.11666 | -5.2% | -0.6104% | -6.7% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.11521 | -5.1% | -0.5920% | -6.5% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.06644 | 5.6% | -0.3719% | -4.1% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.14698 | -2.4% | -0.3537% | -3.9% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.12093 | -2.8% | 0.3445% | 3.8% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.05214 | 6.1% | 0.3182% | 3.5% |  |
| 2013-06-12 | ZQK@2004-01-02 | ZQK | -0.11666 | -2.6% | 0.3046% | 3.4% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.09513 | 3.1% | 0.2910% | 3.2% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.02478 | -11.2% | -0.2774% | -3.1% |  |
| 2013-07-11 | LEN@2004-01-02 | LEN | 0.03086 | 8.3% | 0.2572% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.37 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **22,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
