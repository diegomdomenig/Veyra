# r2_ma15_overnight_macro_gap__dur

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the DUR term alone (joint exposure), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.25 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.27 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 12% / 25% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.86 |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -3.02 |
| annual return, net of 5 bps | -1.86% |
| daily turnover | 15.3% |
| cost-model cost a year | 5.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.43 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.09 | 0.05 |
| residual Sharpe after momentum and reversal | 0.25 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.44 |
| rank IC x 100 | 0.01 | -0.02 |
| IC t-stat | 0.13 | -0.14 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.18 |
| Sharpe, gross, best-net half-life | 0.18 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.02 | -0.74 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.31 | **0.25** | 0.10 | -0.02 | 0.06 |
| unsmoothed (h0) | 0.09 | 0.06 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | 0.17 | 0.05 | -0.02 | 0.05 | 0.31 | -0.10 | 0.21 | 0.08 | -0.22 | -0.19 | -0.23 | -0.15 | 0.30 | 0.23 | -1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.68 | 0.09 | -12.92% | 12.83% | 101.9% |
| 2 | -4.70 | 0.09 | -9.30% | 9.22% | 73.2% |
| 5 | -3.33 | 0.28 | -6.53% | 6.80% | 54.0% |
| 10 | -2.55 | 0.26 | -4.92% | 5.16% | 41.0% |
| 20 | -1.86 | 0.31 | -3.48% | 3.80% | 30.1% |
| 40 | -1.35 | 0.19 | -2.41% | 2.50% | 19.8% |
| 60 | -1.02 | 0.18 | -1.86% | 1.93% | 15.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.02 | 0.02 | -0.08 | 0.00 | 0.01 | -0.05 | -0.10 | -0.02 | 0.03 | 0.11 | 0.07 | -0.05 | -0.16 | -0.03 | 0.09 | 0.02 | 0.07 | -0.01 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.07 | -3.95 | -0.72 | -9.69 | 0.84 | -1.47 |
| 2013 | 0.08 | -0.84 | -5.63 | 0.47 | -9.80 | -0.73 | -3.57 |
| 2014 | 0.24 | 0.32 | -2.58 | 0.49 | -10.08 | 0.15 | -1.97 |
| 2015 | -0.15 | 0.57 | -4.32 | -0.75 | -10.07 | 0.70 | -1.21 |
| 2016 | -0.35 | 0.87 | -2.73 | -0.49 | -9.79 | -0.27 | -1.66 |
| 2017 | -0.42 | -0.65 | -3.72 | -1.11 | -10.15 | -1.64 | -3.99 |
| 2018 | -0.30 | 0.35 | -1.75 | -1.49 | -9.78 | 1.49 | 0.45 |
| 2019 | -0.03 | 0.87 | -1.07 | -0.26 | -6.09 | 0.68 | 0.06 |
| 2020 | 0.87 | 1.36 | 0.78 | 1.40 | -2.56 | 1.46 | 1.14 |
| 2021 | 0.07 | -0.49 | -2.07 | 0.81 | -4.04 | -1.32 | -2.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.31

- Top 1% of name-days: 98% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.49% against 0.56%).
- Against the market: long side 0.95% a year (Sharpe 0.75), short side -0.40% (Sharpe -0.30; positive = its names lagged the market); long share 175%. Raw: long 8.82%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.06% | 0.08 | 0.31 |
| mid | 65% | 0.36% | 0.41 | 0.33 |
| high | 24% | 0.14% | 0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.117% | -20.8% | 1173 |
| GME@2004-01-02 | GME | 0.112% | 20.0% | 2285 |
| APPY@2007-08-28 | RIOT | -0.078% | -14.0% | 251 |
| ELNK@2004-01-02 |  | 0.056% | 10.0% | 816 |
| LPI@2011-12-15 | LPI | 0.049% | 8.7% | 1281 |
| AR@2013-10-10 | AR | 0.042% | 7.5% | 1150 |
| LGF.B@2016-12-09 | LGF.B | 0.041% | 7.4% | 21 |
| IRWD@2010-02-03 | IRWD | -0.040% | -7.2% | 2265 |
| EXEL@2004-01-02 | EXEL | 0.039% | 6.9% | 1659 |
| UCO@2004-01-02 | AROC | 0.038% | 6.7% | 2011 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.02699 | -41.2% | -1.1120% | -19.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00483 | 134.8% | 0.6508% | 11.6% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | 0.04023 | -11.1% | -0.4481% | -8.0% |  |
| 2021-01-05 | APPY@2007-08-28 | RIOT | -0.03510 | 11.7% | -0.4110% | -7.3% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01806 | 21.9% | 0.3945% | 7.0% |  |
| 2021-03-11 | MRNA@2018-12-07 | MRNA | 0.04526 | 8.3% | 0.3739% | 6.7% |  |
| 2015-08-04 | ELNK@2004-01-02 | ELNK | 0.03220 | 9.3% | 0.2995% | 5.3% |  |
| 2021-12-02 | LGF.B@2016-12-09 | LGF.B | 0.07161 | 3.8% | 0.2750% | 4.9% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.01366 | 20.0% | -0.2731% | -4.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00353 | 67.9% | 0.2395% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 149%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.24% against 0.16%).
- Against the market: long side 0.67% a year (Sharpe 0.54), short side -0.50% (Sharpe -0.40; positive = its names lagged the market); long share 404%. Raw: long 8.55%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -217% | -0.36% | -0.50 | 0.31 |
| mid | 63% | 0.10% | 0.13 | 0.33 |
| high | 254% | 0.42% | 0.44 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FD@2004-01-02 | M | 0.037% | 22.5% | 2496 |
| CLF@2004-01-02 | CLF | 0.037% | 22.3% | 2223 |
| CRS@2004-01-02 | CRS | -0.034% | -20.6% | 2517 |
| JWN@2004-01-02 | JWN | 0.033% | 19.9% | 2517 |
| CCw@2015-06-19 | CC | 0.031% | 18.8% | 1068 |
| CAKE@2004-01-02 | CAKE | 0.029% | 17.6% | 2517 |
| KWR@2004-01-02 | KWR | 0.029% | 17.6% | 2517 |
| TEX@2004-01-02 | TEX | 0.029% | 17.5% | 2517 |
| INDB@2004-01-02 | INDB | 0.027% | 16.5% | 2517 |
| GT@2004-01-02 | GT | 0.027% | 16.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1289% | 7.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1226% | -7.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00166 | -61.3% | -0.1019% | -6.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00061 | 146.0% | 0.0887% | 5.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00088 | 99.8% | -0.0874% | -5.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00129 | 65.2% | 0.0844% | 5.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00106 | 78.7% | -0.0836% | -5.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00129 | -64.1% | -0.0827% | -5.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00069 | 120.1% | 0.0824% | 5.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00098 | 83.0% | 0.0814% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.11 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **23,620**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
