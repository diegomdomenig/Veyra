# r2_sh79_flow_in_constrained_names__in_cilo_xflow

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside the bottom third of CI built without its flow component (SH77 components 1, 2, 3 and 6: fails day count, fails level, threshold flag, short interest from 2018; gated).

Family SH, catalogue idea SH79; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.76 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 15% / 40% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -1.03 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.08% / -1.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | -0.02 |
| residual Sharpe after momentum and reversal | 0.76 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.53 |
| rank IC x 100 | -0.10 | -0.11 |
| IC t-stat | -1.03 | -1.05 |
| P&L t-stat, gross, unsmoothed | -0.06 | -0.02 |
| Sharpe, gross, best-net half-life | 0.76 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.76** | -0.02 | 0.03 | 0.02 |
| unsmoothed (h0) | -0.04 | -0.09 | 0.03 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | -0.06 | 0.08 | -0.01 | -0.06 | -0.08 | -0.15 | -0.07 | 0.09 | -0.13 | 0.04 | 0.04 | 0.05 | -0.13 | 0.11 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.49 | -0.04 | -3.08% | 2.80% | 22.2% |
| 2 | -1.42 | 0.13 | -1.84% | 1.77% | 14.1% |
| 5 | -0.94 | 0.28 | -1.24% | 1.38% | 10.9% |
| 10 | -0.54 | 0.47 | -0.72% | 1.12% | 8.9% |
| 20 | -0.29 | 0.56 | -0.38% | 0.88% | 6.9% |
| 40 | -0.11 | 0.63 | -0.14% | 0.72% | 5.7% |
| 60 | 0.08 | 0.76 | 0.11% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.02 | 0.01 | 0.04 | 0.02 | 0.05 | 0.00 | 0.02 | -0.05 | -0.12 | -0.09 | -0.10 | -0.08 | -0.11 | -0.16 | -0.10 | -0.09 | -0.07 | -0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.16 | 1.61 | 0.94 | -0.62 | -3.08 | 1.61 | 0.94 |
| 2023 | -0.03 | -0.21 | -0.90 | 0.64 | -1.82 | -0.21 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: 98% of the gross P&L (15% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.89% against 1.00%).
- Against the market: long side 2.08% a year (Sharpe 0.57), short side -1.10% (Sharpe -0.31; positive = its names lagged the market); long share 212%. Raw: long 3.00%, short -2.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.51% | 0.55 | 0.32 |
| mid | -5% | -0.05% | -0.07 | 0.25 |
| high | 54% | 0.54% | 0.61 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFRD@2021-06-02 | WFRD | -0.141% | -14.1% | 397 |
| SHC@2020-11-20 | SHC | 0.131% | 13.1% | 312 |
| AAON@2004-01-02 | AAON | 0.128% | 12.7% | 501 |
| USM@2004-01-02 | USM | 0.112% | 11.2% | 501 |
| DCT@2020-08-14 |  | -0.101% | -10.1% | 294 |
| IPAR@2004-01-02 | IPAR | 0.092% | 9.2% | 501 |
| INTC@2004-01-02 | INTC | -0.092% | -9.2% | 501 |
| NVDA@2004-01-02 | NVDA | 0.092% | 9.1% | 501 |
| AZEK@2020-06-12 | AZEK | 0.091% | 9.1% | 501 |
| IAAC@2004-01-02 | SNEX | 0.091% | 9.0% | 187 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | 0.00186 | 92.9% | 0.1728% | 8.7% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00364 | 46.5% | -0.1693% | -8.5% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00169 | 99.7% | 0.1684% | 8.5% |  |
| 2022-11-21 | SHC@2020-11-20 | SHC | 0.00412 | 32.9% | 0.1354% | 6.8% |  |
| 2023-12-07 | NAPA@2021-03-18 | NAPA | 0.01111 | -12.0% | -0.1338% | -6.7% |  |
| 2022-02-25 | PLTK@2021-01-15 | PLTK | 0.00636 | 18.2% | 0.1156% | 5.8% |  |
| 2023-05-04 | IAAC@2004-01-02 | SNEX | -0.00885 | -12.9% | 0.1146% | 5.8% |  |
| 2022-11-04 | INCR@2014-11-07 | SYNH | 0.00247 | -46.2% | -0.1141% | -5.7% |  |
| 2022-10-05 | SHC@2020-11-20 | SHC | 0.00988 | -11.1% | -0.1094% | -5.5% |  |
| 2023-08-08 | STV@2004-02-12 | STRL | 0.00481 | 22.3% | 0.1071% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -1416% of the gross P&L (9% of the absolute contributions); top 10 names: -151%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.18% against -0.05%).
- Against the market: long side 1.33% a year (Sharpe 0.34), short side -1.37% (Sharpe -0.36; positive = its names lagged the market); long share -3272%. Raw: long 1.54%, short -1.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 226% | -0.11% | -0.13 | 0.29 |
| mid | 402% | -0.20% | -0.28 | 0.21 |
| high | -528% | 0.26% | 0.29 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HE@2004-01-02 | HE | 0.137% | -278.7% | 431 |
| USM@2004-01-02 | USM | 0.132% | -269.1% | 411 |
| MTW@2004-01-02 | MTW | -0.131% | 266.1% | 231 |
| VEEV@2013-10-16 | VEEV | 0.119% | -241.7% | 470 |
| ISRG@2004-01-02 | ISRG | -0.117% | 239.0% | 470 |
| DLPH@2011-11-17 | APTV | 0.113% | -230.0% | 456 |
| PEG@2004-01-02 | PEG | 0.108% | -219.9% | 470 |
| RBC@2004-01-02 | RRX | -0.096% | 195.7% | 405 |
| BAC@2004-01-02 | BAC | -0.096% | 194.6% | 470 |
| AES@2004-01-02 | AES | -0.095% | 192.7% | 337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | 0.00191 | 92.9% | 0.1773% | -181.4% |  |
| 2022-11-02 | REZI@2018-10-29 | REZI | 0.00437 | -32.2% | -0.1409% | 144.2% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.00285 | -47.1% | 0.1343% | -137.4% |  |
| 2022-11-04 | INCR@2014-11-07 | SYNH | -0.00227 | -46.2% | 0.1048% | -107.2% |  |
| 2022-10-27 | AIMC@2006-12-15 | AIMC | 0.00208 | 48.4% | 0.1008% | -103.2% |  |
| 2023-08-14 | HE@2004-01-02 | HE | -0.00266 | -33.8% | 0.0898% | -91.9% |  |
| 2023-08-22 | FN@2010-06-25 | FN | 0.00280 | 31.6% | 0.0885% | -90.5% |  |
| 2023-08-15 | HE@2004-01-02 | HE | -0.00270 | -31.1% | 0.0838% | -85.7% |  |
| 2022-11-04 | PRLB@2012-02-24 | PRLB | 0.00269 | -31.1% | -0.0837% | 85.6% |  |
| 2023-08-11 | FWRD@2004-01-02 | FWRD | 0.00316 | -25.4% | -0.0802% | 82.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | 0.04 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **6,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
