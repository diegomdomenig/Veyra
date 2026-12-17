# r2_pr2_lowrisk_short_leg_kink__lin

Control: minus the iv63 percentile, linear (no kink).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.54** |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.78 / 1.59 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.45 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 3.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.26 |
| Sharpe, net, traded one session later | 1.23 |
| Sharpe, net of the cost model ($100M) | 1.00 |
| annual return, net of 5 bps | 2.87% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.09% / 1.32% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: -0.09.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.54 | 0.43 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 1.30 | 0.41 |
| residual Sharpe after momentum and reversal | 1.78 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.45 | 0.47 |
| rank IC x 100 | 0.59 | 1.98 |
| IC t-stat | 3.05 | 2.67 |
| P&L t-stat, gross, unsmoothed | 2.09 | 0.67 |
| Sharpe, gross, best-net half-life | 1.54 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.26 | 0.38 |
| best-net half-life | 40 | 60 |
| style R² | 0.45 | 0.97 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.54 | **1.78** | -0.18 | 0.04 | 0.18 |
| unsmoothed (h0) | 1.30 | 1.59 | -0.21 | 0.12 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.17 | -0.28 | -0.08 | -0.10 | -0.08 | -0.38 | -0.12 | -0.02 | -0.11 | 0.20 | 0.14 | 0.08 | 0.11 | -0.07 | 0.45 | 1.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.75 | 1.30 | 1.88% | 1.11% | 8.8% |
| 2 | 0.95 | 1.31 | 2.35% | 0.66% | 5.2% |
| 5 | 1.02 | 1.34 | 2.50% | 0.53% | 4.2% |
| 10 | 1.10 | 1.39 | 2.65% | 0.46% | 3.7% |
| 20 | 1.19 | 1.47 | 2.83% | 0.41% | 3.3% |
| 40 | 1.26 | 1.54 | 2.87% | 0.38% | 3.0% |
| 60 | 1.25 | 1.53 | 2.75% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.59 | 0.59 | 0.57 | 0.52 | 0.58 | 0.56 | 0.54 | 0.52 | 0.54 | 0.54 | 0.54 | 0.54 | 0.52 | 0.54 | 0.52 | 0.56 | 0.56 | 0.56 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.73 | 1.58 | 1.33 | 1.20 | 0.71 | 1.58 | 1.33 |
| 2023 | 0.44 | 1.49 | 1.19 | 1.44 | 0.81 | 1.49 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.54

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.45 (return a year 3.28% against 3.50%).
- Against the market: long side 2.09% a year (Sharpe 1.59), short side 1.32% (Sharpe 0.96; positive = its names lagged the market); long share 61%. Raw: long 2.92%, short 0.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.42% | 0.41 | 0.29 |
| mid | 55% | 1.94% | 1.67 | 0.34 |
| high | 33% | 1.14% | 1.16 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.171% | 4.9% | 314 |
| SIVB@2004-01-02 |  | 0.168% | 4.8% | 314 |
| CVNA@2017-04-28 | CVNA | 0.166% | 4.7% | 481 |
| RETA@2016-05-26 |  | 0.157% | 4.5% | 439 |
| NVAX@2004-01-02 | NVAX | -0.132% | -3.8% | 501 |
| AMC@2013-12-18 | AMC | -0.131% | -3.8% | 417 |
| TRHC@2016-09-29 | TRHC | -0.131% | -3.7% | 83 |
| CUTR@2004-03-31 | CUTR | -0.129% | -3.7% | 461 |
| NVCR@2015-10-02 | NVCR | -0.122% | -3.5% | 501 |
| IMGN@2004-01-02 | IMGN | 0.109% | 3.1% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00057 | 259.7% | 0.1471% | 2.1% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00146 | 99.7% | 0.1459% | 2.1% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00183 | -60.4% | 0.1104% | 1.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00080 | 135.8% | 0.1087% | 1.6% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | 0.00196 | -53.6% | -0.1049% | -1.5% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | -0.00104 | 95.5% | -0.0997% | -1.4% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00181 | -55.0% | 0.0996% | 1.4% |  |
| 2022-07-08 | SRG@2015-07-06 | SRG | -0.00123 | 80.3% | -0.0990% | -1.4% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00161 | 57.7% | 0.0931% | 1.3% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | 0.00261 | -34.8% | -0.0908% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.30

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 3.10% against 3.25%).
- Against the market: long side 2.02% a year (Sharpe 1.46), short side 1.06% (Sharpe 0.71; positive = its names lagged the market); long share 66%. Raw: long 2.85%, short 0.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.21% | 0.20 | 0.30 |
| mid | 66% | 2.16% | 1.72 | 0.34 |
| high | 27% | 0.88% | 0.86 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.197% | 6.1% | 439 |
| NVCR@2015-10-02 | NVCR | -0.176% | -5.4% | 501 |
| CUTR@2004-03-31 | CUTR | -0.156% | -4.8% | 461 |
| GCP@2016-02-04 | AMV | -0.146% | -4.5% | 248 |
| AMC@2013-12-18 | AMC | -0.145% | -4.5% | 417 |
| SIVB@2004-01-02 |  | 0.143% | 4.4% | 314 |
| EBIX@2004-01-02 | EBIX | -0.128% | -3.9% | 482 |
| TRHC@2016-09-29 | TRHC | -0.114% | -3.5% | 83 |
| TPIC@2016-07-22 | TPIC | -0.110% | -3.4% | 439 |
| EVA@2015-04-29 | EVA | 0.104% | 3.2% | 332 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00138 | 198.9% | 0.2745% | 4.3% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00261 | 95.5% | 0.2489% | 3.9% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | 0.00240 | 42.3% | 0.1013% | 1.6% |  |
| 2023-08-14 | BTAI@2018-03-08 | BTAI | 0.00241 | -41.5% | -0.0999% | -1.5% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | 0.00184 | -53.6% | -0.0988% | -1.5% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00147 | -60.4% | 0.0890% | 1.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00033 | 259.7% | 0.0869% | 1.3% |  |
| 2023-08-28 | NVCR@2015-10-02 | NVCR | 0.00227 | -37.5% | -0.0851% | -1.3% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00100 | 81.8% | -0.0822% | -1.3% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00122 | 65.6% | 0.0799% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.79 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
