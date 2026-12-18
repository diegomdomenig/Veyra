# r2_pr46_lottery_x_cgo__gain

Lot x max(xr(CGO), 0): the gain side only (mirror of __loss).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / -0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -113% / 13% / 12% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.41.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.53 | -0.37 |
| residual Sharpe after momentum and reversal | 0.10 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.30 |
| rank IC x 100 | -0.00 | -0.21 |
| IC t-stat | -0.04 | -2.38 |
| P&L t-stat, gross, unsmoothed | -1.38 | -1.07 |
| Sharpe, gross, best-net half-life | 0.34 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **0.10** | 0.35 | -0.01 | 0.64 |
| unsmoothed (h0) | -0.53 | -0.34 | 0.16 | -0.26 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.16 | 0.04 | 0.06 | -0.01 | -0.06 | 0.73 | 0.00 | 0.27 | 0.29 | -0.32 | -0.29 | -0.16 | -0.19 | 0.23 | 0.64 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.13 | -0.53 | -3.75% | 2.58% | 20.5% |
| 2 | -1.45 | -0.52 | -2.51% | 1.36% | 10.8% |
| 5 | -1.10 | -0.41 | -1.92% | 0.96% | 7.6% |
| 10 | -0.77 | -0.22 | -1.38% | 0.73% | 5.8% |
| 20 | -0.40 | 0.03 | -0.74% | 0.55% | 4.4% |
| 40 | -0.10 | 0.25 | -0.19% | 0.43% | 3.4% |
| 60 | 0.02 | 0.34 | 0.04% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.00 | -0.03 | -0.02 | -0.03 | 0.03 | 0.02 | 0.01 | 0.02 | 0.05 | 0.06 | 0.07 | 0.08 | 0.06 | 0.10 | 0.07 | 0.07 | 0.11 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.01 | -0.44 | -0.37 | -2.96 | 0.01 | -0.44 |
| 2013 | 0.14 | 2.51 | 2.02 | 1.57 | -1.25 | 2.51 | 2.02 |
| 2014 | 0.20 | 0.30 | -0.17 | 0.61 | -1.95 | 0.30 | -0.17 |
| 2015 | -0.04 | 0.48 | 0.19 | -0.11 | -2.06 | 0.48 | 0.19 |
| 2016 | -0.20 | -1.50 | -1.94 | -2.05 | -4.54 | -1.50 | -1.94 |
| 2017 | -0.07 | 1.23 | 0.82 | 0.27 | -2.05 | 1.23 | 0.82 |
| 2018 | 0.09 | 0.60 | 0.22 | -0.15 | -2.59 | 0.60 | 0.22 |
| 2019 | -0.06 | 0.32 | -0.02 | -0.16 | -2.39 | 0.32 | -0.02 |
| 2020 | -0.41 | -0.00 | -0.20 | -1.86 | -2.62 | -0.00 | -0.20 |
| 2021 | 0.21 | 0.53 | 0.24 | -0.37 | -2.13 | 0.53 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: -113% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.79% against 0.67%).
- Against the market: long side 0.98% a year (Sharpe 0.45), short side -0.29% (Sharpe -0.27; positive = its names lagged the market); long share 143%. Raw: long 8.84%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.18% | 0.17 | 0.32 |
| mid | 64% | 0.43% | 0.47 | 0.32 |
| high | 9% | 0.06% | 0.07 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -8.6% | 2285 |
| RNG@2013-09-27 | RNG | 0.051% | 7.6% | 1435 |
| GNRC@2010-02-11 | GNRC | 0.050% | 7.4% | 2400 |
| NVAX@2004-01-02 | NVAX | -0.047% | -7.0% | 985 |
| NVDA@2004-01-02 | NVDA | 0.046% | 6.8% | 2517 |
| SQ@2015-11-19 | SQ | 0.040% | 5.9% | 1100 |
| ODFL@2004-01-02 | ODFL | -0.039% | -5.7% | 2517 |
| NTRA@2015-07-02 | NTRA | 0.038% | 5.6% | 660 |
| NVCR@2015-10-02 | NVCR | 0.035% | 5.3% | 935 |
| SNPS@2004-01-02 | SNPS | -0.035% | -5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00229 | 98.0% | 0.2245% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1885% | -2.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00204 | 83.4% | 0.1705% | 2.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00151 | 95.9% | -0.1450% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1342% | -2.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00186 | 71.5% | 0.1331% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00098 | 134.8% | -0.1318% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1222% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00116 | 103.9% | -0.1202% | -1.8% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00318 | 35.9% | -0.1141% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.53

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -0.86% against -0.92%).
- Against the market: long side -0.43% a year (Sharpe -0.17), short side -0.49% (Sharpe -0.34; positive = its names lagged the market); long share 47%. Raw: long 7.46%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.23% | -0.25 | 0.32 |
| mid | 48% | -0.44% | -0.54 | 0.33 |
| high | 27% | -0.25% | -0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.039% | 4.2% | 985 |
| NVDA@2004-01-02 | NVDA | 0.034% | -3.7% | 2517 |
| LOGI@2004-01-02 | LOGI | 0.034% | -3.6% | 2517 |
| DXPE@2004-01-02 | DXPE | -0.033% | 3.5% | 2161 |
| GNRC@2010-02-11 | GNRC | 0.033% | -3.5% | 2400 |
| GME@2004-01-02 | GME | -0.031% | 3.3% | 2285 |
| WRLD@2004-01-02 | WRLD | -0.029% | 3.2% | 2517 |
| ERII@2008-07-02 | ERII | -0.028% | 3.0% | 1120 |
| PNK@2004-01-02 |  | 0.027% | -2.9% | 1719 |
| ODFL@2004-01-02 | ODFL | -0.027% | 2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00103 | 193.5% | 0.1995% | -2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00127 | 98.0% | 0.1243% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1089% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00060 | 170.8% | -0.1027% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00075 | 134.8% | -0.1009% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00060 | 151.2% | -0.0905% | 1.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00107 | -84.5% | -0.0903% | 1.0% | yes |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00141 | 62.5% | -0.0881% | 1.0% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00110 | -78.8% | -0.0866% | 0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00089 | 96.0% | 0.0856% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.02 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **26,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
