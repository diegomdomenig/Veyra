# r2_nw3_bad_news_drift_asymmetry__ctrl_1530_hard_short_quiet

[1530] control: as __ctrl_1530_hard_short on events with |z1530| < 1 only (hard news without a move).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -235% / 18% / -54% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.22 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.48 |
| residual Sharpe after momentum and reversal | 0.46 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.52 |
| rank IC x 100 | 0.35 | 0.05 |
| IC t-stat | 2.64 | 0.41 |
| P&L t-stat, gross, unsmoothed | 1.56 | 1.48 |
| Sharpe, gross, best-net half-life | -0.06 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.31 |
| best-net half-life | 40 | 60 |
| style R² | 0.22 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.46** | 0.04 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.51 | 0.46 | 0.04 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.06 | -0.11 | 0.26 | -0.31 | -0.14 | 0.11 | -0.04 | 0.08 | 0.13 | -0.05 | 0.00 | 0.15 | 0.04 | -0.02 | 0.22 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.51 | -1.74% | 2.22% | 17.6% |
| 2 | -0.94 | 0.40 | -1.34% | 1.66% | 13.2% |
| 5 | -0.83 | 0.26 | -1.19% | 1.32% | 10.5% |
| 10 | -0.69 | 0.15 | -1.02% | 1.00% | 7.9% |
| 20 | -0.58 | 0.04 | -0.91% | 0.72% | 5.7% |
| 40 | -0.51 | -0.06 | -0.87% | 0.53% | 4.2% |
| 60 | -0.51 | -0.12 | -0.92% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.30 | 0.29 | 0.27 | 0.24 | 0.27 | 0.27 | 0.25 | 0.24 | 0.23 | 0.20 | 0.22 | 0.25 | 0.25 | 0.31 | 0.33 | 0.32 | 0.32 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.41 | -1.71 | 0.41 | -1.71 | -0.09 | -0.60 |
| 2013 | -0.32 | -2.57 | -4.84 | -2.57 | -4.84 | -4.05 | -4.68 |
| 2014 | 0.52 | -1.50 | -3.52 | -1.50 | -3.52 | -1.24 | -1.68 |
| 2015 | 0.37 | 0.45 | -1.41 | 0.45 | -1.41 | -0.39 | -0.91 |
| 2016 | -0.36 | 1.05 | -0.70 | 1.05 | -0.70 | 1.08 | 0.63 |
| 2017 | 0.98 | 2.43 | 0.31 | 2.43 | 0.31 | 1.80 | 1.26 |
| 2018 | 0.49 | 1.10 | -0.69 | 1.10 | -0.69 | 1.16 | 0.67 |
| 2019 | 0.57 | 0.80 | -0.78 | 0.80 | -0.78 | 0.71 | 0.21 |
| 2020 | 0.92 | -0.11 | -1.38 | -0.11 | -1.38 | -0.42 | -0.82 |
| 2021 | 0.08 | 2.43 | 0.95 | 2.43 | 0.95 | 0.27 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -235% of the gross P&L (18% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.83% against 0.73%).
- Against the market: long side 0.03% a year (Sharpe 0.03), short side 0.68% (Sharpe 0.44; positive = its names lagged the market); long share 4%. Raw: long 7.90%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.28% | -0.32 | 0.21 |
| mid | 71% | 0.51% | 0.51 | 0.30 |
| high | 68% | 0.49% | 0.55 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.092% | -12.7% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.085% | -11.6% | 2014 |
| GEB@2004-01-02 | INO | -0.071% | -9.7% | 1305 |
| PBYI@2012-10-19 | PBYI | 0.067% | 9.2% | 1951 |
| BA@2004-01-02 | BA | -0.056% | -7.7% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.056% | -7.6% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.052% | -7.1% | 985 |
| GME@2004-01-02 | GME | -0.051% | -7.0% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.050% | -6.9% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.048% | 6.6% | 885 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00232 | 281.1% | -0.6513% | -8.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00223 | 193.5% | -0.4305% | -5.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00290 | 130.4% | -0.3780% | -5.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00269 | 99.8% | -0.2680% | -3.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00193 | 134.8% | -0.2608% | -3.6% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00428 | 57.4% | -0.2457% | -3.4% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00321 | 66.3% | -0.2129% | -2.9% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00301 | 69.6% | -0.2094% | -2.9% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | -0.00394 | 52.3% | -0.2060% | -2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00187 | 92.7% | -0.1732% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.13 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **34,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
