# r2_fc32_cash_confirmation__fade_h10

__fade (e x conf = |e| c) held 10 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 12% / -24% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 2.18 |
| IC t-stat (Newey-West, 10 lags) | 3.25 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0080 / 2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.07% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | -0.11 |
| residual Sharpe after momentum and reversal | 0.39 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.31 |
| rank IC x 100 | 0.38 | 0.37 |
| IC t-stat | 3.25 | 2.84 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.17 |
| Sharpe, gross, best-net half-life | 0.45 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.39** | 0.26 | 0.01 | 0.47 |
| unsmoothed (h0) | -0.05 | -0.10 | 0.16 | -0.03 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.23 | 0.09 | 0.01 | -0.00 | -0.17 | 0.65 | 0.04 | 0.04 | 0.22 | -0.04 | -0.01 | 0.15 | 0.01 | 0.23 | 0.49 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | -0.05 | -4.49% | 4.18% | 33.1% |
| 2 | -1.54 | -0.57 | -4.05% | 2.38% | 18.9% |
| 5 | -1.23 | -0.44 | -2.78% | 1.57% | 12.5% |
| 10 | -1.06 | -0.32 | -2.24% | 1.33% | 10.6% |
| 20 | -0.13 | 0.30 | -0.25% | 0.59% | 4.7% |
| 40 | -0.11 | 0.24 | -0.22% | 0.48% | 3.8% |
| 60 | 0.10 | 0.45 | 0.19% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.34 | 0.31 | 0.33 | 0.31 | 0.32 | 0.31 | 0.37 | 0.33 | 0.25 | 0.25 | 0.28 | 0.18 | 0.13 | 0.02 | 0.01 | 0.10 | 0.07 | 0.15 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.15 | 0.21 | -0.13 | -0.88 | -2.24 | 0.21 | -0.13 |
| 2023 | 0.61 | 0.72 | 0.35 | 0.82 | -0.54 | 0.72 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -116% of the gross P&L (12% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.10% against 0.88%).
- Against the market: long side 0.83% a year (Sharpe 0.65), short side 0.07% (Sharpe 0.06; positive = its names lagged the market); long share 93%. Raw: long 1.71%, short -0.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.27% | 0.29 | 0.34 |
| mid | 15% | 0.13% | 0.14 | 0.31 |
| high | 55% | 0.48% | 0.47 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APAT@2004-01-02 | CLFD | -0.175% | -19.9% | 274 |
| SNTA@2007-02-06 | MDGL | -0.174% | -19.8% | 501 |
| MARA@2014-07-28 | MARA | -0.157% | -17.9% | 481 |
| IMGN@2004-01-02 | IMGN | -0.128% | -14.6% | 206 |
| ELF@2016-09-22 | ELF | 0.125% | 14.2% | 501 |
| WFRD@2021-06-02 | WFRD | 0.105% | 11.9% | 357 |
| OKTA@2017-04-07 | OKTA | 0.102% | 11.7% | 501 |
| CENX@2004-01-02 | CENX | 0.102% | 11.6% | 462 |
| CDXS@2010-04-22 | CDXS | -0.097% | -11.1% | 252 |
| LESL@2020-10-29 | LESL | 0.090% | 10.3% | 373 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00136 | 268.1% | -0.3640% | -20.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00180 | 135.8% | -0.2441% | -14.0% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00117 | 118.4% | -0.1379% | -7.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00120 | 109.2% | 0.1313% | 7.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00146 | -74.6% | 0.1088% | 6.2% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00173 | -60.9% | 0.1055% | 6.1% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | -0.00159 | -63.8% | 0.1012% | 5.8% |  |
| 2023-11-28 | CABA@2019-10-25 | CABA | 0.00363 | -26.8% | -0.0973% | -5.6% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00108 | 82.5% | -0.0895% | -5.1% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00176 | -49.0% | -0.0864% | -5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 2154% of the gross P&L (23% of the absolute contributions); top 10 names: 1249%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against -0.14%).
- Against the market: long side 1.97% a year (Sharpe 0.62), short side -2.12% (Sharpe -0.57; positive = its names lagged the market); long share -1348%. Raw: long 2.63%, short -2.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2180% | 3.13% | 1.45 | 0.20 |
| mid | 514% | -0.74% | -0.44 | 0.20 |
| high | 1766% | -2.54% | -1.09 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.918% | 639.0% | 75 |
| APAT@2004-01-02 | CLFD | -0.596% | 414.7% | 50 |
| BYND@2019-05-02 | BYND | -0.570% | 397.0% | 80 |
| SMTC@2004-01-02 | SMTC | -0.488% | 339.5% | 73 |
| ARCT@2017-11-16 | ARCT | 0.474% | -329.7% | 80 |
| SPLK@2012-04-19 | SPLK | -0.427% | 297.3% | 80 |
| PLCE@2004-01-02 | PLCE | 0.376% | -262.0% | 79 |
| SNPS@2004-01-02 | SNPS | 0.364% | -253.6% | 75 |
| SPB@2010-03-18 | SPB | -0.357% | 248.5% | 80 |
| BLI@2004-01-02 | BIG | 0.347% | -241.6% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-28 | GME@2004-01-02 | GME | -0.03720 | 24.8% | -0.9216% | 322.7% |  |
| 2022-03-22 | GME@2004-01-02 | GME | -0.02473 | 30.7% | -0.7598% | 266.0% |  |
| 2022-10-25 | SNAP@2017-03-02 | SNAP | -0.04156 | 15.5% | -0.6452% | 225.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00465 | 135.8% | -0.6306% | 220.8% |  |
| 2023-03-22 | MARA@2014-07-28 | MARA | -0.04869 | -12.3% | 0.5984% | -209.5% |  |
| 2023-03-24 | MARA@2014-07-28 | MARA | -0.07166 | -7.7% | 0.5505% | -192.8% |  |
| 2023-03-27 | MARA@2014-07-28 | MARA | -0.05860 | -9.0% | 0.5252% | -183.9% |  |
| 2023-03-23 | MARA@2014-07-28 | MARA | -0.05574 | 8.7% | -0.4872% | 170.6% |  |
| 2023-03-31 | ARCT@2017-11-16 | ARCT | 0.02982 | 16.1% | 0.4812% | -168.5% |  |
| 2022-03-21 | COUP@2016-10-06 | COUP | 0.05002 | 9.2% | 0.4602% | -161.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.13 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **5,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
