# r2_fc32_cash_confirmation__tr

e = clip(eps_sue, +-3) / 3 held 60 sessions from the release; from the quarter's 10-Q on e x (1 + conf), conf = sign(e) x c (the 10-Q confirms or cancels the drift position); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.30 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2583% / 11% / -778% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0047 / 1.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / 0.56% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | 0.09 |
| residual Sharpe after momentum and reversal | -0.30 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.24 |
| rank IC x 100 | 0.37 | 0.56 |
| IC t-stat | 1.67 | 2.25 |
| P&L t-stat, gross, unsmoothed | -0.04 | 0.14 |
| Sharpe, gross, best-net half-life | -0.03 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **-0.30** | 0.35 | 0.06 | 0.52 |
| unsmoothed (h0) | -0.03 | -0.30 | 0.31 | -0.01 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.24 | -0.12 | -0.03 | -0.09 | -0.27 | 0.66 | -0.04 | 0.01 | 0.31 | -0.03 | 0.10 | 0.35 | 0.16 | 0.22 | 0.62 | -1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.03 | -1.28% | 0.97% | 7.7% |
| 2 | -0.47 | -0.04 | -0.99% | 0.66% | 5.2% |
| 5 | -0.41 | -0.05 | -0.89% | 0.53% | 4.2% |
| 10 | -0.36 | -0.04 | -0.80% | 0.45% | 3.6% |
| 20 | -0.33 | -0.05 | -0.76% | 0.40% | 3.2% |
| 40 | -0.29 | -0.04 | -0.71% | 0.36% | 2.9% |
| 60 | -0.27 | -0.03 | -0.67% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.38 | 0.41 | 0.42 | 0.45 | 0.44 | 0.44 | 0.43 | 0.42 | 0.42 | 0.42 | 0.42 | 0.45 | 0.44 | 0.44 | 0.44 | 0.44 | 0.42 | 0.39 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.67 | -0.01 | -0.23 | 0.87 | 0.31 | -0.01 | -0.23 |
| 2023 | 0.07 | -0.05 | -0.32 | -1.08 | -1.68 | -0.05 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: 2583% of the gross P&L (11% of the absolute contributions); top 10 names: -778%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.25% against -0.07%).
- Against the market: long side -0.65% a year (Sharpe -0.48), short side 0.56% (Sharpe 0.36; positive = its names lagged the market); long share 700%. Raw: long 0.26%, short -0.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -115% | 0.08% | 0.08 | 0.33 |
| mid | 116% | -0.08% | -0.06 | 0.32 |
| high | 100% | -0.07% | -0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.238% | 333.2% | 314 |
| SMCI@2007-03-29 | SMCI | 0.189% | -264.9% | 376 |
| SNTA@2007-02-06 | MDGL | -0.115% | 161.1% | 501 |
| ELF@2016-09-22 | ELF | 0.114% | -159.6% | 501 |
| RDFN@2017-07-28 | RDFN | 0.113% | -158.3% | 420 |
| OKTA@2017-04-07 | OKTA | 0.109% | -152.6% | 501 |
| BLNK@2018-02-14 | BLNK | 0.106% | -147.8% | 419 |
| ZS@2018-03-16 | ZS | 0.097% | -135.5% | 501 |
| RPD@2015-07-17 | RPD | 0.092% | -128.0% | 501 |
| HMST@2012-02-10 | HMST | 0.090% | -126.1% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00079 | 268.1% | -0.2125% | 149.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00106 | 135.8% | -0.1438% | 101.2% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00118 | 97.0% | -0.1140% | 80.2% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00163 | 69.3% | -0.1132% | 79.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00038 | 259.7% | 0.0992% | -69.7% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00121 | -80.4% | 0.0974% | -68.5% | yes |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00128 | 75.9% | 0.0968% | -68.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00081 | 118.4% | -0.0960% | 67.6% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00160 | -56.7% | -0.0909% | 64.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00093 | 92.9% | -0.0866% | 60.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 2411% of the gross P&L (10% of the absolute contributions); top 10 names: -609%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.18% against -0.06%).
- Against the market: long side 0.51% a year (Sharpe 0.40), short side -0.63% (Sharpe -0.46; positive = its names lagged the market); long share -433%. Raw: long 1.43%, short -1.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 457% | -0.28% | -0.34 | 0.33 |
| mid | 184% | -0.11% | -0.11 | 0.32 |
| high | -541% | 0.34% | 0.29 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | 0.136% | -218.3% | 369 |
| SNTA@2007-02-06 | MDGL | -0.131% | 210.6% | 461 |
| ARCT@2017-11-16 | ARCT | 0.125% | -200.6% | 432 |
| TWOU@2014-03-28 | TWOU | -0.117% | 187.6% | 341 |
| SI@2019-11-07 | SI | -0.101% | 162.3% | 249 |
| RDFN@2017-07-28 | RDFN | 0.100% | -160.3% | 401 |
| HMST@2012-02-10 | HMST | 0.094% | -151.0% | 434 |
| NVAX@2004-01-02 | NVAX | 0.093% | -149.8% | 454 |
| AFRM@2021-01-13 | AFRM | 0.091% | -146.0% | 439 |
| ELF@2016-09-22 | ELF | 0.090% | -143.6% | 453 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00086 | 268.1% | -0.2312% | 186.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00136 | 82.8% | 0.1123% | -90.6% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00111 | 97.0% | -0.1078% | 87.0% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00089 | 118.4% | -0.1048% | 84.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00123 | 81.7% | -0.1008% | 81.3% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00120 | 81.8% | -0.0982% | 79.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00102 | 87.5% | -0.0895% | 72.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00044 | 198.9% | 0.0880% | -71.0% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.00177 | 49.3% | -0.0871% | 70.3% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00106 | -74.6% | -0.0791% | 63.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.13 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **5,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
