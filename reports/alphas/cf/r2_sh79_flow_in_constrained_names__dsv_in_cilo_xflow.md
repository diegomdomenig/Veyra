# r2_sh79_flow_in_constrained_names__dsv_in_cilo_xflow

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(Z_63(dsv)) inside the bottom third of CI without its flow component (gated).

Family SH, catalogue idea SH79; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 187% / 14% / 77% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0026 / -1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.08% / -1.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.35 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | -0.17 | -0.19 |
| residual Sharpe after momentum and reversal | 0.48 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.33 |
| rank IC x 100 | -0.06 | -0.05 |
| IC t-stat | -0.63 | -0.56 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.25 |
| Sharpe, gross, best-net half-life | 0.51 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.48** | 0.00 | 0.04 | 0.02 |
| unsmoothed (h0) | -0.17 | -0.20 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.01 | 0.10 | 0.02 | -0.09 | 0.01 | -0.18 | 0.02 | 0.06 | -0.15 | 0.06 | 0.05 | 0.05 | -0.13 | 0.13 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.70 | -0.17 | -3.22% | 2.78% | 22.1% |
| 2 | -1.62 | -0.02 | -2.02% | 1.76% | 14.0% |
| 5 | -1.17 | 0.09 | -1.49% | 1.37% | 10.9% |
| 10 | -0.76 | 0.31 | -0.97% | 1.11% | 8.8% |
| 20 | -0.53 | 0.37 | -0.66% | 0.87% | 6.9% |
| 40 | -0.38 | 0.42 | -0.45% | 0.70% | 5.6% |
| 60 | -0.23 | 0.51 | -0.28% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.03 | 0.02 | 0.05 | 0.04 | 0.00 | 0.03 | -0.03 | -0.03 | -0.01 | -0.01 | -0.04 | -0.07 | -0.06 | -0.11 | -0.11 | -0.07 | -0.02 | 0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.13 | 1.55 | 0.77 | -1.16 | -3.78 | 1.55 | 0.77 |
| 2023 | 0.03 | -0.52 | -1.22 | 0.89 | -1.56 | -0.52 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 187% of the gross P&L (14% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.57% against 0.60%).
- Against the market: long side 2.08% a year (Sharpe 0.56), short side -1.51% (Sharpe -0.42; positive = its names lagged the market); long share 366%. Raw: long 3.01%, short -2.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.47% | 0.48 | 0.31 |
| mid | -65% | -0.39% | -0.52 | 0.25 |
| high | 86% | 0.51% | 0.62 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DCT@2020-08-14 |  | -0.155% | -25.9% | 274 |
| NVDA@2004-01-02 | NVDA | 0.155% | 25.9% | 501 |
| AAON@2004-01-02 | AAON | 0.140% | 23.4% | 501 |
| USM@2004-01-02 | USM | 0.116% | 19.4% | 501 |
| IFSIA@2004-01-02 | TILE | -0.108% | -18.0% | 501 |
| AZEK@2020-06-12 | AZEK | 0.108% | 18.0% | 501 |
| HURN@2004-10-13 | HURN | 0.105% | 17.5% | 501 |
| FARO@2004-01-02 | FARO | 0.101% | 16.8% | 501 |
| VNTw@2020-09-24 | VNT | -0.094% | -15.7% | 501 |
| IPAR@2004-01-02 | IPAR | 0.094% | 15.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | 0.00223 | 92.9% | 0.2072% | 17.4% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00345 | 46.5% | -0.1606% | -13.5% |  |
| 2022-11-04 | INCR@2014-11-07 | SYNH | 0.00246 | -46.2% | -0.1138% | -9.6% |  |
| 2023-05-05 | LASR@2018-04-26 | LASR | 0.00286 | 38.1% | 0.1092% | 9.2% |  |
| 2023-11-01 | PAYC@2014-04-15 | PAYC | 0.00263 | -38.5% | -0.1014% | -8.5% |  |
| 2022-11-11 | RYAN@2021-07-22 | RYAN | -0.00418 | -23.2% | 0.0972% | 8.2% |  |
| 2022-02-16 | ANGI@2011-11-17 | ANGI | 0.00406 | -23.5% | -0.0954% | -8.0% |  |
| 2023-08-09 | LILAK@2015-07-02 | LILAK | -0.00560 | 16.5% | -0.0925% | -7.8% |  |
| 2023-01-26 | XM@2021-01-28 | XM | -0.00260 | 32.9% | -0.0855% | -7.2% |  |
| 2022-08-26 | DOMO@2018-06-29 | DOMO | 0.00304 | -27.8% | -0.0845% | -7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: -287% of the gross P&L (9% of the absolute contributions); top 10 names: -90%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.28% against -0.20%).
- Against the market: long side 1.24% a year (Sharpe 0.32), short side -1.43% (Sharpe -0.37; positive = its names lagged the market); long share -662%. Raw: long 1.45%, short -1.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 176% | -0.35% | -0.39 | 0.29 |
| mid | 117% | -0.23% | -0.33 | 0.21 |
| high | -193% | 0.38% | 0.45 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISRG@2004-01-02 | ISRG | -0.138% | 69.1% | 470 |
| USM@2004-01-02 | USM | 0.134% | -67.1% | 411 |
| MTW@2004-01-02 | MTW | -0.131% | 65.7% | 231 |
| HE@2004-01-02 | HE | 0.112% | -56.2% | 431 |
| DCT@2020-08-14 |  | -0.110% | 55.1% | 180 |
| VEEV@2013-10-16 | VEEV | 0.107% | -53.4% | 470 |
| DLPH@2011-11-17 | APTV | 0.103% | -51.4% | 456 |
| PEG@2004-01-02 | PEG | 0.099% | -49.7% | 470 |
| ADBE@2004-01-02 | ADBE | 0.098% | -49.0% | 470 |
| BA@2004-01-02 | BA | -0.095% | 47.5% | 245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | 0.00209 | 92.9% | 0.1938% | -48.9% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.00331 | -47.1% | 0.1560% | -39.4% |  |
| 2022-11-02 | REZI@2018-10-29 | REZI | 0.00402 | -32.2% | -0.1297% | 32.7% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00186 | 67.7% | -0.1259% | 31.8% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00262 | 46.5% | -0.1216% | 30.7% |  |
| 2022-10-27 | AIMC@2006-12-15 | AIMC | 0.00237 | 48.4% | 0.1148% | -29.0% |  |
| 2022-11-04 | INCR@2014-11-07 | SYNH | -0.00237 | -46.2% | 0.1098% | -27.7% |  |
| 2023-08-22 | FN@2010-06-25 | FN | 0.00312 | 31.6% | 0.0985% | -24.9% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.00218 | 44.6% | -0.0971% | 24.5% |  |
| 2023-08-14 | HE@2004-01-02 | HE | -0.00286 | -33.8% | 0.0965% | -24.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | 0.22 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **6,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
