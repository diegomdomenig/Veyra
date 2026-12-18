# r2_ea1_surp_firmz__beats

EA1 main score among beats only (scaled surprise > 0): does the size of a beat rank returns?.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 15% / 11% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.61 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.56 |
| residual Sharpe after momentum and reversal | 0.65 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.56 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 1.07 | 0.99 |
| P&L t-stat, gross, unsmoothed | 1.45 | 1.73 |
| Sharpe, gross, best-net half-life | 0.48 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.65** | -0.09 | -0.04 | 0.05 |
| unsmoothed (h0) | 0.48 | 0.65 | -0.09 | -0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.02 | -0.12 | -0.00 | 0.03 | -0.02 | -0.33 | 0.03 | -0.20 | 0.01 | 0.09 | 0.11 | 0.12 | 0.11 | -0.07 | 0.12 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.48 | -1.82% | 2.46% | 19.6% |
| 2 | -0.94 | 0.17 | -1.46% | 1.49% | 11.8% |
| 5 | -0.79 | 0.06 | -1.13% | 0.97% | 7.7% |
| 10 | -0.51 | 0.14 | -0.72% | 0.67% | 5.3% |
| 20 | -0.27 | 0.26 | -0.38% | 0.50% | 4.0% |
| 40 | -0.04 | 0.41 | -0.06% | 0.41% | 3.2% |
| 60 | 0.06 | 0.48 | 0.08% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.03 | 0.02 | -0.00 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.00 | -0.00 | -0.02 | -0.05 | -0.08 | -0.04 | -0.02 | -0.04 | -0.04 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.19 | 0.65 | 1.19 | 0.65 | 0.25 | 0.02 |
| 2013 | -0.20 | 0.69 | -1.56 | 0.69 | -1.56 | 0.58 | 0.04 |
| 2014 | 0.00 | 0.36 | -1.51 | 0.36 | -1.51 | -0.65 | -1.21 |
| 2015 | 0.20 | 2.54 | 1.01 | 2.54 | 1.01 | 1.42 | 0.95 |
| 2016 | 0.24 | 1.36 | -0.55 | 1.36 | -0.55 | 1.75 | 1.20 |
| 2017 | 0.10 | -0.25 | -2.26 | -0.25 | -2.26 | 1.05 | 0.47 |
| 2018 | 0.16 | -0.25 | -2.18 | -0.25 | -2.18 | 0.96 | 0.45 |
| 2019 | 0.01 | 0.25 | -1.33 | 0.25 | -1.33 | 0.05 | -0.40 |
| 2020 | -0.26 | -1.42 | -2.65 | -1.42 | -2.65 | -1.28 | -1.66 |
| 2021 | 0.20 | 0.53 | -1.09 | 0.53 | -1.09 | 1.83 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 16% of the gross P&L (15% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.83% against 0.88%).
- Against the market: long side 1.06% a year (Sharpe 0.67), short side -0.18% (Sharpe -0.11; positive = its names lagged the market); long share 121%. Raw: long 8.77%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 0.72% | 0.68 | 0.28 |
| mid | -13% | -0.12% | -0.10 | 0.31 |
| high | 31% | 0.28% | 0.26 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.162% | 18.4% | 1135 |
| GME@2004-01-02 | GME | -0.142% | -16.1% | 793 |
| APOL@2004-01-02 | APOL | -0.110% | -12.5% | 630 |
| LNN@2004-01-02 | LNN | 0.102% | 11.6% | 714 |
| ADM@2004-01-02 | ADM | -0.091% | -10.3% | 895 |
| PEGA@2004-01-02 | PEGA | -0.083% | -9.4% | 772 |
| MOV@2004-01-02 | MOV | 0.074% | 8.3% | 977 |
| SIG@2004-11-16 | SIG | 0.070% | 8.0% | 1316 |
| CMTL@2004-01-02 | CMTL | 0.063% | 7.2% | 1342 |
| ALOG@2004-01-02 |  | 0.055% | 6.2% | 647 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00859 | 199.7% | 1.7148% | 19.5% |  |
| 2012-06-21 | MOV@2004-01-02 | MOV | -0.14169 | -4.1% | 0.5861% | 6.7% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | -0.10003 | 5.6% | -0.5576% | -6.3% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | 0.12889 | -4.2% | -0.5419% | -6.2% |  |
| 2012-06-28 | LNN@2004-01-02 | LNN | 0.08598 | 6.3% | 0.5390% | 6.1% |  |
| 2012-06-19 | MOV@2004-01-02 | MOV | -0.12107 | 4.1% | -0.4983% | -5.7% |  |
| 2012-06-15 | MOV@2004-01-02 | MOV | -0.13359 | 3.6% | -0.4819% | -5.5% |  |
| 2012-06-13 | MOV@2004-01-02 | MOV | -0.14483 | -3.2% | 0.4618% | 5.2% |  |
| 2012-06-15 | ALOG@2004-01-02 | ALOG | 0.15914 | 2.7% | 0.4305% | 4.9% |  |
| 2014-01-16 | BBY@2004-01-02 | BBY | -0.01383 | -28.6% | 0.3954% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.04 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **13,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
