# r2_xs21_ea_insider_contra_response__ctr1_allin_z

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1_allin (every in-window buy), z-scored.

Family XS, catalogue idea XS21; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 118% / 37% / -44% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0039 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 1.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.70 |
| residual Sharpe after momentum and reversal | 0.91 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.72 |
| rank IC x 100 | 0.66 | -0.01 |
| IC t-stat | 1.37 | -0.04 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.25 |
| Sharpe, gross, best-net half-life | 0.81 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.30 |
| best-net half-life | 5 | 5 |
| style R² | 0.09 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.91** | -0.06 | -0.09 | 0.03 |
| unsmoothed (h0) | 0.85 | 0.91 | -0.06 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.09 | 0.08 | 0.02 | -0.03 | 0.11 | -0.09 | 0.08 | -0.07 | -0.08 | -0.02 | -0.08 | -0.17 | -0.00 | -0.07 | 0.09 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.85 | 0.65% | 1.47% | 11.6% |
| 2 | 0.34 | 0.83 | 0.92% | 1.07% | 8.5% |
| 5 | 0.38 | 0.81 | 0.97% | 0.86% | 6.8% |
| 10 | 0.07 | 0.46 | 0.17% | 0.68% | 5.4% |
| 20 | -0.36 | -0.01 | -0.81% | 0.53% | 4.2% |
| 40 | -0.69 | -0.36 | -1.45% | 0.43% | 3.4% |
| 60 | -0.81 | -0.49 | -1.61% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.77 | 0.74 | 0.68 | 0.67 | 0.70 | 0.71 | 0.57 | 0.56 | 0.59 | 0.54 | 0.55 | 0.55 | 0.47 | 0.52 | 0.54 | 0.47 | 0.43 | 0.55 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.69 | -0.09 | -0.71 | -0.09 | -0.71 | -0.27 | -0.68 |
| 2023 | 0.63 | 1.84 | 1.22 | 1.84 | 1.22 | 2.02 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 118% of the gross P&L (37% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.50% against 2.37%).
- Against the market: long side 1.63% a year (Sharpe 0.52), short side 0.71% (Sharpe 0.26; positive = its names lagged the market); long share 70%. Raw: long 2.58%, short -0.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.12% | 0.06 | 0.33 |
| mid | 102% | 2.42% | 1.28 | 0.29 |
| high | -7% | -0.18% | -0.11 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | -0.595% | -25.1% | 461 |
| SMTC@2004-01-02 | SMTC | -0.580% | -24.5% | 501 |
| CVNA@2017-04-28 | CVNA | -0.511% | -21.6% | 481 |
| BBBY@2004-01-02 | BBBY | 0.500% | 21.1% | 190 |
| AEHR@2004-01-02 | AEHR | 0.473% | 20.0% | 501 |
| FLWS@2004-01-02 | FLWS | 0.463% | 19.6% | 501 |
| BAND@2017-11-10 | BAND | -0.413% | -17.4% | 501 |
| IHRT@2019-07-18 | IHRT | -0.387% | -16.3% | 313 |
| UPLD@2014-11-06 | UPLD | -0.370% | -15.6% | 314 |
| COIN@2021-04-14 | COIN | 0.368% | 15.6% | 438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-19 | SMTC@2004-01-02 | SMTC | 0.02400 | -19.8% | -0.4747% | -10.1% |  |
| 2022-08-05 | BBBY@2004-01-02 | BBBY | 0.01329 | 32.7% | 0.4342% | 9.2% |  |
| 2022-08-08 | BBBY@2004-01-02 | BBBY | 0.01078 | 39.8% | 0.4294% | 9.1% |  |
| 2022-09-28 | QTRX@2017-12-07 | QTRX | 0.01363 | 29.2% | 0.3973% | 8.4% |  |
| 2023-10-30 | AEHR@2004-01-02 | AEHR | -0.01931 | -19.8% | 0.3818% | 8.1% |  |
| 2022-10-25 | ASAN@2020-09-30 | ASAN | 0.03344 | 11.2% | 0.3742% | 8.0% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00862 | -42.9% | -0.3699% | -7.9% |  |
| 2023-07-14 | ACAD@2004-05-27 | ACAD | 0.01480 | 24.7% | 0.3661% | 7.8% |  |
| 2023-10-17 | CUTR@2004-03-31 | CUTR | 0.02102 | 15.5% | 0.3255% | 6.9% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00381 | 82.0% | -0.3120% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.44 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **3,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
