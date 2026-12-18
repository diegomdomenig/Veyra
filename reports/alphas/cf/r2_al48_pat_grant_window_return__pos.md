# r2_al48_pat_grant_window_return__pos

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; positive parts only, sum max(r_g, 0) / sqrt(weeks) over 26 weeks (the KPSS shape, variant b).

Family AL, catalogue idea AL48; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.09 / -0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -356% / 11% / -303% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 18% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.39% / 1.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.29 | 0.17 |
| residual Sharpe after momentum and reversal | -0.08 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | 0.33 |
| rank IC x 100 | -0.16 | 0.52 |
| IC t-stat | -0.96 | 1.51 |
| P&L t-stat, gross, unsmoothed | -0.46 | 0.28 |
| Sharpe, gross, best-net half-life | -0.06 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.06 | **-0.08** | 0.06 | -0.03 | 0.02 |
| unsmoothed (h0) | -0.29 | -0.29 | 0.03 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.14 | 0.01 | 0.04 | 0.06 | 0.01 | 0.14 | 0.07 | -0.21 | -0.00 | 0.06 | -0.01 | 0.06 | 0.01 | -0.15 | 0.12 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.29 | -1.56% | 0.68% | 5.4% |
| 2 | -0.69 | -0.35 | -1.53% | 0.51% | 4.1% |
| 5 | -0.74 | -0.42 | -1.63% | 0.45% | 3.6% |
| 10 | -0.72 | -0.41 | -1.55% | 0.41% | 3.2% |
| 20 | -0.56 | -0.27 | -1.21% | 0.38% | 3.0% |
| 40 | -0.37 | -0.09 | -0.80% | 0.35% | 2.8% |
| 60 | -0.33 | -0.06 | -0.72% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.12 | -0.16 | -0.16 | -0.16 | -0.19 | -0.20 | -0.19 | -0.20 | -0.19 | -0.23 | -0.23 | -0.24 | -0.25 | -0.23 | -0.21 | -0.17 | -0.18 | -0.19 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.33 | -0.66 | -0.94 | -1.49 | -1.92 | -0.66 | -0.94 |
| 2023 | 0.00 | 0.55 | 0.28 | 0.93 | 0.51 | 0.55 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.06

- Top 1% of name-days: -356% of the gross P&L (11% of the absolute contributions); top 10 names: -303%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.19% against -0.12%).
- Against the market: long side -1.39% a year (Sharpe -0.54), short side 1.24% (Sharpe 0.49; positive = its names lagged the market); long share 976%. Raw: long -0.49%, short 0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 981% | -1.20% | -0.73 | 0.24 |
| mid | -645% | 0.79% | 0.65 | 0.31 |
| high | -236% | 0.29% | 0.17 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GRPN@2011-11-04 | GRPN | -0.256% | 209.6% | 376 |
| MSTR@2004-01-02 | MSTR | 0.240% | -196.2% | 501 |
| CDXS@2010-04-22 | CDXS | -0.239% | 195.4% | 252 |
| WFRD@2021-06-02 | WFRD | 0.221% | -181.2% | 397 |
| VACQ@2020-11-24 | RKLB | 0.215% | -176.2% | 209 |
| ENTA@2013-03-21 | ENTA | -0.204% | 166.7% | 501 |
| RMBS@2004-01-02 | RMBS | 0.196% | -160.6% | 501 |
| STPK@2020-10-08 | STEM | 0.193% | -158.2% | 232 |
| SGFY@2021-02-11 |  | 0.190% | -155.3% | 231 |
| RNA@2020-06-12 | RNA | -0.187% | 153.0% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00447 | -57.7% | -0.2580% | 106.3% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | 0.00740 | -34.8% | -0.2578% | 106.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00090 | 268.1% | -0.2402% | 98.9% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | 0.00680 | -35.0% | -0.2382% | 98.1% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00320 | 68.4% | 0.2190% | -90.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00122 | 135.8% | 0.1651% | -68.0% |  |
| 2023-12-01 | WOR@2004-01-02 | WOR | 0.00423 | -36.5% | -0.1544% | 63.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00184 | -83.1% | 0.1530% | -63.0% | yes |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00221 | 68.5% | 0.1513% | -62.3% |  |
| 2023-12-22 | KRTX@2019-06-28 | KRTX | -0.00311 | 47.7% | -0.1486% | 61.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: -238% of the gross P&L (11% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe -0.47 (return a year -0.98% against -0.63%).
- Against the market: long side -1.10% a year (Sharpe -0.40), short side 0.42% (Sharpe 0.17; positive = its names lagged the market); long share 161%. Raw: long -0.19%, short -0.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 262% | -1.65% | -1.00 | 0.24 |
| mid | -244% | 1.54% | 1.12 | 0.32 |
| high | 81% | -0.51% | -0.30 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.307% | -48.6% | 210 |
| RSVA@2021-01-05 | ENVX | -0.294% | 46.5% | 500 |
| GRPN@2011-11-04 | GRPN | -0.281% | 44.5% | 376 |
| MSTR@2004-01-02 | MSTR | 0.236% | -37.4% | 501 |
| PLUG@2004-01-02 | PLUG | 0.228% | -36.1% | 482 |
| NEWR@2014-12-12 |  | -0.191% | 30.3% | 482 |
| ENTA@2013-03-21 | ENTA | -0.190% | 30.0% | 501 |
| CYTK@2004-04-29 | CYTK | 0.184% | -29.2% | 501 |
| SGFY@2021-02-11 |  | 0.181% | -28.7% | 231 |
| VACQ@2020-11-24 | RKLB | 0.174% | -27.5% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00271 | 135.8% | 0.3678% | -29.3% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00361 | 82.5% | 0.2983% | -23.8% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00435 | -57.7% | -0.2510% | 20.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00123 | 198.9% | 0.2446% | -19.5% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | 0.00618 | -34.8% | -0.2154% | 17.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00314 | 68.4% | 0.2148% | -17.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00187 | 109.2% | 0.2039% | -16.2% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | 0.00580 | -35.0% | -0.2034% | 16.2% |  |
| 2023-02-09 | RDYN@2006-06-28 | CSII | 0.00399 | 48.4% | 0.1929% | -15.4% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | 0.00340 | -53.6% | -0.1822% | 14.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.95 | 0.08 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **3,620**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
