# r2_sh12_supplied_rally_reversal__w2

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 2 sessions (window plateau between 1 and 3).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 20% / 5% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.40 |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -2.08 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 8.6% |
| cost-model cost a year | 3.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.88 |
| residual Sharpe after momentum and reversal | 0.96 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.91 |
| rank IC x 100 | 0.22 | 0.17 |
| IC t-stat | 3.02 | 2.61 |
| P&L t-stat, gross, unsmoothed | 2.94 | 2.51 |
| Sharpe, gross, best-net half-life | -0.09 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.96** | -0.02 | 0.06 | 0.03 |
| unsmoothed (h0) | 1.05 | 0.96 | -0.02 | 0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.09 | -0.04 | -0.01 | 0.03 | 0.09 | -0.31 | -0.13 | -0.32 | 0.10 | 0.15 | 0.18 | 0.10 | 0.17 | -0.07 | 0.23 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.40 | 1.05 | -13.20% | 14.60% | 115.9% |
| 2 | -4.12 | 0.56 | -5.52% | 6.02% | 47.7% |
| 5 | -2.54 | 0.28 | -3.27% | 3.38% | 26.9% |
| 10 | -1.71 | 0.20 | -2.23% | 2.24% | 17.8% |
| 20 | -1.27 | 0.06 | -1.75% | 1.59% | 12.6% |
| 40 | -0.99 | -0.04 | -1.52% | 1.22% | 9.7% |
| 60 | -0.88 | -0.09 | -1.48% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.15 | 0.01 | 0.03 | 0.06 | -0.02 | 0.05 | -0.03 | -0.02 | 0.05 | 0.01 | 0.06 | 0.27 | 0.20 | 0.22 | 0.17 | 0.19 | 0.23 | 0.16 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.36 | -11.40 | 0.36 | -11.40 | 1.05 | 0.00 |
| 2013 | -0.10 | -0.20 | -13.70 | -0.20 | -13.70 | 0.33 | -0.82 |
| 2014 | 0.50 | 2.34 | -8.84 | 2.34 | -8.84 | 0.09 | -0.62 |
| 2015 | 0.61 | 3.60 | -6.53 | 3.60 | -6.53 | -1.41 | -2.24 |
| 2016 | 0.46 | 2.11 | -7.35 | 2.11 | -7.35 | 1.23 | 0.21 |
| 2017 | 0.04 | 1.39 | -10.57 | 1.39 | -10.57 | -1.34 | -2.45 |
| 2018 | 0.28 | 1.43 | -9.65 | 1.43 | -9.65 | -0.14 | -1.02 |
| 2019 | -0.14 | -0.59 | -10.02 | -0.59 | -10.02 | -1.06 | -1.99 |
| 2020 | 0.50 | 0.45 | -5.84 | 0.45 | -5.84 | -0.63 | -1.23 |
| 2021 | -0.18 | 0.35 | -6.91 | 0.35 | -6.91 | 0.75 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 48% of the gross P&L (20% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.65% against 1.65%).
- Against the market: long side 0.32% a year (Sharpe 0.16), short side 1.33% (Sharpe 0.63; positive = its names lagged the market); long share 19%. Raw: long 8.20%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.35% | 0.35 | 0.32 |
| mid | 37% | 0.61% | 0.62 | 0.34 |
| high | 42% | 0.69% | 0.78 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.052% | 3.2% | 2281 |
| AMC@2013-12-18 | AMC | -0.050% | -3.0% | 1487 |
| RUN@2015-08-05 | RUN | 0.046% | 2.8% | 1298 |
| PCR@2004-01-02 | TPC | -0.045% | -2.7% | 2517 |
| GGC@2004-01-02 |  | 0.043% | 2.6% | 1175 |
| LL@2007-11-09 | LL | 0.041% | 2.5% | 2075 |
| ENOC@2007-05-18 | ENOC | 0.041% | 2.5% | 985 |
| EDIT@2016-02-03 | EDIT | -0.040% | -2.4% | 1217 |
| TCO@2004-01-02 |  | -0.038% | -2.3% | 2264 |
| MEOH@2004-01-02 | MEOH | 0.037% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00268 | 134.8% | 0.3607% | 2.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00343 | 85.3% | 0.2930% | 1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00274 | 92.7% | 0.2539% | 1.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00270 | 83.0% | 0.2236% | 1.4% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00265 | 83.9% | 0.2227% | 1.4% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00331 | 65.5% | -0.2166% | -1.3% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00287 | 71.6% | 0.2052% | 1.2% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00374 | 53.2% | -0.1988% | -1.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00317 | 62.1% | -0.1967% | -1.2% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00317 | 58.3% | -0.1844% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.26 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **34,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
