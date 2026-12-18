# r2_ow80_activist_sub5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report (catalogue main).

Family OW, catalogue idea OW80; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.05 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.08 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 45% / -216% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -0.83 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0241 / -1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.20 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.03 | 0.15 |
| residual Sharpe after momentum and reversal | 0.05 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.24 |
| rank IC x 100 | -0.41 | 0.20 |
| IC t-stat | -0.83 | 0.47 |
| P&L t-stat, gross, unsmoothed | 0.05 | 0.21 |
| Sharpe, gross, best-net half-life | 0.05 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.16 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.05 | **0.05** | -0.02 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.03 | 0.03 | -0.02 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.14 | 0.06 | -0.07 | 0.08 | -0.02 | -0.08 | -0.26 | 0.07 | -0.01 | 0.14 | 0.15 | 0.20 | 0.01 | 0.16 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.03 | -0.71% | 0.59% | 4.7% |
| 2 | -0.21 | -0.00 | -0.77% | 0.50% | 4.0% |
| 5 | -0.17 | 0.03 | -0.62% | 0.46% | 3.7% |
| 10 | -0.14 | 0.05 | -0.49% | 0.43% | 3.4% |
| 20 | -0.22 | -0.04 | -0.77% | 0.40% | 3.1% |
| 40 | -0.44 | -0.25 | -1.41% | 0.36% | 2.9% |
| 60 | -0.52 | -0.32 | -1.58% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.52 | -0.51 | -0.47 | -0.51 | -0.51 | -0.51 | -0.45 | -0.50 | -0.51 | -0.46 | -0.37 | -0.22 | -0.25 | -0.27 | -0.36 | -0.35 | -0.22 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.25 | 0.09 | -0.10 | 0.21 | -0.03 | 0.09 | -0.10 |
| 2023 | -0.57 | 0.02 | -0.17 | -0.14 | -0.36 | 0.02 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.05

- Top 1% of name-days: 1% of the gross P&L (45% of the absolute contributions); top 10 names: -216%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.30% against 0.20%).
- Against the market: long side 0.16% a year (Sharpe 0.04), short side 0.42% (Sharpe 0.16; positive = its names lagged the market); long share 28%. Raw: long 0.66%, short -0.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.02% | 0.01 | 0.19 |
| mid | 271% | 0.53% | 0.18 | 0.39 |
| high | -184% | -0.36% | -0.16 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATUS@2017-06-22 | ATUS | -0.750% | -384.3% | 231 |
| SVMK@2018-09-26 |  | -0.661% | -338.6% | 376 |
| SMAR@2018-04-27 | SMAR | 0.534% | 273.6% | 501 |
| MASI@2007-08-08 | MASI | 0.532% | 272.5% | 501 |
| IFF@2004-01-02 | IFF | -0.493% | -252.4% | 501 |
| CYBX@2004-01-02 | LIVN | -0.478% | -244.9% | 501 |
| SPB@2010-03-18 | SPB | 0.447% | 228.9% | 501 |
| DKNG@2020-04-24 | DKNG | 0.433% | 221.8% | 501 |
| FLEX@2004-01-02 | FLEX | 0.397% | 203.3% | 501 |
| VTIQ@2018-06-11 | NKLA | -0.381% | -195.4% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-11 | POSTw@2012-01-27 | POST | 0.02263 | -33.5% | -0.7575% | -195.2% |  |
| 2022-06-24 | ZEN@2014-05-15 | ZEN | 0.02424 | 28.0% | 0.6786% | 174.9% |  |
| 2023-08-03 | CCC@2018-11-02 | CLVT | 0.02870 | -22.3% | -0.6392% | -164.7% |  |
| 2022-11-03 | ATUS@2017-06-22 | ATUS | 0.02195 | -29.1% | -0.6383% | -164.5% |  |
| 2023-03-15 | SMAR@2018-04-27 | SMAR | 0.03471 | 17.8% | 0.6168% | 159.0% |  |
| 2023-08-08 | IFF@2004-01-02 | IFF | 0.03004 | -19.4% | -0.5818% | -150.0% |  |
| 2023-02-09 | IFF@2004-01-02 | IFF | 0.02927 | -18.7% | -0.5487% | -141.4% |  |
| 2023-11-07 | SYMC@2004-01-02 | GEN | 0.06085 | 8.5% | 0.5161% | 133.0% |  |
| 2022-07-21 | ATUS@2017-06-22 | ATUS | 0.02296 | 22.3% | 0.5128% | 132.2% |  |
| 2022-08-04 | ATUS@2017-06-22 | ATUS | 0.02324 | 21.5% | 0.5000% | 128.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: 869% of the gross P&L (47% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.24% against 0.13%).
- Against the market: long side 1.02% a year (Sharpe 0.25), short side -0.51% (Sharpe -0.18; positive = its names lagged the market); long share 200%. Raw: long 1.52%, short -1.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -312% | -0.39% | -0.14 | 0.19 |
| mid | 719% | 0.90% | 0.28 | 0.40 |
| high | -307% | -0.38% | -0.16 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SVMK@2018-09-26 |  | -0.860% | -687.1% | 376 |
| MASI@2007-08-08 | MASI | 0.726% | 579.6% | 501 |
| ATUS@2017-06-22 | ATUS | -0.624% | -498.3% | 231 |
| DKNG@2020-04-24 | DKNG | 0.609% | 486.0% | 501 |
| SMAR@2018-04-27 | SMAR | 0.558% | 446.0% | 501 |
| CYBX@2004-01-02 | LIVN | -0.504% | -402.2% | 501 |
| CRC@2020-10-28 | CRC | 0.463% | 370.1% | 501 |
| IFF@2004-01-02 | IFF | -0.436% | -348.5% | 501 |
| OXY@2004-01-02 | OXY | 0.436% | 348.0% | 501 |
| ARNC@2020-04-01 |  | -0.429% | -342.8% | 419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-11 | POSTw@2012-01-27 | POST | 0.02099 | -33.5% | -0.7024% | -282.2% |  |
| 2022-06-24 | ZEN@2014-05-15 | ZEN | 0.02497 | 28.0% | 0.6990% | 280.8% |  |
| 2023-08-03 | CCC@2018-11-02 | CLVT | 0.02931 | -22.3% | -0.6527% | -262.2% |  |
| 2023-03-15 | SMAR@2018-04-27 | SMAR | 0.03599 | 17.8% | 0.6397% | 257.0% |  |
| 2022-11-03 | ATUS@2017-06-22 | ATUS | 0.02160 | -29.1% | -0.6280% | -252.3% |  |
| 2023-11-07 | SYMC@2004-01-02 | GEN | 0.07372 | 8.5% | 0.6253% | 251.2% |  |
| 2023-08-08 | IFF@2004-01-02 | IFF | 0.03014 | -19.4% | -0.5838% | -234.5% |  |
| 2023-02-09 | IFF@2004-01-02 | IFF | 0.03065 | -18.7% | -0.5747% | -230.9% |  |
| 2022-07-21 | ATUS@2017-06-22 | ATUS | 0.02392 | 22.3% | 0.5343% | 214.6% |  |
| 2022-08-04 | ATUS@2017-06-22 | ATUS | 0.02371 | 21.5% | 0.5099% | 204.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.21 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **5,328**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
