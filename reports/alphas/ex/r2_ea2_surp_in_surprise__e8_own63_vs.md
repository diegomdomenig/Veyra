# r2_ea2_surp_in_surprise__e8_own63_vs

EA2 control: the usual surprise unscaled (median of the previous 8 price-scaled surprises), own history, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.77 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.28 |
| residual Sharpe after momentum and reversal | 0.64 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.55 |
| rank IC x 100 | 0.19 | 0.17 |
| IC t-stat | 2.77 | 2.28 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.89 |
| Sharpe, gross, best-net half-life | 0.71 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.64** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.33 | 0.28 | 0.05 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.16 | 0.05 | 0.04 | 0.07 | 0.09 | -0.04 | 0.05 | 0.04 | -0.02 | 0.00 | 0.15 | 0.01 | -0.00 | 0.08 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.33 | -0.46% | 0.64% | 5.1% |
| 2 | -0.10 | 0.45 | -0.12% | 0.44% | 3.5% |
| 5 | 0.00 | 0.51 | 0.01% | 0.37% | 2.9% |
| 10 | 0.07 | 0.54 | 0.08% | 0.33% | 2.6% |
| 20 | 0.12 | 0.58 | 0.14% | 0.31% | 2.5% |
| 40 | 0.21 | 0.66 | 0.23% | 0.30% | 2.4% |
| 60 | 0.25 | 0.71 | 0.29% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.20 | 0.21 | 0.21 | 0.20 | 0.21 | 0.20 | 0.19 | 0.20 | 0.20 | 0.20 | 0.20 | 0.21 | 0.20 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.08 | 0.09 | -0.26 | -0.50 | -1.07 | 0.09 | -0.26 |
| 2014 | 0.45 | 2.10 | 1.52 | 1.95 | 0.94 | 2.10 | 1.52 |
| 2015 | 0.56 | 2.81 | 2.28 | 2.73 | 1.88 | 2.81 | 2.28 |
| 2016 | -0.26 | -0.52 | -0.99 | -2.09 | -2.88 | -0.52 | -0.99 |
| 2017 | 0.49 | 1.93 | 1.35 | 2.05 | 1.05 | 1.93 | 1.35 |
| 2018 | 0.20 | 0.96 | 0.38 | 0.87 | -0.10 | 0.96 | 0.38 |
| 2019 | -0.18 | -0.05 | -0.60 | -1.45 | -2.39 | -0.05 | -0.60 |
| 2020 | -0.27 | -1.53 | -2.02 | -1.09 | -1.80 | -1.53 | -2.02 |
| 2021 | 0.58 | 2.14 | 1.75 | 1.55 | 1.03 | 2.14 | 1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: -10% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 0.85% against 0.79%).
- Against the market: long side 0.56% a year (Sharpe 0.48), short side 0.24% (Sharpe 0.24; positive = its names lagged the market); long share 70%. Raw: long 6.84%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.63% | 0.86 | 0.29 |
| mid | 18% | 0.14% | 0.19 | 0.28 |
| high | 3% | 0.02% | 0.04 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPLK@2012-04-19 | SPLK | -0.101% | -12.8% | 2159 |
| ADM@2004-01-02 | ADM | 0.073% | 9.2% | 2159 |
| AVAV@2007-01-23 | AVAV | 0.045% | 5.7% | 2145 |
| COO@2004-01-02 | COO | -0.042% | -5.3% | 2158 |
| STMP@2004-01-02 |  | 0.037% | 4.7% | 2078 |
| TTWO@2004-01-02 | TTWO | 0.037% | 4.6% | 2159 |
| GME@2004-01-02 | GME | -0.035% | -4.4% | 1873 |
| HZNP@2011-07-28 | HZNP | 0.034% | 4.3% | 1993 |
| ALOG@2004-01-02 |  | -0.034% | -4.3% | 1277 |
| TSLA@2010-06-29 | TSLA | -0.033% | -4.2% | 2115 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.06665 | -8.6% | -0.5710% | -7.2% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.08224 | 5.6% | 0.4603% | 5.8% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | -0.10564 | -3.3% | 0.3490% | 4.4% |  |
| 2013-06-26 | SPLK@2012-04-19 | SPLK | -0.06313 | 4.6% | -0.2930% | -3.7% |  |
| 2013-06-07 | FO@2004-01-02 | BEAM | -0.18912 | 1.5% | -0.2887% | -3.6% |  |
| 2013-07-17 | AVAV@2007-01-23 | AVAV | 0.01983 | 14.1% | 0.2805% | 3.5% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.09002 | -2.8% | 0.2565% | 3.2% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.03827 | 5.7% | -0.2181% | -2.8% |  |
| 2013-07-15 | NAV@2004-01-02 | NAV | -0.02247 | 9.7% | -0.2180% | -2.8% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.01925 | -11.2% | 0.2155% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -105% of the gross P&L (11% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.47% against 0.39%).
- Against the market: long side 0.38% a year (Sharpe 0.31), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 97%. Raw: long 6.67%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 0.42% | 0.58 | 0.29 |
| mid | 19% | 0.07% | 0.09 | 0.28 |
| high | -27% | -0.11% | -0.18 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPLK@2012-04-19 | SPLK | -0.052% | -13.3% | 2048 |
| UNF@2004-01-02 | UNF | 0.045% | 11.5% | 1879 |
| AVAV@2007-01-23 | AVAV | 0.045% | 11.5% | 1865 |
| ADM@2004-01-02 | ADM | 0.043% | 11.1% | 2125 |
| GME@2004-01-02 | GME | -0.041% | -10.5% | 1728 |
| LULU@2007-07-30 | LULU | -0.040% | -10.2% | 2037 |
| JOYG@2004-01-02 |  | -0.038% | -9.8% | 932 |
| ALOG@2004-01-02 |  | -0.037% | -9.5% | 1228 |
| PKE@2004-01-02 | PKE | -0.035% | -8.8% | 64 |
| HRB@2004-01-02 | HRB | -0.034% | -8.8% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.06331 | -8.6% | -0.5423% | -13.9% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.08224 | 5.6% | 0.4603% | 11.8% |  |
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.07137 | -5.2% | -0.3734% | -9.5% |  |
| 2013-07-17 | AVAV@2007-01-23 | AVAV | 0.02190 | 14.1% | 0.3097% | 7.9% |  |
| 2013-06-07 | FO@2004-01-02 | BEAM | -0.18912 | 1.5% | -0.2887% | -7.4% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.10091 | -2.8% | 0.2875% | 7.3% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.02471 | -11.2% | 0.2767% | 7.1% |  |
| 2013-07-15 | NAV@2004-01-02 | NAV | -0.02526 | 9.7% | -0.2451% | -6.3% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | -0.06667 | -3.3% | 0.2203% | 5.6% |  |
| 2013-06-20 | JOYG@2004-01-02 | JOY | 0.06273 | -3.5% | -0.2179% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.14 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **22,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
