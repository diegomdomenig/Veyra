# r2_ea4_rev_surp_z__large

EA4 main score on releases by the more liquid half of the universe (63-session dollar volume rank through a-1, fixed at the release).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -83% / 15% / 3% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.65 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0061 / 4.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.65 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | 0.33 |
| residual Sharpe after momentum and reversal | 0.43 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.71 |
| rank IC x 100 | 0.30 | 0.32 |
| IC t-stat | 4.65 | 4.98 |
| P&L t-stat, gross, unsmoothed | 0.31 | 0.96 |
| Sharpe, gross, best-net half-life | 0.56 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.43** | 0.38 | -0.01 | 0.50 |
| unsmoothed (h0) | 0.11 | -0.08 | 0.28 | -0.02 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.17 | 0.08 | -0.08 | 0.01 | 0.65 | 0.01 | 0.42 | 0.07 | -0.39 | -0.34 | -0.30 | -0.30 | 0.39 | 0.56 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.11 | -1.88% | 1.89% | 15.0% |
| 2 | -0.56 | 0.09 | -1.27% | 1.23% | 9.7% |
| 5 | -0.23 | 0.27 | -0.50% | 0.84% | 6.7% |
| 10 | -0.00 | 0.39 | -0.01% | 0.60% | 4.7% |
| 20 | 0.13 | 0.44 | 0.29% | 0.45% | 3.6% |
| 40 | 0.25 | 0.51 | 0.60% | 0.37% | 2.9% |
| 60 | 0.32 | 0.56 | 0.78% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.32 | 0.28 | 0.29 | 0.31 | 0.33 | 0.35 | 0.35 | 0.36 | 0.35 | 0.33 | 0.32 | 0.31 | 0.32 | 0.30 | 0.26 | 0.27 | 0.27 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -2.05 | -2.31 | -2.23 | -2.81 | -2.05 | -2.31 |
| 2013 | 0.16 | 0.82 | 0.43 | 1.14 | -0.18 | 0.82 | 0.43 |
| 2014 | 0.21 | 2.82 | 2.42 | 1.62 | 0.17 | 2.82 | 2.42 |
| 2015 | 0.49 | 2.42 | 2.16 | 1.35 | 0.40 | 2.42 | 2.16 |
| 2016 | 0.38 | -2.86 | -3.15 | -1.51 | -2.57 | -2.86 | -3.15 |
| 2017 | 0.30 | 2.82 | 2.51 | 0.85 | -0.44 | 2.82 | 2.51 |
| 2018 | 0.31 | 1.65 | 1.38 | 0.34 | -0.86 | 1.65 | 1.38 |
| 2019 | 0.33 | -0.52 | -0.76 | 0.30 | -0.60 | -0.52 | -0.76 |
| 2020 | 0.48 | 0.68 | 0.53 | 0.92 | 0.29 | 0.68 | 0.53 |
| 2021 | 0.36 | 0.83 | 0.64 | -0.99 | -1.74 | 0.83 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -83% of the gross P&L (15% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.50% against 1.36%).
- Against the market: long side 0.62% a year (Sharpe 0.26), short side 0.72% (Sharpe 0.38; positive = its names lagged the market); long share 46%. Raw: long 8.16%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.03% | -0.23 | 0.01 |
| mid | 49% | 0.66% | 0.58 | 0.32 |
| high | 53% | 0.72% | 0.35 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.151% | -11.1% | 2101 |
| APOL@2004-01-02 |  | -0.112% | -8.2% | 1176 |
| SHOP@2015-05-21 | SHOP | 0.093% | 6.8% | 1299 |
| FNSR@2004-01-02 |  | 0.073% | 5.4% | 1832 |
| Z@2011-07-20 | Z | 0.068% | 5.0% | 2365 |
| WLL@2004-01-02 | WLL | 0.064% | 4.7% | 1828 |
| STMP@2004-01-02 |  | 0.058% | 4.3% | 1431 |
| NVDA@2004-01-02 | NVDA | 0.058% | 4.3% | 2363 |
| ULTA@2007-10-25 | ULTA | -0.057% | -4.2% | 2400 |
| WAG@2004-01-02 | WBA | -0.056% | -4.2% | 2400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-11 | CIEN@2004-01-02 | CIEN | 0.11616 | -7.9% | -0.9151% | -6.7% |  |
| 2012-06-27 | FNSR@2004-01-02 | FNSR | -0.16141 | 4.6% | -0.7461% | -5.5% |  |
| 2012-06-25 | FNSR@2004-01-02 | FNSR | -0.17201 | -4.2% | 0.7290% | 5.4% |  |
| 2012-07-19 | CIEN@2004-01-02 | CIEN | 0.08601 | 7.6% | 0.6542% | 4.8% |  |
| 2012-06-20 | FNSR@2004-01-02 | FNSR | -0.16133 | 4.0% | -0.6481% | -4.8% |  |
| 2012-06-21 | FNSR@2004-01-02 | FNSR | -0.17501 | -3.7% | 0.6391% | 4.7% |  |
| 2012-06-21 | CIEN@2004-01-02 | CIEN | 0.17501 | -3.6% | -0.6282% | -4.6% |  |
| 2012-06-29 | CIEN@2004-01-02 | CIEN | 0.14234 | 4.0% | 0.5697% | 4.2% |  |
| 2012-06-29 | FNSR@2004-01-02 | FNSR | -0.14234 | 4.0% | -0.5638% | -4.2% |  |
| 2012-07-02 | FNSR@2004-01-02 | FNSR | -0.13365 | -4.0% | 0.5360% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -437% of the gross P&L (15% of the absolute contributions); top 10 names: -280%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.51% against 0.25%).
- Against the market: long side 0.83% a year (Sharpe 0.32), short side -0.59% (Sharpe -0.26; positive = its names lagged the market); long share 349%. Raw: long 8.37%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.01% | 0.30 | 0.00 |
| mid | 72% | 0.18% | 0.14 | 0.30 |
| high | 24% | 0.06% | 0.03 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.339% | -134.9% | 1352 |
| KMX@2004-01-02 | KMX | 0.127% | 50.7% | 1583 |
| APOL@2004-01-02 | APOL | -0.094% | -37.3% | 546 |
| BBBY@2004-01-02 | BBBY | -0.087% | -34.8% | 1320 |
| AVII@2004-01-02 | SRPT | -0.086% | -34.4% | 1340 |
| RAD@2004-01-02 | RAD | 0.078% | 30.9% | 733 |
| SVU@2004-01-02 |  | -0.077% | -30.9% | 399 |
| BLNK@2018-02-14 | BLNK | -0.077% | -30.6% | 193 |
| CIEN@2004-01-02 | CIEN | -0.075% | -29.9% | 1598 |
| TSRO@2012-06-28 | TSRO | -0.073% | -29.3% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00720 | 134.8% | -0.9706% | -38.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00957 | 92.7% | -0.8873% | -35.4% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | 0.05384 | -13.8% | -0.7406% | -29.5% |  |
| 2012-06-20 | FNSR@2004-01-02 | FNSR | -0.18333 | 4.0% | -0.7366% | -29.4% |  |
| 2012-07-11 | CIEN@2004-01-02 | CIEN | 0.09137 | -7.9% | -0.7198% | -28.7% |  |
| 2012-06-21 | FNSR@2004-01-02 | FNSR | -0.18186 | -3.7% | 0.6641% | 26.5% |  |
| 2012-06-21 | CIEN@2004-01-02 | CIEN | 0.18186 | -3.6% | -0.6528% | -26.0% |  |
| 2012-06-25 | FNSR@2004-01-02 | FNSR | -0.14912 | -4.2% | 0.6319% | 25.2% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.01478 | 40.2% | 0.5940% | 23.7% |  |
| 2015-01-14 | RIMM@2004-01-02 | BBRY | -0.01956 | 29.7% | -0.5813% | -23.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.27 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **30,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
