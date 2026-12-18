# r2_pa20_midspectrum_pc_flow

Continuation of mid-spectrum eigenportfolios: sum over PCs 16-60 (252-session PCA of xw, rebuilt every 21 sessions) of loading x the factor's 2-session return over its sd x sqrt 2; bars to t-1.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.91** |
| Sharpe, gross, unsmoothed | -0.71 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.05 / -0.72 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.96 / -0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 14% / 2% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 13.3% |
| cost-model cost a year | 5.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 1.88% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.52 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.71 | -1.53 |
| residual Sharpe after momentum and reversal | 1.05 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.56 |
| rank IC x 100 | 0.00 | -0.14 |
| IC t-stat | 0.00 | -0.95 |
| P&L t-stat, gross, unsmoothed | -1.05 | -2.36 |
| Sharpe, gross, best-net half-life | 0.71 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.91 | **1.05** | 0.16 | -0.20 | 0.28 |
| unsmoothed (h0) | -0.71 | -0.72 | 0.02 | -0.18 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.38 | -0.34 | 0.00 | -0.05 | -0.04 | -0.35 | 0.45 | 0.25 | -0.03 | 0.39 | -0.10 | -0.15 | 0.08 | 0.00 | 0.02 | 0.43 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.28 | -0.71 | -13.31% | 11.76% | 93.3% |
| 2 | -4.02 | -0.34 | -8.10% | 7.17% | 56.9% |
| 5 | -2.05 | 0.37 | -4.37% | 4.91% | 38.9% |
| 10 | -0.91 | 0.80 | -2.02% | 3.55% | 28.1% |
| 20 | -0.29 | 0.91 | -0.68% | 2.56% | 20.3% |
| 40 | -0.18 | 0.70 | -0.45% | 1.91% | 15.2% |
| 60 | -0.05 | 0.71 | -0.12% | 1.67% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.07 | -0.13 | 0.22 | -0.03 | -0.08 | 0.15 | 0.32 | 0.36 | 0.18 | 0.06 | 0.22 | 0.19 | 0.13 | 0.23 | 0.19 | 0.23 | 0.18 | 0.10 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.26 | 1.47 | 0.37 | 0.40 | -5.43 | 0.45 | -0.27 |
| 2023 | -0.26 | 0.25 | -1.08 | -2.20 | -9.88 | 1.00 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.91

- Top 1% of name-days: -25% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.20% against 2.13%).
- Against the market: long side -0.16% a year (Sharpe -0.11), short side 2.29% (Sharpe 1.12; positive = its names lagged the market); long share -8%. Raw: long 0.76%, short 1.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.61% | 1.26 | 0.35 |
| mid | 32% | 0.68% | 0.59 | 0.34 |
| high | -8% | -0.16% | -0.13 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPIC@2016-07-22 | TPIC | 0.160% | 7.5% | 439 |
| HYFM@2020-12-10 | HYFM | 0.143% | 6.7% | 125 |
| INDO@2019-12-19 | INDO | -0.139% | -6.5% | 165 |
| YNDX@2011-05-24 |  | 0.131% | 6.2% | 40 |
| SGAM@2020-12-10 | RDBX | -0.130% | -6.1% | 16 |
| KRNT@2015-04-02 | KRNT | -0.125% | -5.9% | 501 |
| SI@2019-11-07 | SI | 0.125% | 5.9% | 314 |
| RXDX@2021-03-12 |  | -0.119% | -5.6% | 184 |
| STNG@2010-03-31 | STNG | 0.117% | 5.5% | 501 |
| NINE@2018-01-19 | NINE | -0.111% | -5.2% | 78 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00312 | 82.0% | -0.2558% | -6.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00120 | 165.7% | -0.1989% | -4.7% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | 0.00519 | -35.0% | -0.1818% | -4.3% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00173 | 99.7% | 0.1725% | 4.1% |  |
| 2022-05-09 | INDO@2019-12-19 | INDO | 0.00598 | -22.7% | -0.1358% | -3.2% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00226 | -56.7% | -0.1283% | -3.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00187 | 66.5% | -0.1242% | -2.9% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.00371 | 32.0% | -0.1187% | -2.8% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00167 | 69.3% | 0.1156% | 2.7% |  |
| 2023-06-30 | CBAY@2014-06-20 | CBAY | -0.00255 | 39.7% | -0.1010% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.71

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -0.77 (return a year -1.36% against -1.30%).
- Against the market: long side -1.48% a year (Sharpe -1.00), short side 0.18% (Sharpe 0.10; positive = its names lagged the market); long share 113%. Raw: long -0.54%, short -0.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | 0.44% | 0.43 | 0.35 |
| mid | 33% | -0.43% | -0.43 | 0.34 |
| high | 101% | -1.32% | -1.34 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | 0.152% | -11.6% | 477 |
| FTCH@2018-09-21 | FTCH | -0.112% | 8.6% | 307 |
| NET@2019-09-13 | NET | -0.109% | 8.4% | 501 |
| MNDL@2013-06-12 | APPS | -0.108% | 8.3% | 461 |
| RXDX@2021-03-12 | RXDX | -0.104% | 8.0% | 144 |
| TEAM@2015-12-10 | TEAM | -0.101% | 7.7% | 501 |
| APPY@2007-08-28 | RIOT | 0.100% | -7.7% | 410 |
| FLNC@2021-10-28 | FLNC | -0.098% | 7.5% | 288 |
| EBIX@2004-01-02 | EBIX | -0.093% | 7.1% | 482 |
| NSTG@2013-06-26 | NSTG | -0.093% | 7.1% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00092 | 198.9% | -0.1820% | 7.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00100 | 165.7% | -0.1652% | 6.4% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00112 | 118.4% | 0.1322% | -5.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00121 | 109.2% | 0.1316% | -5.1% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00127 | 82.0% | -0.1037% | 4.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00128 | 79.2% | -0.1015% | 3.9% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00109 | 82.5% | 0.0901% | -3.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00099 | 81.7% | -0.0812% | 3.1% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00105 | 75.9% | 0.0799% | -3.1% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00090 | -83.1% | -0.0747% | 2.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | -0.05 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **2,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
