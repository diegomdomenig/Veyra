# r2_an78_sr_defended_drop__resp_h42

As ctrl_resp, DECAY over 42 sessions.

Family AN, catalogue idea AN78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.62** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 2.48 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.83 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 13% / -17% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0088 / -2.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.29 |
| Sharpe, net, traded one session later | 1.28 |
| Sharpe, net of the cost model ($100M) | 0.94 |
| annual return, net of 5 bps | 2.67% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 2.43% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.62 | 0.67 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.19 | -0.50 |
| residual Sharpe after momentum and reversal | 2.48 | 1.83 |
| Sharpe, gross, returns clipped at ±30% | 1.83 | 0.69 |
| rank IC x 100 | 0.39 | -0.02 |
| IC t-stat | 1.10 | -0.07 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.71 |
| Sharpe, gross, best-net half-life | 1.62 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.29 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.62 | **2.48** | -0.28 | 0.01 | 0.49 |
| unsmoothed (h0) | -0.19 | -0.14 | -0.16 | 0.08 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.10 | -0.31 | -0.10 | 0.06 | 0.15 | -0.69 | -0.09 | -0.18 | -0.09 | 0.20 | 0.24 | 0.14 | 0.20 | -0.20 | 0.63 | 1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.19 | -1.81% | 1.18% | 9.4% |
| 2 | -0.46 | 0.11 | -0.93% | 0.90% | 7.2% |
| 5 | 0.07 | 0.59 | 0.13% | 0.77% | 6.1% |
| 10 | 0.40 | 0.87 | 0.78% | 0.65% | 5.2% |
| 20 | 0.71 | 1.11 | 1.38% | 0.54% | 4.3% |
| 40 | 0.97 | 1.32 | 1.95% | 0.46% | 3.6% |
| 60 | 1.29 | 1.62 | 2.67% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.39 | 0.40 | 0.41 | 0.46 | 0.48 | 0.55 | 0.59 | 0.54 | 0.58 | 0.61 | 0.57 | 0.61 | 0.55 | 0.56 | 0.58 | 0.60 | 0.54 | 0.50 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.87 | 2.14 | 1.81 | 0.95 | 0.25 | 2.14 | 1.81 |
| 2023 | -0.10 | 1.09 | 0.78 | -1.28 | -1.97 | 1.09 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.62

- Top 1% of name-days: 60% of the gross P&L (13% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 1.83 (return a year 3.60% against 3.34%).
- Against the market: long side 0.90% a year (Sharpe 0.47), short side 2.43% (Sharpe 1.59; positive = its names lagged the market); long share 27%. Raw: long 1.81%, short 1.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.80% | 0.80 | 0.30 |
| mid | 61% | 2.03% | 1.95 | 0.34 |
| high | 15% | 0.51% | 0.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.245% | -7.3% | 314 |
| IMGN@2004-01-02 | IMGN | 0.191% | 5.7% | 210 |
| RYTM@2017-10-05 | RYTM | -0.164% | -4.9% | 437 |
| MOTV@2021-02-01 | FRGE | 0.156% | 4.7% | 64 |
| FRC@2010-12-09 |  | -0.151% | -4.5% | 333 |
| BTAI@2018-03-08 | BTAI | -0.122% | -3.7% | 419 |
| RDFN@2017-07-28 | RDFN | -0.116% | -3.5% | 420 |
| CRNCV@2019-09-16 | CRNC | -0.102% | -3.1% | 501 |
| MRTX@2013-07-15 | MRTX | 0.101% | 3.0% | 501 |
| SMCI@2007-03-29 | SMCI | -0.099% | -3.0% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00315 | 135.8% | 0.4272% | 6.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00206 | 81.7% | 0.1687% | 2.5% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00289 | -57.7% | -0.1666% | -2.5% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00166 | 99.7% | -0.1650% | -2.5% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00284 | 52.2% | 0.1481% | 2.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00048 | 259.7% | -0.1241% | -1.9% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | -0.00210 | 57.5% | -0.1204% | -1.8% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.00277 | -42.2% | -0.1169% | -1.8% |  |
| 2022-01-27 | TGTX@2013-05-30 | TGTX | 0.00270 | -40.5% | -0.1092% | -1.6% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00154 | 69.3% | -0.1066% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: -594% of the gross P&L (18% of the absolute contributions); top 10 names: 272%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.40% against -0.38%).
- Against the market: long side -1.06% a year (Sharpe -0.43), short side 0.67% (Sharpe 0.42; positive = its names lagged the market); long share 277%. Raw: long -0.16%, short -0.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | -0.18% | -0.17 | 0.29 |
| mid | -150% | 0.58% | 0.50 | 0.33 |
| high | 202% | -0.78% | -0.58 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.361% | 94.0% | 333 |
| TGTX@2013-05-30 | TGTX | -0.255% | 66.3% | 416 |
| RYTM@2017-10-05 | RYTM | -0.235% | 61.2% | 437 |
| BBBY@2004-01-02 | BBBY | 0.209% | -54.4% | 190 |
| AKRO@2019-06-20 | AKRO | -0.195% | 50.6% | 291 |
| BBIO@2019-06-27 | BBIO | -0.177% | 46.0% | 501 |
| ZYME@2017-04-28 | ZYME | -0.176% | 45.9% | 501 |
| ASAN@2020-09-30 | ASAN | -0.175% | 45.6% | 501 |
| MRTX@2013-07-15 | MRTX | 0.160% | -41.6% | 501 |
| PLUG@2004-01-02 | PLUG | 0.158% | -41.2% | 482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00466 | -61.5% | -0.2864% | 37.5% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00430 | -62.6% | -0.2691% | 35.2% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | 0.00404 | -49.3% | -0.1990% | 26.0% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | 0.00387 | -49.4% | -0.1911% | 25.0% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | 0.00422 | -43.3% | -0.1828% | 23.9% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00283 | -63.8% | -0.1808% | 23.7% |  |
| 2023-01-05 | SI@2019-11-07 | SI | 0.00411 | -42.7% | -0.1757% | 23.0% |  |
| 2023-08-07 | SAGE@2014-07-18 | SAGE | 0.00302 | -53.6% | -0.1621% | 21.2% |  |
| 2023-10-10 | ETNB@2019-11-11 | ETNB | 0.00421 | -37.1% | -0.1559% | 20.4% |  |
| 2022-05-03 | CHGG@2013-11-13 | CHGG | 0.00469 | -30.3% | -0.1420% | 18.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.41 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **7,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
