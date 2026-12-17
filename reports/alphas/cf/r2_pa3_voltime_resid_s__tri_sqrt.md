# r2_pa3_voltime_resid_s__tri_sqrt

The __tri kernel on returns x (Vbar / dv)^0.5 clipped to [1/3, 3].

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.87 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 146% / 14% / -8% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -1.08 |
| IC t-stat (Newey-West, 10 lags) | -1.63 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / 1.56% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.25 |
| residual Sharpe after momentum and reversal | 0.87 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.27 |
| rank IC x 100 | -0.32 | -0.37 |
| IC t-stat | -1.63 | -1.77 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.40 |
| Sharpe, gross, best-net half-life | 0.58 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.87** | -0.28 | 0.15 | 0.40 |
| unsmoothed (h0) | 0.36 | 0.38 | -0.01 | 0.31 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.34 | -0.04 | -0.02 | 0.01 | 0.33 | -0.55 | -0.23 | 0.03 | -0.36 | 0.05 | -0.01 | -0.12 | -0.06 | 0.02 | 0.43 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 0.36 | -3.66% | 4.17% | 33.1% |
| 2 | -0.76 | 0.30 | -1.56% | 1.94% | 15.4% |
| 5 | -0.56 | 0.24 | -1.16% | 1.40% | 11.1% |
| 10 | -0.37 | 0.31 | -0.77% | 1.16% | 9.2% |
| 20 | -0.11 | 0.46 | -0.24% | 1.00% | 7.9% |
| 40 | 0.08 | 0.54 | 0.19% | 0.88% | 7.0% |
| 60 | 0.16 | 0.58 | 0.43% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.22 | -0.22 | -0.17 | -0.12 | -0.11 | -0.16 | -0.09 | -0.10 | -0.03 | -0.09 | -0.15 | -0.21 | -0.15 | -0.23 | -0.23 | -0.23 | -0.23 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.64 | 0.55 | 0.18 | -0.48 | -2.32 | 0.55 | 0.18 |
| 2023 | -0.01 | 0.61 | 0.15 | 1.54 | -0.99 | 0.61 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: 146% of the gross P&L (14% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.08% against 1.50%).
- Against the market: long side -0.05% a year (Sharpe -0.03), short side 1.56% (Sharpe 1.13; positive = its names lagged the market); long share -3%. Raw: long 0.79%, short 0.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.21% | -0.16 | 0.35 |
| mid | 101% | 1.51% | 1.19 | 0.34 |
| high | 14% | 0.21% | 0.17 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.312% | 20.8% | 187 |
| NINE@2018-01-19 | NINE | -0.217% | -14.4% | 81 |
| PRVB@2018-07-24 |  | 0.212% | 14.1% | 81 |
| CRTX@2019-05-09 | CRTX | 0.200% | 13.3% | 39 |
| PSAC@2020-09-02 | FFIE | -0.193% | -12.9% | 18 |
| RNA@2020-06-12 | RNA | -0.183% | -12.2% | 210 |
| MOTV@2004-06-25 | FRGE | -0.132% | -8.8% | 64 |
| NAKD@2015-12-18 | CENN | -0.116% | -7.7% | 20 |
| RLAY@2020-07-16 | RLAY | 0.102% | 6.8% | 397 |
| YNDX@2011-05-24 |  | -0.101% | -6.7% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00370 | 165.7% | 0.6134% | 20.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00177 | 259.7% | 0.4603% | 15.4% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00274 | 95.5% | 0.2618% | 8.8% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00259 | 82.0% | 0.2120% | 7.1% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | -0.00339 | -49.9% | 0.1692% | 5.7% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | 0.00344 | -44.3% | -0.1524% | -5.1% |  |
| 2022-01-26 | CRTX@2019-05-09 | CRTX | -0.00473 | -31.5% | 0.1489% | 5.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00108 | 135.8% | 0.1469% | 4.9% |  |
| 2023-10-04 | NUVL@2021-07-29 | NUVL | -0.00386 | 35.6% | -0.1374% | -4.6% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00178 | 66.5% | 0.1185% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 243% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.53% against 0.76%).
- Against the market: long side -0.07% a year (Sharpe -0.06), short side 0.82% (Sharpe 0.80; positive = its names lagged the market); long share -9%. Raw: long 0.79%, short -0.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -102% | -0.78% | -0.74 | 0.34 |
| mid | 149% | 1.14% | 1.11 | 0.33 |
| high | 53% | 0.40% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RSVA@2021-01-05 | ENVX | 0.129% | 17.0% | 500 |
| RUN@2015-08-05 | RUN | 0.126% | 16.6% | 501 |
| CVNA@2017-04-28 | CVNA | -0.118% | -15.5% | 481 |
| NOVA@2019-07-25 | NOVA | 0.113% | 14.8% | 501 |
| MARA@2014-07-28 | MARA | -0.107% | -14.0% | 481 |
| RYTM@2017-10-05 | RYTM | -0.099% | -13.0% | 416 |
| RXDX@2021-03-12 | RXDX | 0.097% | 12.8% | 147 |
| SI@2019-11-07 | SI | -0.094% | -12.3% | 314 |
| NNOX@2020-08-21 | NNOX | -0.083% | -10.9% | 501 |
| CYTK@2004-04-29 | CYTK | 0.079% | 10.3% | 496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00073 | 268.1% | 0.1945% | 12.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00106 | 165.7% | 0.1753% | 11.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00059 | 259.7% | 0.1529% | 10.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00106 | 109.2% | 0.1158% | 7.6% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00126 | 81.8% | -0.1029% | -6.8% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00122 | 82.0% | 0.0996% | 6.6% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00119 | 75.9% | -0.0900% | -5.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00076 | 118.4% | -0.0894% | -5.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00101 | 87.5% | -0.0883% | -5.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00060 | 124.8% | -0.0753% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.37 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
