# r2_an14_rc_valuation_vs_fundamental__upx

Within upgrades: +1 with a raised target (F), -1 without one (N or V), DECAY 42 (gated z: upgraded names only).

Family AN, catalogue idea AN14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.47 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.41 / -0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 212% / 27% / 134% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / -0.37% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.04 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | -0.34 | -0.36 |
| residual Sharpe after momentum and reversal | -0.47 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.41 | -0.14 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.00 | 0.74 |
| P&L t-stat, gross, unsmoothed | -0.47 | -0.55 |
| Sharpe, gross, best-net half-life | -0.29 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.25 |
| best-net half-life | 40 | 60 |
| style R² | 0.45 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.27 | **-0.47** | 0.30 | -0.03 | 0.31 |
| unsmoothed (h0) | -0.34 | -0.48 | 0.26 | -0.08 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.29 | -0.03 | 0.00 | -0.10 | -0.25 | 0.59 | 0.04 | -0.08 | 0.36 | -0.07 | 0.06 | 0.14 | 0.15 | 0.08 | 0.45 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.34 | -3.12% | 1.84% | 14.6% |
| 2 | -0.97 | -0.46 | -2.90% | 1.27% | 10.1% |
| 5 | -0.80 | -0.37 | -2.33% | 1.01% | 8.1% |
| 10 | -0.65 | -0.27 | -1.83% | 0.81% | 6.4% |
| 20 | -0.61 | -0.28 | -1.61% | 0.62% | 4.9% |
| 40 | -0.61 | -0.29 | -1.41% | 0.48% | 3.8% |
| 60 | -0.63 | -0.32 | -1.36% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.08 | 0.02 | -0.01 | 0.08 | 0.17 | 0.09 | 0.05 | 0.03 | 0.01 | -0.04 | -0.03 | -0.03 | -0.00 | -0.05 | -0.02 | -0.08 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.21 | -0.72 | -1.05 | -0.07 | -0.69 | -0.31 | -0.59 |
| 2023 | 0.02 | 0.35 | -0.10 | -0.70 | -1.49 | -0.28 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.27

- Top 1% of name-days: 212% of the gross P&L (27% of the absolute contributions); top 10 names: 134%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -1.16% against -0.77%).
- Against the market: long side 0.26% a year (Sharpe 0.10), short side -1.03% (Sharpe -0.55; positive = its names lagged the market); long share -34%. Raw: long 1.19%, short -1.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | 0.21% | 0.17 | 0.14 |
| mid | -22% | 0.17% | 0.11 | 0.31 |
| high | 149% | -1.14% | -0.61 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SRAQ@2016-04-15 | PR | -0.361% | 47.0% | 501 |
| CUTR@2004-03-31 | CUTR | -0.332% | 43.2% | 461 |
| FGEN@2014-11-14 | FGEN | 0.286% | -37.3% | 376 |
| CREE@2004-01-02 | WOLF | -0.242% | 31.5% | 501 |
| GPS@2004-01-02 | GPS | 0.223% | -29.0% | 501 |
| DOCN@2021-03-24 | DOCN | -0.215% | 28.0% | 97 |
| RARE@2014-01-31 | RARE | -0.213% | 27.8% | 501 |
| NVCR@2015-10-02 | NVCR | 0.206% | -26.8% | 501 |
| YNDX@2011-05-24 |  | -0.195% | 25.3% | 40 |
| MRTX@2013-07-15 | MRTX | -0.187% | 24.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00590 | 68.5% | 0.4039% | -26.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00425 | -83.1% | 0.3535% | -23.1% | yes |
| 2023-07-28 | RETA@2016-05-26 | RETA | 0.00581 | 54.0% | 0.3136% | -20.5% |  |
| 2023-08-28 | NVCR@2015-10-02 | NVCR | -0.00697 | -37.5% | 0.2616% | -17.1% |  |
| 2023-01-05 | SI@2019-11-07 | SI | 0.00601 | -42.7% | -0.2569% | 16.8% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00484 | 49.2% | 0.2384% | -15.6% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | 0.00549 | -43.1% | -0.2365% | 15.5% |  |
| 2022-10-03 | MYOV@2016-10-27 | MYOV | 0.00652 | 36.1% | 0.2352% | -15.4% |  |
| 2023-04-26 | ENPH@2012-03-30 | ENPH | -0.00914 | -25.7% | 0.2351% | -15.4% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00372 | -57.7% | -0.2150% | 14.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -1.38% against -1.03%).
- Against the market: long side 1.36% a year (Sharpe 0.49), short side -2.38% (Sharpe -1.05; positive = its names lagged the market); long share -134%. Raw: long 2.28%, short -3.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | 0.07% | 0.04 | 0.13 |
| mid | 61% | -0.63% | -0.36 | 0.30 |
| high | 46% | -0.47% | -0.22 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FGEN@2014-11-14 | FGEN | 0.404% | -39.2% | 79 |
| ENPH@2012-03-30 | ENPH | 0.299% | -29.0% | 304 |
| SRAQ@2016-04-15 | PR | -0.284% | 27.6% | 271 |
| EOG@2004-01-02 | EOG | -0.283% | 27.5% | 263 |
| VRNS@2014-02-28 | VRNS | 0.274% | -26.6% | 178 |
| INDO@2019-12-19 | INDO | 0.274% | -26.6% | 42 |
| DOCN@2021-03-24 | DOCN | -0.268% | 26.0% | 89 |
| XYLw@2011-10-13 | XYL | 0.263% | -25.6% | 333 |
| CUTR@2004-03-31 | CUTR | -0.263% | 25.5% | 45 |
| PTON@2019-09-26 | PTON | -0.256% | 24.8% | 141 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00628 | -83.1% | 0.5223% | -25.5% | yes |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00711 | -57.7% | -0.4104% | 20.0% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00652 | 49.2% | 0.3210% | -15.7% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00457 | -60.9% | 0.2783% | -13.6% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | 0.00704 | -38.5% | -0.2707% | 13.2% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00386 | 68.5% | 0.2640% | -12.9% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | -0.00630 | 40.1% | -0.2523% | 12.3% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | 0.00496 | 49.4% | 0.2449% | -12.0% |  |
| 2023-04-26 | ENPH@2012-03-30 | ENPH | -0.00913 | -25.7% | 0.2350% | -11.5% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | 0.00536 | -43.1% | -0.2311% | 11.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.04 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **7,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
