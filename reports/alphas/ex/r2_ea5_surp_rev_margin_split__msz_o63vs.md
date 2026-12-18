# r2_ea5_surp_rev_margin_split__msz_o63vs

EA5 margin part alone in percent, own-scaled (msz, see __pct), on the releases of __pct, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -106% / 12% / -67% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 3.92 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.44 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.44 |
| residual Sharpe after momentum and reversal | 0.32 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.42 |
| rank IC x 100 | 0.22 | 0.25 |
| IC t-stat | 3.92 | 3.77 |
| P&L t-stat, gross, unsmoothed | 1.13 | 1.25 |
| Sharpe, gross, best-net half-life | 0.40 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.32** | 0.11 | -0.02 | 0.24 |
| unsmoothed (h0) | 0.39 | 0.28 | 0.07 | 0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.04 | 0.00 | 0.04 | -0.05 | 0.43 | 0.04 | 0.19 | 0.11 | -0.27 | -0.22 | -0.14 | -0.18 | 0.12 | 0.24 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.39 | -0.56% | 0.72% | 5.7% |
| 2 | -0.45 | 0.32 | -0.43% | 0.52% | 4.1% |
| 5 | -0.41 | 0.29 | -0.39% | 0.45% | 3.6% |
| 10 | -0.38 | 0.27 | -0.37% | 0.41% | 3.3% |
| 20 | -0.31 | 0.28 | -0.31% | 0.38% | 3.0% |
| 40 | -0.18 | 0.35 | -0.19% | 0.34% | 2.7% |
| 60 | -0.10 | 0.40 | -0.11% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.21 | 0.20 | 0.19 | 0.19 | 0.20 | 0.19 | 0.19 | 0.18 | 0.20 | 0.20 | 0.19 | 0.19 | 0.17 | 0.18 | 0.20 | 0.19 | 0.17 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.07 | -1.72 | -2.05 | -0.98 | -1.67 | -1.72 | -2.05 |
| 2014 | -0.03 | -0.27 | -1.00 | -0.61 | -1.95 | -0.27 | -1.00 |
| 2015 | 0.52 | 0.85 | 0.28 | 1.85 | 0.59 | 0.85 | 0.28 |
| 2016 | 0.17 | 0.02 | -0.59 | 0.61 | -0.71 | 0.02 | -0.59 |
| 2017 | 0.36 | 1.29 | 0.62 | 1.51 | 0.07 | 1.29 | 0.62 |
| 2018 | 0.31 | 1.30 | 0.75 | 0.60 | -0.47 | 1.30 | 0.75 |
| 2019 | -0.25 | -0.31 | -0.86 | -1.07 | -2.18 | -0.31 | -0.86 |
| 2020 | 0.34 | 1.16 | 0.70 | 0.53 | -0.26 | 1.16 | 0.70 |
| 2021 | 0.49 | 1.84 | 1.30 | 1.98 | 0.89 | 1.84 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -106% of the gross P&L (12% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.39% against 0.43%).
- Against the market: long side 0.62% a year (Sharpe 0.34), short side -0.21% (Sharpe -0.12; positive = its names lagged the market); long share 150%. Raw: long 6.99%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.10% | 0.17 | 0.23 |
| mid | 25% | 0.11% | 0.15 | 0.27 |
| high | 51% | 0.22% | 0.35 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESL@2004-01-02 |  | -0.127% | -29.8% | 1451 |
| GIS@2004-01-02 | GIS | -0.080% | -18.9% | 2145 |
| PKE@2004-01-02 | PKE | -0.074% | -17.5% | 67 |
| SJM@2004-01-02 | SJM | 0.070% | 16.6% | 2146 |
| ADBE@2004-01-02 | ADBE | 0.068% | 16.1% | 2146 |
| FDS@2004-01-02 | FDS | -0.060% | -14.1% | 2146 |
| IHS@2005-11-11 | INFO | 0.053% | 12.4% | 2146 |
| ALOG@2004-01-02 |  | -0.051% | -12.0% | 1264 |
| VRNT@2004-01-02 | VRNT | -0.045% | -10.6% | 2146 |
| TSS@2004-01-02 |  | -0.040% | -9.5% | 1558 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-26 | ALOG@2004-01-02 | ALOG | 0.24242 | -2.1% | -0.5057% | -11.9% |  |
| 2013-07-08 | ALOG@2004-01-02 | ALOG | 0.10596 | -4.7% | -0.4979% | -11.7% |  |
| 2013-07-01 | ALOG@2004-01-02 | ALOG | 0.12187 | 3.8% | 0.4652% | 11.0% |  |
| 2013-06-27 | ESL@2004-01-02 | ESL | -0.12521 | 2.2% | -0.2773% | -6.5% |  |
| 2013-07-11 | GIS@2004-01-02 | GIS | -0.11103 | 2.2% | -0.2491% | -5.9% |  |
| 2013-06-27 | VRNT@2004-01-02 | VRNT | -0.07827 | 3.1% | -0.2388% | -5.6% |  |
| 2013-06-26 | ADBE@2004-01-02 | ADBE | 0.07871 | 3.0% | 0.2324% | 5.5% |  |
| 2013-06-26 | FDS@2004-01-02 | FDS | -0.14599 | 1.6% | -0.2301% | -5.4% |  |
| 2013-06-28 | CMTL@2004-01-02 | CMTL | 0.05517 | 3.5% | 0.1954% | 4.6% |  |
| 2013-07-01 | ESL@2004-01-02 | ESL | -0.08632 | 2.1% | -0.1839% | -4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -68% of the gross P&L (11% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.34% against 0.37%).
- Against the market: long side 0.66% a year (Sharpe 0.35), short side -0.30% (Sharpe -0.16; positive = its names lagged the market); long share 183%. Raw: long 7.03%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.06% | -0.10 | 0.23 |
| mid | -4% | -0.01% | -0.02 | 0.27 |
| high | 119% | 0.44% | 0.81 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESL@2004-01-02 |  | -0.099% | -26.9% | 1225 |
| GIS@2004-01-02 | GIS | -0.070% | -19.1% | 2085 |
| PKE@2004-01-02 | PKE | -0.066% | -17.8% | 64 |
| ADBE@2004-01-02 | ADBE | 0.061% | 16.4% | 2117 |
| ALOG@2004-01-02 |  | -0.060% | -16.2% | 1160 |
| SJM@2004-01-02 | SJM | 0.052% | 14.1% | 2055 |
| VRNT@2004-01-02 | VRNT | -0.050% | -13.4% | 1859 |
| CMTL@2004-01-02 | CMTL | 0.038% | 10.2% | 978 |
| FDS@2004-01-02 | FDS | -0.038% | -10.2% | 2048 |
| IHS@2005-11-11 | INFO | 0.033% | 8.9% | 1957 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-26 | ALOG@2004-01-02 | ALOG | 0.24242 | -2.1% | -0.5057% | -13.7% |  |
| 2013-07-08 | ALOG@2004-01-02 | ALOG | 0.08585 | -4.7% | -0.4034% | -10.9% |  |
| 2013-07-01 | ALOG@2004-01-02 | ALOG | 0.09568 | 3.8% | 0.3652% | 9.9% |  |
| 2013-06-27 | VRNT@2004-01-02 | VRNT | -0.08162 | 3.1% | -0.2490% | -6.8% |  |
| 2013-06-26 | ADBE@2004-01-02 | ADBE | 0.07871 | 3.0% | 0.2324% | 6.3% |  |
| 2013-06-26 | FDS@2004-01-02 | FDS | -0.14599 | 1.6% | -0.2301% | -6.2% |  |
| 2013-06-28 | CMTL@2004-01-02 | CMTL | 0.06291 | 3.5% | 0.2229% | 6.0% |  |
| 2013-07-11 | GIS@2004-01-02 | GIS | -0.08319 | 2.2% | -0.1867% | -5.1% |  |
| 2013-07-02 | VRNT@2004-01-02 | VRNT | -0.08027 | -2.2% | 0.1790% | 4.9% |  |
| 2013-06-27 | ESL@2004-01-02 | ESL | -0.07675 | 2.2% | -0.1700% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.16 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **40,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
