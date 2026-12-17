# r2_pa1_etf_resid_s__disp

PA1 traded only on sessions when residual dispersion (PA83, EWMA 5 over its 252-session median) is above its norm; flat otherwise.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.97** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.16 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.96 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 14% / 11% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.96 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0038 / -0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.55% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 1.92% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.55 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.08 | 0.02 |
| residual Sharpe after momentum and reversal | 1.16 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.51 |
| rank IC x 100 | -0.38 | -0.40 |
| IC t-stat | -0.97 | -0.91 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.03 |
| Sharpe, gross, best-net half-life | 0.97 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.28 |
| best-net half-life | 60 | 40 |
| style R² | 0.30 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.97 | **1.16** | -0.17 | 0.17 | 0.23 |
| unsmoothed (h0) | -0.08 | -0.22 | 0.04 | 0.29 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.32 | 0.06 | 0.09 | -0.11 | 0.32 | -0.34 | -0.23 | 0.20 | -0.29 | -0.00 | -0.02 | -0.01 | 0.00 | 0.17 | 0.30 | 0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | -0.08 | -2.41% | 2.13% | 16.9% |
| 2 | -0.81 | -0.09 | -1.59% | 1.28% | 10.1% |
| 5 | -0.66 | -0.09 | -1.29% | 0.96% | 7.6% |
| 10 | -0.32 | 0.19 | -0.64% | 0.84% | 6.7% |
| 20 | -0.27 | 0.18 | -0.59% | 0.76% | 6.1% |
| 40 | 0.46 | 0.81 | 1.07% | 0.58% | 4.6% |
| 60 | 0.64 | 0.97 | 1.55% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.47 | -0.45 | -0.58 | -0.30 | -0.11 | -0.02 | 0.17 | 0.07 | 0.04 | -0.07 | -0.19 | -0.23 | 0.01 | -0.12 | -0.19 | -0.32 | -0.40 | -0.16 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.42 | 0.92 | 0.59 | -0.35 | -1.47 | 0.92 | 0.59 |
| 2023 | -0.25 | 1.09 | 0.74 | 0.61 | -0.94 | 1.09 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.97

- Top 1% of name-days: 84% of the gross P&L (14% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.23% against 2.35%).
- Against the market: long side 0.44% a year (Sharpe 0.24), short side 1.92% (Sharpe 1.42; positive = its names lagged the market); long share 19%. Raw: long 1.28%, short 1.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.51% | -0.43 | 0.36 |
| mid | 93% | 2.18% | 1.65 | 0.34 |
| high | 29% | 0.68% | 0.58 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.382% | 16.2% | 164 |
| SIGA@2004-01-02 | SIGA | 0.246% | 10.5% | 274 |
| AEHR@2004-01-02 | AEHR | -0.213% | -9.1% | 501 |
| TMDX@2019-05-02 | TMDX | -0.151% | -6.4% | 501 |
| SHC@2020-11-20 | SHC | -0.149% | -6.4% | 289 |
| AMC@2013-12-18 | AMC | 0.137% | 5.8% | 417 |
| BMEA@2021-04-16 | BMEA | 0.118% | 5.0% | 144 |
| HYFM@2020-12-10 | HYFM | -0.111% | -4.7% | 125 |
| NINE@2018-01-19 | NINE | -0.106% | -4.5% | 33 |
| IMGN@2004-01-02 | IMGN | 0.103% | 4.4% | 208 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00366 | 165.7% | 0.6069% | 13.0% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00254 | 99.7% | -0.2529% | -5.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00194 | 97.0% | -0.1880% | -4.0% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00371 | 50.6% | 0.1877% | 4.0% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00245 | 69.7% | 0.1705% | 3.6% |  |
| 2023-05-05 | RDFN@2017-07-28 | RDFN | -0.00468 | 33.2% | -0.1552% | -3.3% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00305 | 50.3% | -0.1535% | -3.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00098 | 135.8% | 0.1333% | 2.9% |  |
| 2023-05-01 | NNOX@2020-08-21 | NNOX | -0.00168 | 68.4% | -0.1150% | -2.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00058 | 198.9% | -0.1144% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: -519% of the gross P&L (10% of the absolute contributions); top 10 names: 198%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.21% against -0.17%).
- Against the market: long side -0.28% a year (Sharpe -0.27), short side 0.10% (Sharpe 0.10; positive = its names lagged the market); long share 156%. Raw: long 1.41%, short -1.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 195% | -0.32% | -0.43 | 0.15 |
| mid | -253% | 0.42% | 0.47 | 0.15 |
| high | 158% | -0.26% | -0.26 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.101% | 60.5% | 199 |
| CVNA@2017-04-28 | CVNA | -0.100% | 59.8% | 204 |
| AEHR@2004-01-02 | AEHR | -0.065% | 39.2% | 204 |
| ENTA@2013-03-21 | ENTA | -0.061% | 36.4% | 214 |
| FVRR@2019-06-13 | FVRR | 0.057% | -34.1% | 220 |
| X@2004-01-02 | X | -0.057% | 33.9% | 219 |
| TGI@2004-01-02 | TGI | -0.056% | 33.4% | 218 |
| TUP@2004-01-02 | TUP | -0.054% | 32.3% | 137 |
| UPST@2020-12-16 | UPST | 0.053% | -31.7% | 213 |
| BLI@2004-01-02 | BIG | 0.052% | -31.3% | 200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00120 | 58.8% | 0.0707% | -21.4% |  |
| 2022-02-28 | YNDX@2011-05-24 |  | 0.00123 | -55.0% | -0.0677% | 20.4% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00093 | 67.7% | 0.0627% | -18.9% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00115 | -53.6% | 0.0615% | -18.6% |  |
| 2022-02-25 | FTCH@2018-09-21 | FTCH | 0.00146 | 39.4% | 0.0576% | -17.4% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | 0.00106 | 51.4% | 0.0547% | -16.5% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00121 | 44.9% | -0.0544% | 16.4% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00101 | 52.6% | 0.0530% | -16.0% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | -0.00118 | -43.0% | 0.0508% | -15.3% |  |
| 2022-07-15 | CDXS@2010-04-22 | CDXS | -0.00112 | -44.7% | 0.0500% | -15.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.36 | -0.55 |

## Trials

Trials in this window, every evaluation counted: **190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
