# r2_pa32_fresh_divergence__ctrl_pa23_1530_z

Control: __ctrl_pa23_1530 with the z transform (like-for-like with __1530_z).

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.04 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 546% / 13% / -181% |
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -1.00 |
| IC t-stat (Newey-West, 10 lags) | -1.59 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0059 / -1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.46% / 0.95% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.13 | -0.01 |
| residual Sharpe after momentum and reversal | 1.04 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.07 |
| rank IC x 100 | -0.59 | -0.79 |
| IC t-stat | -1.59 | -1.67 |
| P&L t-stat, gross, unsmoothed | -0.21 | -0.01 |
| Sharpe, gross, best-net half-life | 0.10 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.92 | 0.94 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **1.04** | -0.89 | 0.06 | 0.91 |
| unsmoothed (h0) | -0.13 | -0.10 | -0.56 | 0.45 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.32 | -0.11 | -0.02 | 0.01 | 0.32 | -0.90 | -0.13 | -0.08 | -0.37 | 0.17 | 0.14 | -0.07 | 0.09 | -0.13 | 0.92 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.13 | -3.14% | 2.36% | 18.7% |
| 2 | -0.36 | -0.04 | -1.51% | 1.11% | 8.8% |
| 5 | -0.23 | 0.01 | -0.99% | 0.79% | 6.3% |
| 10 | -0.16 | 0.03 | -0.72% | 0.61% | 4.9% |
| 20 | -0.09 | 0.06 | -0.44% | 0.50% | 3.9% |
| 40 | -0.06 | 0.08 | -0.30% | 0.43% | 3.4% |
| 60 | -0.03 | 0.10 | -0.16% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.69 | -0.66 | -0.69 | -0.67 | -0.62 | -0.59 | -0.60 | -0.60 | -0.59 | -0.56 | -0.58 | -0.61 | -0.60 | -0.60 | -0.61 | -0.58 | -0.63 | -0.67 | -0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.87 | 0.04 | -0.09 | -0.52 | -1.14 | 0.04 | -0.09 |
| 2023 | -0.31 | 0.18 | 0.04 | 0.33 | -0.32 | 0.18 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: 546% of the gross P&L (13% of the absolute contributions); top 10 names: -181%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.84% against 0.49%).
- Against the market: long side -0.46% a year (Sharpe -0.18), short side 0.95% (Sharpe 0.37; positive = its names lagged the market); long share -93%. Raw: long 0.46%, short 0.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -57% | -0.28% | -0.14 | 0.32 |
| mid | -16% | -0.08% | -0.04 | 0.34 |
| high | 173% | 0.84% | 0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | -0.239% | -49.1% | 372 |
| RETA@2016-05-26 |  | -0.169% | -34.7% | 439 |
| HYFM@2020-12-10 | HYFM | -0.149% | -30.6% | 122 |
| NINE@2018-01-19 | NINE | 0.134% | 27.6% | 78 |
| EHTH@2006-10-13 | EHTH | -0.132% | -27.1% | 189 |
| VRM@2020-06-09 | VRM | -0.120% | -24.6% | 63 |
| BLI@2004-01-02 | BIG | -0.110% | -22.7% | 461 |
| SIGA@2004-01-02 | SIGA | 0.102% | 20.9% | 269 |
| CTRA@2018-11-09 | AMR | -0.100% | -20.6% | 456 |
| WTW@2004-01-02 | WW | -0.099% | -20.4% | 330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00112 | 198.9% | -0.2220% | -22.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00057 | 259.7% | -0.1469% | -15.2% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00311 | -35.0% | 0.1088% | 11.2% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00204 | 50.6% | -0.1033% | -10.7% |  |
| 2022-03-01 | VRM@2020-06-09 | VRM | 0.00207 | -46.5% | -0.0965% | -10.0% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00116 | 82.8% | -0.0958% | -9.9% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00133 | 69.7% | -0.0929% | -9.6% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00131 | 69.3% | -0.0910% | -9.4% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00152 | -56.7% | -0.0864% | -8.9% |  |
| 2023-06-28 | RTP@2020-11-09 | JOBY | -0.00211 | 40.2% | -0.0848% | -8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: -239% of the gross P&L (11% of the absolute contributions); top 10 names: 216%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.26% against -0.53%).
- Against the market: long side -0.75% a year (Sharpe -0.34), short side 0.22% (Sharpe 0.11; positive = its names lagged the market); long share 142%. Raw: long 0.18%, short -0.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 188% | -1.00% | -0.71 | 0.32 |
| mid | -89% | 0.47% | 0.32 | 0.33 |
| high | 0% | -0.00% | -0.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | -0.155% | 29.2% | 368 |
| TGTX@2013-05-30 | TGTX | -0.139% | 26.2% | 413 |
| TMDX@2019-05-02 | TMDX | -0.125% | 23.7% | 501 |
| ARRY@2020-10-15 | ARRY | -0.116% | 21.9% | 501 |
| RDFN@2017-07-28 | RDFN | -0.111% | 20.9% | 407 |
| EVA@2015-04-29 | EVA | -0.105% | 19.9% | 350 |
| NVAX@2004-01-02 | NVAX | -0.103% | 19.4% | 495 |
| CVNA@2017-04-28 | CVNA | -0.098% | 18.6% | 438 |
| GSAH@2018-07-30 | VRT | -0.098% | 18.5% | 471 |
| APPY@2007-08-28 | RIOT | -0.096% | 18.0% | 410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00094 | 118.4% | -0.1115% | 10.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00118 | 87.5% | -0.1037% | 9.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00061 | 165.7% | 0.1006% | -9.6% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00110 | 82.5% | -0.0908% | 8.6% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00136 | -61.5% | -0.0837% | 7.9% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00086 | 97.0% | -0.0831% | 7.9% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00116 | -70.5% | -0.0816% | 7.7% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00099 | 81.7% | 0.0806% | -7.7% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | 0.00130 | 60.9% | 0.0789% | -7.5% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00115 | -67.2% | -0.0770% | 7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.62 | -0.62 | -0.71 |

## Trials

Trials in this window, every evaluation counted: **5,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
