# r2_an14_rc_valuation_vs_fundamental__muted_vrev_h10

As muted_vrev, DECAY 10.

Family AN, catalogue idea AN14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.00 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 230% / 13% / 640% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / -0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | -0.10 |
| residual Sharpe after momentum and reversal | 0.00 | -0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.10 |
| rank IC x 100 | 0.09 | 0.05 |
| IC t-stat | 0.87 | 0.38 |
| P&L t-stat, gross, unsmoothed | 0.07 | -0.16 |
| Sharpe, gross, best-net half-life | -0.17 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.00** | 0.26 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.05 | 0.00 | 0.26 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | 0.34 | 0.07 | -0.01 | -0.08 | 0.45 | -0.06 | 0.20 | -0.05 | -0.23 | -0.19 | -0.23 | -0.13 | 0.26 | 0.42 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.05 | -6.54% | 6.61% | 52.4% |
| 2 | -0.98 | -0.33 | -5.56% | 3.47% | 27.5% |
| 5 | -0.85 | -0.32 | -3.88% | 2.19% | 17.4% |
| 10 | -0.72 | -0.28 | -2.73% | 1.43% | 11.3% |
| 20 | -0.66 | -0.28 | -2.04% | 0.93% | 7.4% |
| 40 | -0.51 | -0.18 | -1.37% | 0.65% | 5.1% |
| 60 | -0.49 | -0.17 | -1.20% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.08 | 0.11 | 0.11 | 0.18 | 0.13 | 0.23 | 0.20 | 0.10 | 0.18 | 0.05 | 0.05 | 0.02 | 0.06 | 0.03 | -0.09 | -0.04 | -0.08 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | 0.61 | -0.30 | 0.61 | -0.30 | 0.24 | -0.08 |
| 2023 | 0.05 | -0.70 | -1.87 | -0.70 | -1.87 | -0.62 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: 230% of the gross P&L (13% of the absolute contributions); top 10 names: 640%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.41% against 0.32%).
- Against the market: long side -1.22% a year (Sharpe -0.23), short side 1.55% (Sharpe 0.28; positive = its names lagged the market); long share -370%. Raw: long -0.25%, short 0.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 475% | 1.52% | 0.54 | 0.09 |
| mid | 416% | 1.33% | 0.31 | 0.26 |
| high | -791% | -2.53% | -0.49 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HMST@2012-02-10 | HMST | 1.576% | 492.9% | 10 |
| FRAC@2017-01-20 | NEX | -1.516% | -474.0% | 10 |
| RRC@2004-01-02 | RRC | 1.015% | 317.4% | 90 |
| TWTR@2013-11-07 | TWTR | 0.995% | 311.3% | 70 |
| NKTR@2004-01-02 | NKTR | -0.989% | -309.5% | 14 |
| DVN@2004-01-02 | DVN | 0.963% | 301.2% | 32 |
| CVNA@2017-04-28 | CVNA | 0.954% | 298.4% | 56 |
| CLB@2004-01-02 | CLB | -0.888% | -277.9% | 20 |
| PLTR@2020-09-30 | PLTR | -0.861% | -269.3% | 49 |
| MDB@2017-10-19 | MDB | 0.799% | 249.7% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.02875 | -60.9% | -1.7496% | -275.2% |  |
| 2022-10-03 | FRAC@2017-01-20 | NEX | -0.13664 | 10.9% | -1.4956% | -235.3% |  |
| 2023-06-02 | MDB@2017-10-19 | MDB | 0.04899 | 28.0% | 1.3723% | 215.9% |  |
| 2022-10-04 | SWN@2004-01-02 | SWN | 0.13553 | 8.1% | 1.0967% | 172.5% |  |
| 2023-05-01 | HMST@2012-02-10 | HMST | -0.05830 | -17.8% | 1.0395% | 163.5% |  |
| 2022-09-07 | VERV@2021-06-17 | VERV | 0.10451 | 9.9% | 1.0353% | 162.9% |  |
| 2022-10-03 | RRC@2004-01-02 | RRC | 0.23342 | 4.3% | 0.9980% | 157.0% |  |
| 2023-05-03 | HMST@2012-02-10 | HMST | -0.05600 | -17.8% | 0.9960% | 156.7% |  |
| 2022-10-03 | CLB@2004-01-02 | CLB | -0.09678 | 10.2% | -0.9836% | -154.7% |  |
| 2022-03-28 | RETA@2016-05-26 | RETA | 0.05746 | -17.0% | -0.9743% | -153.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.41 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **6,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
