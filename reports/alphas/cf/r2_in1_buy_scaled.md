# r2_in1_buy_scaled

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size ln(1 + bps of market cap) capped at ln 51, linearly decayed over 40 sessions, summed over owners.

Family IN, catalogue idea IN1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.93 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.02 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 239% / 15% / -29% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0050 / 0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 1.37% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.15 |
| residual Sharpe after momentum and reversal | 0.93 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.39 |
| rank IC x 100 | 0.54 | 0.06 |
| IC t-stat | 1.55 | 0.22 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.22 |
| Sharpe, gross, best-net half-life | 0.81 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.81 | **0.93** | -0.10 | 0.03 | 0.12 |
| unsmoothed (h0) | 0.44 | 0.51 | -0.10 | 0.06 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.10 | -0.17 | -0.15 | -0.02 | 0.08 | -0.29 | -0.10 | -0.09 | -0.04 | 0.35 | 0.35 | 0.16 | 0.40 | -0.04 | 0.36 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.44 | -0.41% | 0.99% | 7.9% |
| 2 | -0.26 | 0.27 | -0.50% | 0.76% | 6.0% |
| 5 | -0.16 | 0.31 | -0.30% | 0.65% | 5.1% |
| 10 | -0.04 | 0.40 | -0.07% | 0.55% | 4.4% |
| 20 | 0.17 | 0.58 | 0.30% | 0.47% | 3.7% |
| 40 | 0.35 | 0.74 | 0.59% | 0.40% | 3.2% |
| 60 | 0.43 | 0.81 | 0.69% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.49 | 0.52 | 0.60 | 0.59 | 0.62 | 0.61 | 0.60 | 0.60 | 0.66 | 0.71 | 0.77 | 0.71 | 0.74 | 0.79 | 0.80 | 0.77 | 0.69 | 0.68 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.69 | 1.28 | 0.88 | 0.09 | -0.58 | 1.28 | 0.88 |
| 2023 | 0.39 | 0.33 | -0.05 | 0.77 | 0.14 | 0.33 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.81

- Top 1% of name-days: 239% of the gross P&L (15% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.60% against 1.32%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side 1.37% (Sharpe 1.24; positive = its names lagged the market); long share -4%. Raw: long 0.86%, short 0.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.24% | -0.23 | 0.36 |
| mid | 35% | 0.46% | 0.49 | 0.33 |
| high | 83% | 1.10% | 1.27 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | -0.290% | -22.0% | 378 |
| SMCI@2007-03-29 | SMCI | 0.164% | 12.5% | 376 |
| XM@2021-01-28 |  | -0.139% | -10.6% | 355 |
| BHVN@2022-10-04 | BHVN | 0.132% | 10.0% | 62 |
| GMHI@2019-03-25 | LAZR | -0.126% | -9.6% | 400 |
| MNDL@2013-06-12 | APPS | -0.126% | -9.6% | 461 |
| TDW@2004-01-02 | TDW | 0.121% | 9.2% | 270 |
| RSVA@2021-01-05 | ENVX | 0.120% | 9.1% | 500 |
| CVNA@2017-04-28 | CVNA | -0.119% | -9.0% | 481 |
| CDLX@2018-02-09 | CDLX | -0.115% | -8.7% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00286 | -67.2% | -0.1918% | -7.3% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00270 | -62.6% | -0.1688% | -6.4% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00260 | 53.7% | 0.1400% | 5.3% |  |
| 2023-05-05 | RILY@2015-07-16 | RILY | 0.00451 | 30.6% | 0.1380% | 5.3% |  |
| 2023-08-25 | DOMO@2018-06-29 | DOMO | 0.00362 | -35.8% | -0.1295% | -4.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00047 | 268.1% | -0.1248% | -4.8% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00146 | -80.4% | -0.1176% | -4.5% | yes |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.00220 | 50.7% | 0.1117% | 4.3% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.00206 | -53.4% | -0.1100% | -4.2% |  |
| 2023-02-10 | LGF@2004-01-02 | LGF.A | 0.00427 | 25.3% | 0.1082% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 415% of the gross P&L (19% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.12% against 0.84%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 0.85% (Sharpe 0.55; positive = its names lagged the market); long share -2%. Raw: long 0.90%, short -0.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.17% | -0.15 | 0.36 |
| mid | 38% | 0.32% | 0.28 | 0.32 |
| high | 82% | 0.69% | 0.64 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | 0.251% | 29.9% | 190 |
| KOD@2018-10-04 | KOD | -0.219% | -26.1% | 40 |
| BBIO@2019-06-27 | BBIO | -0.193% | -23.0% | 501 |
| BAND@2017-11-10 | BAND | -0.182% | -21.7% | 501 |
| SI@2019-11-07 | SI | 0.180% | 21.5% | 314 |
| CDLX@2018-02-09 | CDLX | -0.176% | -21.0% | 293 |
| FCBP@2004-01-02 |  | -0.174% | -20.7% | 501 |
| SMCI@2007-03-29 | SMCI | 0.173% | 20.6% | 376 |
| HMST@2012-02-10 | HMST | 0.170% | 20.3% | 461 |
| IHRT@2019-07-18 | IHRT | -0.167% | -19.9% | 313 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00445 | -80.4% | -0.3582% | -21.5% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00364 | 71.8% | 0.2617% | 15.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00303 | -67.2% | -0.2032% | -12.2% |  |
| 2023-08-02 | GSAH@2018-07-30 | VRT | 0.00550 | 29.2% | 0.1610% | 9.7% |  |
| 2023-11-02 | SBGI@2004-01-02 | SBGI | 0.00447 | 34.3% | 0.1533% | 9.2% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | 0.00364 | 40.1% | 0.1460% | 8.8% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.00458 | 31.6% | 0.1450% | 8.7% |  |
| 2023-08-25 | DOMO@2018-06-29 | DOMO | 0.00404 | -35.8% | -0.1448% | -8.7% |  |
| 2023-02-01 | RPD@2015-07-17 | RPD | 0.00462 | 31.2% | 0.1443% | 8.7% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00336 | -42.9% | -0.1442% | -8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.65 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **918**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
