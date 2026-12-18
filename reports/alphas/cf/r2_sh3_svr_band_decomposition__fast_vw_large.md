# r2_sh3_svr_band_decomposition__fast_vw_large

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; volume-weighted fast band, more liquid half only.

Family SH, catalogue idea SH3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.21 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.24 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 15% / 2% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -1.48 |
| IC t-stat (Newey-West, 10 lags) | -2.38 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -1.68% |
| daily turnover | 8.3% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.44% / 0.99% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.49 | -0.58 |
| residual Sharpe after momentum and reversal | -0.21 | -0.50 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.42 |
| rank IC x 100 | -0.21 | -0.19 |
| IC t-stat | -2.38 | -1.94 |
| P&L t-stat, gross, unsmoothed | -0.72 | -0.86 |
| Sharpe, gross, best-net half-life | -0.21 | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 | -1.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.21 | **-0.21** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.49 | -0.51 | -0.00 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.03 | 0.16 | 0.03 | 0.14 | 0.24 | 0.01 | 0.07 | -0.11 | -0.05 | -0.03 | -0.16 | -0.29 | -0.16 | -0.05 | 0.22 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.01 | -0.49 | -6.67% | 5.78% | 45.8% |
| 2 | -3.27 | -0.92 | -4.70% | 3.13% | 24.9% |
| 5 | -2.70 | -1.02 | -4.08% | 2.29% | 18.2% |
| 10 | -2.18 | -0.83 | -3.36% | 1.82% | 14.5% |
| 20 | -1.60 | -0.51 | -2.52% | 1.47% | 11.6% |
| 40 | -1.13 | -0.28 | -1.91% | 1.19% | 9.4% |
| 60 | -0.94 | -0.21 | -1.68% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.17 | -0.25 | -0.23 | -0.12 | -0.17 | -0.24 | -0.17 | -0.12 | -0.12 | -0.05 | -0.03 | 0.02 | -0.03 | 0.03 | -0.02 | -0.09 | 0.02 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.19 | 0.03 | -0.66 | -0.47 | -4.66 | 0.03 | -0.66 |
| 2023 | -0.22 | -0.50 | -1.27 | -0.51 | -5.46 | -0.50 | -1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.21

- Top 1% of name-days: -115% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.41% against -0.38%).
- Against the market: long side -1.44% a year (Sharpe -0.71), short side 0.99% (Sharpe 0.53; positive = its names lagged the market); long share 322%. Raw: long -0.51%, short 0.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | -0.16% | -0.54 | 0.02 |
| mid | 323% | -1.23% | -0.87 | 0.40 |
| high | -264% | 1.01% | 0.70 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.332% | -86.9% | 333 |
| SIGA@2004-01-02 | SIGA | -0.259% | 68.0% | 273 |
| VIH@2020-11-19 | BKKT | -0.186% | 48.7% | 64 |
| NNOX@2020-08-21 | NNOX | -0.179% | 46.9% | 124 |
| APP@2021-04-15 | APP | -0.166% | 43.5% | 437 |
| PAGS@2018-01-24 | PAGS | 0.155% | -40.5% | 501 |
| SBNY@2004-03-23 |  | 0.149% | -39.1% | 314 |
| VSPR@2020-11-24 | SKIN | 0.148% | -38.9% | 461 |
| COIN@2021-04-14 | COIN | 0.143% | -37.5% | 437 |
| APLS@2017-11-09 | APLS | -0.143% | 37.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-11 | FHC@2007-07-09 | VERU | 0.00683 | 36.0% | 0.2459% | -32.4% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.00325 | -49.4% | 0.1602% | -21.1% |  |
| 2022-08-18 | FHC@2007-07-09 | VERU | 0.00658 | -21.5% | -0.1412% | 18.6% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.00312 | -43.3% | 0.1352% | -17.8% |  |
| 2022-01-10 | VSPR@2020-11-24 | SKIN | -0.00798 | -16.7% | 0.1333% | -17.6% |  |
| 2022-11-07 | VERV@2021-06-17 | VERV | 0.00420 | -30.5% | -0.1281% | 16.9% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | 0.00239 | -53.6% | -0.1281% | 16.9% |  |
| 2022-02-17 | GHVI@2021-02-02 | MTTR | 0.00726 | -17.4% | -0.1265% | 16.7% |  |
| 2022-08-12 | FHC@2007-07-09 | VERU | 0.00659 | 19.2% | 0.1264% | -16.7% |  |
| 2022-12-19 | AKRO@2019-06-20 | AKRO | 0.00713 | -17.4% | -0.1241% | 16.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.49

- Top 1% of name-days: -13% of the gross P&L (10% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -0.53% against -0.65%).
- Against the market: long side -0.29% a year (Sharpe -0.17), short side -0.38% (Sharpe -0.23; positive = its names lagged the market); long share 43%. Raw: long 0.61%, short -1.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | 0.30 | 0.00 |
| mid | 117% | -0.76% | -0.82 | 0.36 |
| high | -17% | 0.11% | 0.10 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.173% | 26.7% | 189 |
| SNAP@2017-03-02 | SNAP | -0.139% | 21.4% | 501 |
| MARA@2014-07-28 | MARA | 0.138% | -21.3% | 480 |
| CVNA@2017-04-28 | CVNA | -0.120% | 18.5% | 480 |
| MTZ@2004-01-02 | MTZ | -0.120% | 18.5% | 501 |
| BYND@2019-05-02 | BYND | -0.119% | 18.3% | 365 |
| CTLT@2014-07-31 | CTLT | -0.110% | 17.0% | 501 |
| RPD@2015-07-17 | RPD | -0.107% | 16.5% | 455 |
| COIN@2021-04-14 | COIN | 0.105% | -16.1% | 437 |
| NEWR@2014-12-12 |  | -0.104% | 16.0% | 367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00210 | 69.7% | 0.1462% | -11.3% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00154 | 81.7% | -0.1254% | 9.7% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00174 | 68.4% | -0.1192% | 9.2% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | -0.00230 | 49.9% | -0.1149% | 8.9% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00158 | 68.5% | 0.1082% | -8.4% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00210 | 51.2% | -0.1073% | 8.3% |  |
| 2022-05-10 | UPST@2020-12-16 | UPST | 0.00154 | -56.4% | -0.0868% | 6.7% |  |
| 2023-11-10 | PLUG@2004-01-02 | PLUG | 0.00199 | -40.5% | -0.0804% | 6.2% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | -0.00177 | -42.9% | 0.0761% | -5.9% |  |
| 2022-07-22 | SNAP@2017-03-02 | SNAP | 0.00195 | -39.1% | -0.0760% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -2.20 | -0.26 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **1,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
