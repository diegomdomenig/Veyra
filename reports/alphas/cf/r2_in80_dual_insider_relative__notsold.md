# r2_in80_dual_insider_relative__notsold

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; the not-traded leg only: on companies where the owner did not trade, rel = -(the mean a of their other companies); score = its sum over owners (doubt test).

Family IN, catalogue idea IN80; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.74 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.72 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 195% / 17% / 16% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.80 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.28 | 0.32 |
| residual Sharpe after momentum and reversal | 0.74 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.80 |
| rank IC x 100 | -0.11 | -0.15 |
| IC t-stat | -0.42 | -0.64 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.44 |
| Sharpe, gross, best-net half-life | 0.73 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.44 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.73 | **0.74** | -0.03 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.28 | 0.30 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.19 | 0.18 | 0.16 | -0.04 | 0.08 | -0.13 | -0.05 | 0.04 | -0.04 | -0.13 | -0.19 | -0.03 | -0.20 | 0.07 | 0.13 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.28 | -0.67% | 0.87% | 6.9% |
| 2 | -0.39 | 0.17 | -0.64% | 0.67% | 5.3% |
| 5 | -0.29 | 0.23 | -0.47% | 0.58% | 4.6% |
| 10 | -0.10 | 0.39 | -0.15% | 0.52% | 4.1% |
| 20 | 0.12 | 0.59 | 0.18% | 0.45% | 3.5% |
| 40 | 0.28 | 0.73 | 0.39% | 0.38% | 3.0% |
| 60 | 0.20 | 0.65 | 0.27% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | -0.16 | -0.12 | -0.02 | -0.05 | -0.04 | 0.00 | 0.03 | 0.01 | 0.12 | 0.01 | 0.01 | 0.02 | 0.01 | -0.06 | -0.02 | -0.05 | -0.12 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.11 | 0.77 | 0.32 | 0.44 | -0.22 | 0.77 | 0.32 |
| 2023 | -0.33 | 0.68 | 0.24 | 0.09 | -0.63 | 0.68 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.73

- Top 1% of name-days: 195% of the gross P&L (17% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.99% against 1.03%).
- Against the market: long side 0.56% a year (Sharpe 0.44), short side 0.43% (Sharpe 0.46; positive = its names lagged the market); long share 56%. Raw: long 1.48%, short -0.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.35% | 0.37 | 0.26 |
| mid | 91% | 0.93% | 1.08 | 0.31 |
| high | -25% | -0.26% | -0.28 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.253% | 24.7% | 210 |
| PTAC@2020-01-13 | PRCH | 0.182% | 17.8% | 83 |
| QTRX@2017-12-07 | QTRX | -0.154% | -15.1% | 501 |
| GBT@2015-08-12 |  | 0.146% | 14.2% | 210 |
| IPOE@2020-11-30 | SOFI | -0.127% | -12.4% | 439 |
| DMYT@2020-04-23 | RSI | -0.125% | -12.2% | 125 |
| KRTX@2019-06-28 | KRTX | -0.123% | -12.0% | 480 |
| EVA@2015-04-29 | EVA | 0.112% | 10.9% | 378 |
| PANW@2012-07-20 | PANW | -0.108% | -10.6% | 501 |
| FORM@2004-01-02 | FORM | 0.107% | 10.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00296 | 135.8% | 0.4024% | 19.7% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00257 | 71.8% | -0.1846% | -9.1% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00182 | 81.8% | 0.1492% | 7.3% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00175 | -83.1% | -0.1451% | -7.1% | yes |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00173 | -80.4% | 0.1388% | 6.8% | yes |
| 2023-10-13 | SGH@2017-05-24 | SGH | 0.00306 | -44.4% | -0.1360% | -6.7% |  |
| 2023-10-04 | NUVL@2021-07-29 | NUVL | 0.00360 | 35.6% | 0.1282% | 6.3% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.00255 | -47.1% | -0.1201% | -5.9% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | 0.00258 | 45.4% | 0.1173% | 5.7% |  |
| 2022-08-04 | GBT@2015-08-12 | GBT | 0.00281 | 41.4% | 0.1163% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: 396% of the gross P&L (21% of the absolute contributions); top 10 names: 177%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.32% against 0.45%).
- Against the market: long side 0.83% a year (Sharpe 0.60), short side -0.40% (Sharpe -0.34; positive = its names lagged the market); long share 192%. Raw: long 1.76%, short -1.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 175% | 0.79% | 0.76 | 0.26 |
| mid | 40% | 0.18% | 0.18 | 0.30 |
| high | -115% | -0.52% | -0.47 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.220% | 48.6% | 378 |
| KOD@2018-10-04 | KOD | 0.193% | 42.6% | 40 |
| IMGN@2004-01-02 | IMGN | 0.189% | 41.9% | 210 |
| QTRX@2017-12-07 | QTRX | -0.165% | -36.4% | 501 |
| BIGC@2020-08-05 | BIGC | 0.164% | 36.2% | 501 |
| RDFN@2017-07-28 | RDFN | 0.161% | 35.5% | 420 |
| PTAC@2020-01-13 | PRCH | 0.156% | 34.6% | 83 |
| ARQT@2020-01-31 | ARQT | 0.153% | 33.8% | 251 |
| SEDG@2015-03-26 | SEDG | -0.138% | -30.6% | 501 |
| DNLI@2017-12-08 | DNLI | -0.134% | -29.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00230 | 135.8% | 0.3119% | 34.7% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00276 | -80.4% | 0.2218% | 24.7% | yes |
| 2022-11-08 | RCM@2017-03-15 | RCM | 0.00285 | -49.8% | -0.1416% | -15.7% |  |
| 2023-12-05 | REPL@2018-07-20 | REPL | -0.00309 | -45.2% | 0.1397% | 15.5% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00258 | 53.7% | -0.1384% | -15.4% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | 0.00254 | 52.0% | 0.1321% | 14.7% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | 0.00285 | -44.4% | -0.1269% | -14.1% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | 0.00269 | 46.5% | 0.1252% | 13.9% |  |
| 2022-12-01 | GIII@2004-01-02 | GIII | 0.00267 | -44.7% | -0.1194% | -13.3% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.00249 | -47.1% | -0.1172% | -13.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.05 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **6,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
