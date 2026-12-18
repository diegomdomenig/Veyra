# r2_ea2_surp_in_surprise__large_m4

EA2 with the 4-release median (as __m4) on the more liquid half (as __large).

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 15% / 34% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 9.4% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.43.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.32 |
| residual Sharpe after momentum and reversal | 0.47 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.27 |
| rank IC x 100 | 0.15 | 0.14 |
| IC t-stat | 3.16 | 2.97 |
| P&L t-stat, gross, unsmoothed | 1.12 | 0.87 |
| Sharpe, gross, best-net half-life | 0.20 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.60 |
| best-net half-life | 2 | 60 |
| style R² | 0.05 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.47** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.43 | 0.47 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.03 | -0.04 | 0.03 | 0.07 | -0.01 | 0.10 | -0.11 | 0.08 | -0.02 | -0.03 | 0.01 | 0.03 | -0.03 | 0.05 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.43 | -1.24% | 1.80% | 14.3% |
| 2 | -0.63 | 0.20 | -1.08% | 1.19% | 9.4% |
| 5 | -0.77 | -0.04 | -1.13% | 0.83% | 6.6% |
| 10 | -0.93 | -0.31 | -1.26% | 0.60% | 4.8% |
| 20 | -0.90 | -0.39 | -1.24% | 0.48% | 3.8% |
| 40 | -0.75 | -0.30 | -1.08% | 0.41% | 3.2% |
| 60 | -0.67 | -0.25 | -0.99% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.11 | 0.13 | 0.09 | 0.08 | 0.10 | 0.11 | 0.11 | 0.11 | 0.10 | 0.08 | 0.08 | 0.07 | 0.05 | 0.03 | 0.02 | 0.01 | -0.02 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -1.10 | -1.73 | -1.10 | -1.73 | -1.69 | -2.20 |
| 2013 | 0.17 | 1.08 | -0.33 | 1.08 | -0.33 | 1.03 | -0.08 |
| 2014 | 0.23 | -0.46 | -1.93 | -0.46 | -1.93 | -0.23 | -1.37 |
| 2015 | 0.28 | 1.73 | 0.51 | 1.73 | 0.51 | 1.37 | 0.35 |
| 2016 | 0.29 | 0.48 | -0.74 | 0.48 | -0.74 | -0.51 | -1.43 |
| 2017 | 0.17 | 2.07 | 0.57 | 2.07 | 0.57 | 1.42 | 0.27 |
| 2018 | 0.15 | -0.39 | -1.74 | -0.39 | -1.74 | -0.28 | -1.35 |
| 2019 | -0.09 | -0.77 | -2.13 | -0.77 | -2.13 | -0.53 | -1.57 |
| 2020 | -0.03 | -0.99 | -1.92 | -0.99 | -1.92 | -1.04 | -1.76 |
| 2021 | 0.39 | 2.35 | 1.59 | 2.35 | 1.59 | 2.07 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: -50% of the gross P&L (15% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.64% against 0.79%).
- Against the market: long side 1.00% a year (Sharpe 0.43), short side -0.22% (Sharpe -0.10; positive = its names lagged the market); long share 128%. Raw: long 8.54%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.33 | 0.00 |
| mid | -47% | -0.37% | -0.30 | 0.30 |
| high | 148% | 1.17% | 0.70 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.452% | 57.1% | 1352 |
| SIG@2004-11-16 | SIG | 0.119% | 15.0% | 1442 |
| SM@2004-01-02 | SM | -0.093% | -11.8% | 1415 |
| WDAY@2012-10-12 | WDAY | 0.092% | 11.6% | 1372 |
| APOL@2004-01-02 | APOL | -0.088% | -11.2% | 546 |
| SVU@2004-01-02 |  | 0.080% | 10.1% | 399 |
| ATI@2004-01-02 | ATI | -0.076% | -9.5% | 1134 |
| BBBY@2004-01-02 | BBBY | -0.075% | -9.5% | 1320 |
| KBH@2004-01-02 | KBH | -0.074% | -9.4% | 1596 |
| OLLI@2015-07-16 | OLLI | -0.070% | -8.9% | 648 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00939 | 134.8% | 1.2666% | 16.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01183 | 92.7% | 1.0964% | 13.9% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.01325 | 57.4% | 0.7603% | 9.6% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.05460 | -13.8% | 0.7510% | 9.5% |  |
| 2012-06-20 | FNSR@2004-01-02 | FNSR | -0.14431 | 4.0% | -0.5798% | -7.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.01124 | 51.1% | 0.5740% | 7.3% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | -0.01028 | 50.7% | -0.5210% | -6.6% |  |
| 2012-06-25 | FNSR@2004-01-02 | FNSR | -0.10923 | -4.2% | 0.4629% | 5.9% |  |
| 2012-06-21 | FNSR@2004-01-02 | FNSR | -0.12596 | -3.7% | 0.4600% | 5.8% |  |
| 2012-06-21 | CIEN@2004-01-02 | CIEN | 0.12596 | -3.6% | -0.4521% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.06 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **23,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
