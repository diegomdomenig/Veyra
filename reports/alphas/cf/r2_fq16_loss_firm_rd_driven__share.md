# r2_fq16_loss_firm_rd_driven__share

Loss firms: R&D / |operating income|, the share of the loss that is R&D, capped at 3 (scale-free).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -152% / 11% / -65% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 27% |
| event IC (scored names only), mean / t-stat | 0.0105 / 2.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.93% / 3.16% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.66 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.66 |
| residual Sharpe after momentum and reversal | 0.27 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.77 |
| rank IC x 100 | 0.45 | 1.09 |
| IC t-stat | 1.48 | 2.87 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.91 |
| Sharpe, gross, best-net half-life | 0.28 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.53 |
| best-net half-life | 60 | 0 |
| style R² | 0.14 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.27** | 0.05 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.20 | 0.19 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.09 | -0.02 | 0.05 | 0.00 | -0.09 | 0.02 | 0.07 | 0.01 | 0.04 | -0.18 | -0.28 | 0.09 | -0.22 | 0.02 | 0.14 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.20 | 0.14% | 0.55% | 4.4% |
| 2 | 0.03 | 0.19 | 0.13% | 0.52% | 4.1% |
| 5 | 0.01 | 0.18 | 0.06% | 0.51% | 4.0% |
| 10 | 0.00 | 0.16 | 0.00% | 0.50% | 4.0% |
| 20 | -0.00 | 0.16 | -0.01% | 0.49% | 3.9% |
| 40 | 0.09 | 0.25 | 0.41% | 0.48% | 3.8% |
| 60 | 0.12 | 0.28 | 0.52% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.47 | 0.47 | 0.49 | 0.48 | 0.47 | 0.50 | 0.52 | 0.52 | 0.48 | 0.50 | 0.42 | 0.46 | 0.45 | 0.43 | 0.43 | 0.43 | 0.41 | 0.38 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.32 | -0.43 | -0.59 | -0.66 | -0.83 | -0.43 | -0.59 |
| 2023 | 0.59 | 1.09 | 0.93 | 1.22 | 1.05 | 1.09 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -152% of the gross P&L (11% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.82% against 1.24%).
- Against the market: long side -1.93% a year (Sharpe -0.23), short side 3.16% (Sharpe 0.38; positive = its names lagged the market); long share -158%. Raw: long -1.12%, short 2.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 118% | 1.46% | 0.54 | 0.41 |
| mid | -110% | -1.37% | -0.47 | 0.36 |
| high | 92% | 1.15% | 0.57 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.903% | -72.6% | 501 |
| NVAX@2004-01-02 | NVAX | -0.506% | -40.7% | 501 |
| CDXS@2010-04-22 | CDXS | -0.415% | -33.4% | 252 |
| GRPN@2011-11-04 | GRPN | 0.411% | 33.1% | 376 |
| ACVA@2021-03-24 | ACVA | -0.407% | -32.8% | 376 |
| PTAC@2020-01-13 | PRCH | 0.389% | 31.3% | 83 |
| LOKB@2021-01-25 | NVTS | 0.311% | 25.0% | 229 |
| APPY@2007-08-28 | RIOT | 0.309% | 24.8% | 234 |
| GDRX@2020-09-23 | GDRX | 0.286% | 23.0% | 161 |
| CDNA@2014-07-17 | CDNA | -0.283% | -22.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00634 | 268.1% | -1.6994% | -68.8% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00664 | 87.5% | 0.5814% | 23.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00640 | -74.6% | 0.4777% | 19.3% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00553 | 79.2% | 0.4377% | 17.7% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00648 | 65.7% | -0.4260% | -17.2% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00637 | 66.5% | -0.4231% | -17.1% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | -0.00841 | -47.9% | 0.4023% | 16.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00149 | 259.7% | -0.3874% | -15.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00540 | 68.5% | 0.3697% | 15.0% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | -0.00708 | 50.7% | -0.3587% | -14.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -340% of the gross P&L (11% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.58% against 0.94%).
- Against the market: long side -2.83% a year (Sharpe -0.30), short side 3.70% (Sharpe 0.41; positive = its names lagged the market); long share -327%. Raw: long -1.98%, short 2.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 151% | 1.41% | 0.49 | 0.41 |
| mid | -217% | -2.04% | -0.69 | 0.36 |
| high | 166% | 1.56% | 0.72 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.897% | -95.6% | 501 |
| CDXS@2010-04-22 | CDXS | -0.493% | -52.6% | 252 |
| NVAX@2004-01-02 | NVAX | -0.484% | -51.7% | 490 |
| GRPN@2011-11-04 | GRPN | 0.437% | 46.6% | 336 |
| ACVA@2021-03-24 | ACVA | -0.427% | -45.5% | 376 |
| PTAC@2020-01-13 | PRCH | 0.404% | 43.1% | 83 |
| APPY@2007-08-28 | RIOT | 0.363% | 38.8% | 234 |
| IMGN@2004-01-02 | IMGN | 0.348% | 37.1% | 210 |
| ENTA@2013-03-21 | ENTA | -0.328% | -35.0% | 501 |
| TRHC@2016-09-29 | TRHC | 0.294% | 31.4% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00640 | 268.1% | -1.7156% | -92.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00720 | 87.5% | 0.6305% | 33.8% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00847 | 65.7% | -0.5569% | -29.9% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00670 | -74.6% | 0.4996% | 26.8% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00713 | 66.5% | -0.4741% | -25.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00574 | 79.2% | 0.4547% | 24.4% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00497 | 82.8% | 0.4115% | 22.1% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | -0.00823 | -47.9% | 0.3937% | 21.1% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00565 | 68.5% | 0.3869% | 20.8% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00731 | 50.3% | -0.3679% | -19.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.23 | 1.09 |

## Trials

Trials in this window, every evaluation counted: **2,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
