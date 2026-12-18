# r2_sh3_svr_band_decomposition__slow_large

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band, traded in the more liquid half only (63-session dollar volume through t-1; hold 5).

Family SH, catalogue idea SH3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **2.22** |
| Sharpe, gross, unsmoothed | 2.14 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 2.24 / 2.15 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 2.16 / 2.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 37% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.87 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 2.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.83 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.82 |
| Sharpe, net, traded one session later | 1.82 |
| Sharpe, net of the cost model ($100M) | 1.71 |
| annual return, net of 5 bps | 3.03% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.99% / 1.70% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.22 | 1.69 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 2.14 | 1.67 |
| residual Sharpe after momentum and reversal | 2.24 | 2.06 |
| Sharpe, gross, returns clipped at ±30% | 2.16 | 1.64 |
| rank IC x 100 | 0.25 | 0.35 |
| IC t-stat | 1.85 | 2.11 |
| P&L t-stat, gross, unsmoothed | 2.87 | 2.56 |
| Sharpe, gross, best-net half-life | 2.21 | 1.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.83 | 1.41 |
| best-net half-life | 20 | 10 |
| style R² | 0.33 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 2.22 | **2.24** | 0.07 | -0.03 | 0.06 |
| unsmoothed (h0) | 2.14 | 2.15 | 0.07 | -0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.31 | -0.21 | 0.09 | 0.07 | 0.00 | -0.09 | 0.21 | 0.00 | -0.36 | 0.22 | -0.17 | -0.03 | -0.16 | -0.03 | -0.00 | 0.33 | 2.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.56 | 2.14 | 2.74% | 0.75% | 6.0% |
| 2 | 1.66 | 2.12 | 2.88% | 0.54% | 4.3% |
| 5 | 1.76 | 2.18 | 3.00% | 0.47% | 3.7% |
| 10 | 1.82 | 2.22 | 3.04% | 0.42% | 3.3% |
| 20 | 1.83 | 2.21 | 3.03% | 0.38% | 3.0% |
| 40 | 1.81 | 2.16 | 3.02% | 0.35% | 2.8% |
| 60 | 1.71 | 2.06 | 2.89% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.25 | 0.24 | 0.25 | 0.24 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 | 0.23 | 0.21 | 0.19 | 0.22 | 0.23 | 0.20 | 0.22 | 0.22 | 0.22 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.60 | 2.99 | 2.60 | 2.79 | 2.25 | 3.03 | 2.66 |
| 2023 | -0.10 | 1.33 | 0.92 | 1.37 | 0.75 | 1.27 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 2.22

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 2.16 (return a year 3.56% against 3.71%).
- Against the market: long side 1.95% a year (Sharpe 1.16), short side 1.79% (Sharpe 1.12; positive = its names lagged the market); long share 52%. Raw: long 2.84%, short 0.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.07% | -0.97 | 0.00 |
| mid | 56% | 2.09% | 1.54 | 0.36 |
| high | 46% | 1.69% | 1.30 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.290% | 7.8% | 481 |
| FRC@2010-12-09 |  | 0.261% | 7.0% | 333 |
| GSAH@2018-07-30 | VRT | 0.188% | 5.1% | 501 |
| W@2014-10-02 | W | 0.168% | 4.5% | 501 |
| SI@2019-11-07 | SI | 0.158% | 4.3% | 314 |
| BLDw@2015-06-17 | BLD | 0.105% | 2.8% | 501 |
| SBNY@2004-03-23 |  | 0.105% | 2.8% | 314 |
| MASI@2007-08-08 | MASI | 0.100% | 2.7% | 501 |
| RIVN@2021-11-10 | RIVN | -0.099% | -2.7% | 290 |
| GMHI@2019-03-25 | LAZR | 0.097% | 2.6% | 399 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00168 | 82.8% | 0.1389% | 1.9% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00145 | 82.0% | -0.1191% | -1.6% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00212 | 56.0% | 0.1190% | 1.6% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.00234 | -49.4% | 0.1154% | 1.6% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.00179 | -61.8% | 0.1106% | 1.5% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00194 | -55.0% | 0.1068% | 1.4% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.00236 | -43.3% | 0.1021% | 1.4% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | -0.00224 | -43.0% | 0.0965% | 1.3% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00108 | 82.5% | 0.0894% | 1.2% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | 0.00179 | 49.3% | 0.0885% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 2.14

- Top 1% of name-days: 40% of the gross P&L (10% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 2.11 (return a year 3.64% against 3.75%).
- Against the market: long side 1.94% a year (Sharpe 1.10), short side 1.85% (Sharpe 1.14; positive = its names lagged the market); long share 51%. Raw: long 2.82%, short 0.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.10 | 0.00 |
| mid | 51% | 1.92% | 1.46 | 0.36 |
| high | 49% | 1.82% | 1.35 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.277% | 7.4% | 333 |
| CVNA@2017-04-28 | CVNA | 0.207% | 5.5% | 480 |
| GSAH@2018-07-30 | VRT | 0.177% | 4.7% | 501 |
| W@2014-10-02 | W | 0.165% | 4.4% | 501 |
| SBNY@2004-03-23 |  | 0.117% | 3.1% | 314 |
| WAL@2005-06-30 | WAL | 0.116% | 3.1% | 501 |
| SI@2019-11-07 | SI | 0.115% | 3.1% | 314 |
| PAGS@2018-01-24 | PAGS | 0.112% | 3.0% | 378 |
| ANF@2004-01-02 | ANF | -0.100% | -2.7% | 400 |
| BLDw@2015-06-17 | BLD | 0.098% | 2.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00176 | 82.0% | -0.1443% | -1.9% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00182 | 68.5% | -0.1247% | -1.7% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.00247 | -49.4% | 0.1219% | 1.6% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.00193 | -61.8% | 0.1196% | 1.6% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00206 | -55.0% | 0.1134% | 1.5% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00195 | 56.0% | 0.1092% | 1.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00128 | 82.8% | 0.1055% | 1.4% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00154 | 68.4% | -0.1055% | -1.4% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00177 | 58.8% | 0.1042% | 1.4% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.00238 | -43.3% | 0.1032% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.99 | 0.28 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **1,772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
