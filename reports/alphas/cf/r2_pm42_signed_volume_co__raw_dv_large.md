# r2_pm42_signed_volume_co__raw_dv_large

__raw_dv, more liquid half of the universe only.

Family PM, catalogue idea PM42; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -1.11 / -1.90 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.33 / -0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 215% / 15% / -53% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.07 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -1.91% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.16% / 1.00% |
| beta to the equal-weighted market | -0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | -0.07 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.67 | -0.32 |
| residual Sharpe after momentum and reversal | -1.11 | -0.97 |
| Sharpe, gross, returns clipped at ±30% | -0.33 | -0.12 |
| rank IC x 100 | 0.23 | 0.38 |
| IC t-stat | 1.01 | 1.22 |
| P&L t-stat, gross, unsmoothed | -1.07 | -0.56 |
| Sharpe, gross, best-net half-life | -0.25 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.85 | 0.90 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.25 | **-1.11** | 0.84 | -0.01 | 0.83 |
| unsmoothed (h0) | -0.67 | -1.90 | 0.76 | -0.07 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.35 | -0.27 | 0.18 | 0.02 | -0.00 | -0.19 | 0.88 | 0.11 | 0.09 | 0.25 | -0.14 | -0.13 | -0.03 | -0.08 | 0.16 | 0.85 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.50 | -0.67 | -10.99% | 7.81% | 62.0% |
| 2 | -1.11 | -0.52 | -5.60% | 2.75% | 21.8% |
| 5 | -0.78 | -0.45 | -4.04% | 1.44% | 11.5% |
| 10 | -0.63 | -0.41 | -3.24% | 0.88% | 7.0% |
| 20 | -0.50 | -0.33 | -2.51% | 0.59% | 4.7% |
| 40 | -0.40 | -0.25 | -1.91% | 0.46% | 3.6% |
| 60 | -0.41 | -0.27 | -1.90% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.26 | 0.19 | 0.18 | 0.24 | 0.15 | 0.19 | 0.24 | 0.22 | 0.33 | 0.22 | 0.31 | 0.29 | 0.24 | 0.20 | 0.24 | 0.14 | 0.20 | 0.21 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.20 | -0.30 | -0.44 | -0.73 | -2.39 | -0.30 | -0.44 |
| 2023 | 0.26 | -0.20 | -0.37 | -0.59 | -2.69 | -0.20 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.25

- Top 1% of name-days: 215% of the gross P&L (15% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -1.56% against -1.21%).
- Against the market: long side -2.16% a year (Sharpe -0.69), short side 1.00% (Sharpe 0.36; positive = its names lagged the market); long share 186%. Raw: long -1.29%, short 0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | -0.05% | -0.30 | 0.02 |
| mid | 43% | -0.52% | -0.27 | 0.35 |
| high | 53% | -0.64% | -0.20 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.194% | -16.1% | 333 |
| SBNY@2004-03-23 |  | 0.179% | -14.8% | 314 |
| UPST@2020-12-16 | UPST | -0.178% | 14.7% | 501 |
| CVNA@2017-04-28 | CVNA | 0.172% | -14.3% | 481 |
| SIGA@2004-01-02 | SIGA | -0.168% | 13.9% | 273 |
| VIH@2020-11-19 | BKKT | -0.168% | 13.9% | 64 |
| FTCH@2018-09-21 | FTCH | 0.163% | -13.5% | 318 |
| HBI@2006-09-06 | HBI | 0.152% | -12.6% | 398 |
| RXDX@2021-03-12 |  | 0.147% | -12.2% | 140 |
| ELF@2016-09-22 | ELF | 0.147% | -12.1% | 243 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00399 | 69.7% | 0.2780% | -11.6% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | 0.00417 | -53.6% | -0.2231% | 9.3% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | 0.00337 | 54.0% | 0.1818% | -7.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00216 | 82.8% | 0.1790% | -7.4% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00319 | -55.0% | 0.1756% | -7.3% |  |
| 2022-08-11 | FHC@2007-07-09 | VERU | 0.00468 | 36.0% | 0.1687% | -7.0% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | 0.00339 | -49.3% | -0.1672% | 7.0% |  |
| 2022-11-07 | FHC@2007-07-09 | VERU | 0.00418 | 39.5% | 0.1651% | -6.9% |  |
| 2022-03-18 | STNE@2018-10-25 | STNE | -0.00323 | 42.0% | -0.1358% | 5.7% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00157 | 82.0% | 0.1289% | -5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.67

- Top 1% of name-days: 112% of the gross P&L (12% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe -0.71 (return a year -3.08% against -2.93%).
- Against the market: long side -1.66% a year (Sharpe -0.52), short side -1.19% (Sharpe -0.54; positive = its names lagged the market); long share 58%. Raw: long -0.82%, short -2.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | 0.71 | 0.00 |
| mid | 46% | -1.34% | -0.75 | 0.34 |
| high | 54% | -1.58% | -0.53 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTON@2019-09-26 | PTON | 0.216% | -7.4% | 479 |
| FRC@2010-12-09 |  | 0.194% | -6.6% | 333 |
| SNAP@2017-03-02 | SNAP | -0.184% | 6.3% | 501 |
| SI@2019-11-07 | SI | 0.175% | -6.0% | 314 |
| UPST@2020-12-16 | UPST | -0.173% | 5.9% | 501 |
| AI@2020-12-09 | AI | 0.167% | -5.7% | 413 |
| SBNY@2004-03-23 |  | 0.153% | -5.2% | 314 |
| ELF@2016-09-22 | ELF | 0.138% | -4.7% | 243 |
| BYND@2019-05-02 | BYND | 0.133% | -4.5% | 350 |
| FTI@2004-01-02 | FTI | 0.132% | -4.5% | 471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00323 | 69.7% | 0.2249% | -3.9% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | 0.00355 | -53.6% | -0.1903% | 3.3% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.00334 | -49.4% | 0.1651% | -2.8% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00275 | -57.7% | 0.1589% | -2.7% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00184 | 82.5% | 0.1520% | -2.6% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00268 | -55.0% | 0.1472% | -2.5% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00250 | 58.8% | -0.1471% | 2.5% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00203 | 68.4% | 0.1389% | -2.4% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00304 | -45.7% | -0.1387% | 2.4% |  |
| 2022-09-28 | BIIB@2004-01-02 | BIIB | -0.00318 | 39.9% | -0.1268% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 5.51 | 0.01 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **2,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
