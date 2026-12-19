# r2_nw39_channel_reaction_drift__1530

[1530] composite entered on the news day: FOC group article known by 15:30 of t, |z1530| >= 0.5; sign_g z1530[t] at row t, then sign_g z[t] decayed over t+1 .. t+9.

Family NW, catalogue idea NW39; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.88** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.87 / 1.22 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.51 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 27% / 63% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.42 |
| Sharpe, net, traded one session later | 1.40 |
| Sharpe, net of the cost model ($100M) | 0.82 |
| annual return, net of 5 bps | 3.83% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 3.90% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.88 | 1.74 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.19 | 1.13 |
| residual Sharpe after momentum and reversal | 1.87 | 1.75 |
| Sharpe, gross, returns clipped at ±30% | 1.51 | 1.42 |
| rank IC x 100 | 0.20 | 0.26 |
| IC t-stat | 2.17 | 2.89 |
| P&L t-stat, gross, unsmoothed | 1.60 | 1.60 |
| Sharpe, gross, best-net half-life | 1.88 | 1.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.42 | 1.35 |
| best-net half-life | 20 | 40 |
| style R² | 0.11 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.88 | **1.87** | 0.08 | -0.02 | 0.02 |
| unsmoothed (h0) | 1.19 | 1.22 | 0.01 | -0.18 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | 0.18 | 0.06 | 0.00 | -0.04 | 0.14 | 0.07 | 0.01 | -0.11 | -0.08 | -0.18 | -0.13 | -0.19 | 0.13 | 0.11 | 1.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 1.19 | 0.59% | 5.89% | 46.7% |
| 2 | 0.54 | 1.36 | 2.30% | 3.27% | 25.9% |
| 5 | 0.87 | 1.56 | 3.01% | 2.14% | 17.0% |
| 10 | 1.25 | 1.82 | 3.68% | 1.44% | 11.4% |
| 20 | 1.42 | 1.88 | 3.83% | 0.97% | 7.7% |
| 40 | 1.34 | 1.71 | 3.51% | 0.71% | 5.6% |
| 60 | 1.10 | 1.42 | 2.99% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.15 | 0.07 | 0.10 | 0.04 | 0.13 | 0.09 | 0.11 | 0.06 | 0.09 | 0.04 | 0.10 | 0.13 | 0.11 | 0.13 | 0.15 | 0.06 | 0.13 | 0.13 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.35 | 3.22 | 2.76 | 2.39 | 1.26 | 3.22 | 2.76 |
| 2023 | 0.05 | 0.58 | 0.12 | 0.09 | -0.96 | 0.58 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.88

- Top 1% of name-days: 67% of the gross P&L (27% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 1.51 (return a year 3.67% against 5.05%).
- Against the market: long side 1.10% a year (Sharpe 0.34), short side 3.90% (Sharpe 1.40; positive = its names lagged the market); long share 22%. Raw: long 2.03%, short 3.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.60% | 0.92 | 0.20 |
| mid | 75% | 3.78% | 2.17 | 0.27 |
| high | -7% | -0.33% | -0.21 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AEHR@2004-01-02 | AEHR | 0.496% | 9.8% | 501 |
| DWAC@2021-09-30 | DWAC | 0.331% | 6.6% | 312 |
| MRTX@2013-07-15 | MRTX | 0.329% | 6.5% | 501 |
| VTYX@2021-10-21 | VTYX | 0.328% | 6.5% | 214 |
| TPTX@2019-04-17 |  | 0.305% | 6.0% | 168 |
| PRVB@2018-07-24 |  | 0.303% | 6.0% | 71 |
| SI@2019-11-07 | SI | 0.282% | 5.6% | 173 |
| LNTH@2015-06-25 | LNTH | 0.271% | 5.4% | 501 |
| ZYME@2017-04-28 | ZYME | 0.266% | 5.3% | 501 |
| APRN@2017-06-29 | APRN | 0.262% | 5.2% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.01067 | 66.5% | 0.7096% | 7.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00260 | 259.7% | 0.6746% | 6.7% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | 0.01217 | 50.3% | 0.6120% | 6.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00466 | 118.4% | 0.5513% | 5.5% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00689 | 65.7% | 0.4529% | 4.5% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00469 | -80.6% | 0.3778% | 3.8% | yes |
| 2022-08-05 | SIGA@2004-01-02 | SIGA | -0.01481 | 19.7% | -0.2913% | -2.9% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00346 | 81.7% | 0.2824% | 2.8% |  |
| 2022-12-16 | GOSS@2019-02-08 | GOSS | -0.00873 | 30.0% | -0.2619% | -2.6% |  |
| 2022-12-19 | GOSS@2019-02-08 | GOSS | -0.00867 | -25.6% | 0.2224% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.19

- Top 1% of name-days: -26% of the gross P&L (16% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 7.20% against 6.73%).
- Against the market: long side 2.15% a year (Sharpe 0.45), short side 4.55% (Sharpe 0.96; positive = its names lagged the market); long share 32%. Raw: long 3.11%, short 3.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 2.22% | 0.65 | 0.18 |
| mid | 46% | 3.09% | 0.89 | 0.24 |
| high | 21% | 1.43% | 0.35 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CHRS@2014-11-06 | CHRS | -1.074% | -16.0% | 93 |
| KPTI@2013-11-06 | KPTI | -0.902% | -13.4% | 40 |
| FHC@2007-07-09 | VERU | -0.852% | -12.7% | 31 |
| AVXL@2015-10-28 | AVXL | -0.847% | -12.6% | 47 |
| DWAC@2021-09-30 | DWAC | -0.777% | -11.5% | 120 |
| AEHR@2004-01-02 | AEHR | 0.698% | 10.4% | 128 |
| FRC@2010-12-09 |  | -0.680% | -10.1% | 51 |
| SWTX@2019-09-13 | SWTX | 0.675% | 10.0% | 65 |
| WAL@2005-06-30 | WAL | -0.664% | -9.9% | 20 |
| LNTH@2015-06-25 | LNTH | 0.640% | 9.5% | 50 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-26 | FRC@2010-12-09 | FRC | 0.03906 | -29.8% | -1.1620% | -8.7% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | 0.02492 | -43.3% | -1.0791% | -8.1% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | 0.01953 | -53.6% | -1.0459% | -7.8% |  |
| 2022-12-05 | AVXL@2015-10-28 | AVXL | 0.04530 | -20.5% | -0.9285% | -6.9% |  |
| 2023-02-21 | RTRX@2014-01-10 | TVTX | -0.04584 | 19.5% | -0.8951% | -6.7% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.01764 | 49.2% | -0.8682% | -6.5% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.01522 | -55.0% | 0.8372% | 6.3% |  |
| 2023-04-11 | EBIX@2004-01-02 | EBIX | 0.03538 | 22.1% | 0.7802% | 5.8% |  |
| 2022-09-08 | OPHT@2013-09-25 | ISEE | 0.04188 | 18.3% | 0.7682% | 5.7% |  |
| 2023-09-25 | MORF@2019-06-27 | MORF | 0.02070 | -36.9% | -0.7642% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.52 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **5,664**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
