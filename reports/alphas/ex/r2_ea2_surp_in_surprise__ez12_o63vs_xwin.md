# r2_ea2_surp_in_surprise__ez12_o63vs_xwin

EA2 __ez12_own63_vs outside the next release's window: no position from 5 sessions before the expected next release (same fiscal quarter a year earlier + 250 sessions).

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.26** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.24 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.35 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 2.30 |
| IC t-stat (Newey-West, 10 lags) | 6.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0057 / 6.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.81 |
| Sharpe, net, traded one session later | 0.85 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 0.70 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.80 | 0.31 |
| residual Sharpe after momentum and reversal | 1.24 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 0.78 |
| rank IC x 100 | 0.48 | 0.62 |
| IC t-stat | 6.91 | 5.79 |
| P&L t-stat, gross, unsmoothed | 2.58 | 0.99 |
| Sharpe, gross, best-net half-life | 1.26 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.26 | **1.24** | 0.07 | -0.01 | 0.09 |
| unsmoothed (h0) | 0.80 | 0.72 | 0.08 | -0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.05 | 0.10 | -0.03 | -0.02 | 0.27 | 0.06 | 0.34 | 0.05 | -0.24 | -0.23 | -0.03 | -0.19 | 0.16 | 0.21 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.80 | -0.35% | 1.04% | 8.2% |
| 2 | 0.23 | 1.06 | 0.25% | 0.68% | 5.4% |
| 5 | 0.54 | 1.18 | 0.59% | 0.48% | 3.8% |
| 10 | 0.67 | 1.20 | 0.74% | 0.37% | 2.9% |
| 20 | 0.73 | 1.21 | 0.82% | 0.31% | 2.5% |
| 40 | 0.79 | 1.24 | 0.88% | 0.29% | 2.3% |
| 60 | 0.81 | 1.26 | 0.91% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.51 | 0.53 | 0.54 | 0.57 | 0.58 | 0.58 | 0.58 | 0.59 | 0.57 | 0.56 | 0.56 | 0.55 | 0.53 | 0.51 | 0.53 | 0.53 | 0.53 | 0.51 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.08 | -0.17 | -0.57 | -0.65 | -1.41 | -0.17 | -0.57 |
| 2014 | 0.40 | 2.08 | 1.48 | 1.30 | -0.33 | 2.08 | 1.48 |
| 2015 | 0.58 | 3.10 | 2.59 | 2.09 | 0.78 | 3.10 | 2.59 |
| 2016 | -0.03 | -0.02 | -0.47 | -1.10 | -2.26 | -0.02 | -0.47 |
| 2017 | 0.85 | 2.41 | 1.90 | 2.04 | 0.59 | 2.41 | 1.90 |
| 2018 | 0.59 | 2.13 | 1.63 | 1.45 | 0.09 | 2.13 | 1.63 |
| 2019 | 0.48 | 0.44 | -0.07 | 0.31 | -1.03 | 0.44 | -0.07 |
| 2020 | 0.37 | 0.80 | 0.33 | 0.90 | -0.17 | 0.80 | 0.33 |
| 2021 | 0.81 | 2.26 | 1.84 | 2.04 | 1.01 | 2.26 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.26

- Top 1% of name-days: -1% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 1.48% against 1.41%).
- Against the market: long side 0.94% a year (Sharpe 0.66), short side 0.48% (Sharpe 0.40; positive = its names lagged the market); long share 66%. Raw: long 7.21%, short -5.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.58% | 0.81 | 0.26 |
| mid | 30% | 0.42% | 0.53 | 0.28 |
| high | 29% | 0.40% | 0.68 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPLK@2012-04-19 | SPLK | -0.057% | -4.1% | 2159 |
| COO@2004-01-02 | COO | -0.054% | -3.9% | 2158 |
| SJM@2004-01-02 | SJM | 0.049% | 3.5% | 2159 |
| STMP@2004-01-02 |  | 0.042% | 3.0% | 2078 |
| PEGA@2004-01-02 | PEGA | -0.041% | -2.9% | 2159 |
| TSLA@2010-06-29 | TSLA | -0.041% | -2.9% | 2115 |
| UNF@2004-01-02 | UNF | 0.039% | 2.8% | 2145 |
| MOV@2004-01-02 | MOV | 0.034% | 2.4% | 2159 |
| PKE@2004-01-02 | PKE | -0.033% | -2.3% | 67 |
| ODFL@2004-01-02 | ODFL | 0.032% | 2.3% | 2061 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.06516 | -8.6% | 0.5582% | 4.0% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.10752 | -5.1% | -0.5525% | -3.9% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.08884 | 6.1% | 0.5422% | 3.9% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.07458 | 5.6% | -0.4175% | -3.0% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.12845 | -2.8% | 0.3659% | 2.6% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | 0.19028 | -1.8% | -0.3364% | -2.4% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.13365 | -2.4% | -0.3216% | -2.3% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.08892 | -3.2% | -0.2807% | -2.0% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.09112 | 3.1% | 0.2788% | 2.0% |  |
| 2013-06-13 | MOV@2004-01-02 | MOV | 0.11296 | 2.4% | 0.2718% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: -49% of the gross P&L (11% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.02% against 0.90%).
- Against the market: long side 0.63% a year (Sharpe 0.43), short side 0.27% (Sharpe 0.21; positive = its names lagged the market); long share 70%. Raw: long 6.92%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.40% | 0.57 | 0.26 |
| mid | 30% | 0.27% | 0.33 | 0.29 |
| high | 26% | 0.24% | 0.35 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNF@2004-01-02 | UNF | 0.060% | 6.6% | 1717 |
| TSLA@2010-06-29 | TSLA | -0.043% | -4.8% | 1862 |
| LULU@2007-07-30 | LULU | -0.043% | -4.7% | 1894 |
| NAV@2004-01-02 |  | -0.040% | -4.4% | 1810 |
| SPLK@2012-04-19 | SPLK | -0.039% | -4.3% | 1874 |
| SJM@2004-01-02 | SJM | 0.038% | 4.3% | 1886 |
| PKE@2004-01-02 | PKE | -0.036% | -4.0% | 57 |
| HRB@2004-01-02 | HRB | -0.035% | -3.8% | 1856 |
| GME@2004-01-02 | GME | -0.032% | -3.5% | 1555 |
| STMP@2004-01-02 |  | 0.031% | 3.5% | 1692 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.10284 | -5.1% | -0.5285% | -5.9% |  |
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.09987 | -5.2% | -0.5225% | -5.8% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.15255 | -2.8% | 0.4346% | 4.8% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.07458 | 5.6% | -0.4175% | -4.6% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.04221 | -8.6% | 0.3616% | 4.0% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.13017 | -2.4% | -0.3133% | -3.5% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | 0.16598 | -1.8% | -0.2934% | -3.3% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.04690 | 6.1% | 0.2862% | 3.2% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.08920 | -3.2% | 0.2839% | 3.2% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.09112 | 3.1% | 0.2788% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.44 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **23,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
