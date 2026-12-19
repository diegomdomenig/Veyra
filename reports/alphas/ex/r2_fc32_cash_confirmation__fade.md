# r2_fc32_cash_confirmation__fade

e = clip(eps_sue, +-3) / 3 (the release), c = clip(SUR(cfo_q / assets[1]), +-3) / 3 (the 10-Q), conf = sign(e) x c; score e x conf (= |e| c: bets against a contradicted surprise), held 60 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC32 b).

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 12% / -11% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.29 |
| IC t-stat (Newey-West, 10 lags) | 6.45 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0052 / 6.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.40 |
| residual Sharpe after momentum and reversal | 0.41 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.48 |
| rank IC x 100 | 0.40 | 0.41 |
| IC t-stat | 6.45 | 6.44 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.24 |
| Sharpe, gross, best-net half-life | 0.51 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.41** | 0.16 | -0.01 | 0.26 |
| unsmoothed (h0) | 0.52 | 0.41 | 0.16 | -0.01 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.01 | -0.01 | -0.01 | -0.13 | 0.52 | 0.02 | 0.16 | 0.10 | -0.16 | -0.20 | -0.02 | -0.12 | 0.26 | 0.35 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.52 | -0.55% | 1.03% | 8.1% |
| 2 | -0.47 | 0.22 | -0.65% | 0.71% | 5.7% |
| 5 | -0.38 | 0.20 | -0.54% | 0.57% | 4.5% |
| 10 | -0.25 | 0.27 | -0.35% | 0.48% | 3.8% |
| 20 | -0.07 | 0.40 | -0.10% | 0.43% | 3.4% |
| 40 | 0.07 | 0.49 | 0.10% | 0.38% | 3.0% |
| 60 | 0.11 | 0.51 | 0.18% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.31 | 0.28 | 0.28 | 0.26 | 0.25 | 0.24 | 0.24 | 0.25 | 0.25 | 0.25 | 0.24 | 0.24 | 0.25 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 2.14 | 1.23 | 2.14 | 1.23 | 2.57 | 2.20 |
| 2013 | 0.18 | -1.16 | -2.54 | -1.16 | -2.54 | 0.64 | 0.08 |
| 2014 | 0.53 | 1.55 | 0.30 | 1.55 | 0.30 | 0.70 | 0.13 |
| 2015 | 0.75 | 2.02 | 1.01 | 2.02 | 1.01 | 1.07 | 0.66 |
| 2016 | 0.39 | -0.19 | -1.19 | -0.19 | -1.19 | -0.37 | -0.79 |
| 2017 | 0.66 | 0.55 | -0.54 | 0.55 | -0.54 | 0.20 | -0.19 |
| 2018 | 0.45 | 1.67 | 0.60 | 1.67 | 0.60 | 1.66 | 1.22 |
| 2019 | -0.19 | -1.05 | -2.17 | -1.05 | -2.17 | -1.71 | -2.17 |
| 2020 | -0.01 | -1.40 | -1.93 | -1.40 | -1.93 | -1.33 | -1.62 |
| 2021 | 0.69 | 2.61 | 1.66 | 2.61 | 1.66 | 2.65 | 2.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -79% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.82% against 0.73%).
- Against the market: long side 0.59% a year (Sharpe 0.53), short side 0.14% (Sharpe 0.13; positive = its names lagged the market); long share 81%. Raw: long 8.46%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.15% | 0.22 | 0.29 |
| mid | 20% | 0.14% | 0.19 | 0.32 |
| high | 60% | 0.44% | 0.50 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.060% | 8.2% | 878 |
| GME@2004-01-02 | GME | -0.049% | -6.8% | 1858 |
| STRP@2013-08-01 |  | -0.048% | -6.5% | 505 |
| CSC@2004-01-02 |  | -0.046% | -6.3% | 994 |
| HPQ@2004-01-02 | HPQ | 0.043% | 5.9% | 2334 |
| TSRO@2012-06-28 |  | -0.041% | -5.6% | 1026 |
| ANR@2005-02-15 | ANR | 0.040% | 5.4% | 503 |
| MW@2004-01-02 | TLRD | -0.037% | -5.1% | 1780 |
| AAPL@2004-01-02 | AAPL | 0.036% | 4.9% | 2391 |
| PRTA@2012-12-21 | PRTA | -0.036% | -4.9% | 1519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00231 | 103.9% | -0.2405% | -3.3% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01239 | 18.5% | -0.2297% | -3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2178% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00123 | 151.2% | -0.1866% | -2.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00161 | 114.4% | -0.1842% | -2.5% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01648 | 9.3% | 0.1529% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00101 | 134.8% | -0.1366% | -1.9% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.00410 | -32.0% | 0.1312% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00087 | 146.0% | -0.1266% | -1.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00117 | 108.0% | -0.1266% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.31 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **77,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
