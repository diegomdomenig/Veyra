# r2_xs21_ea_insider_contra_response__ctr1_z

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1, z-scored.

Family XS, catalogue idea XS21; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 136% / 42% / -42% |
| rank IC (1 session ahead), mean | 0.0085 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0035 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -1.89 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 13.4% |
| cost-model cost a year | 8.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 1.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.68 |
| residual Sharpe after momentum and reversal | 0.88 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.71 |
| rank IC x 100 | 0.85 | 0.15 |
| IC t-stat | 1.78 | 0.46 |
| P&L t-stat, gross, unsmoothed | 1.40 | 1.32 |
| Sharpe, gross, best-net half-life | 0.85 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.88** | -0.04 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.85 | 0.88 | -0.04 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.15 | 0.11 | 0.00 | -0.06 | 0.11 | -0.05 | 0.04 | -0.04 | -0.07 | -0.04 | -0.04 | -0.17 | 0.01 | 0.00 | 0.07 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.85 | 0.75% | 1.69% | 13.4% |
| 2 | 0.09 | 0.52 | 0.28% | 1.10% | 8.7% |
| 5 | -0.03 | 0.34 | -0.08% | 0.85% | 6.8% |
| 10 | -0.36 | -0.02 | -1.00% | 0.68% | 5.4% |
| 20 | -0.76 | -0.46 | -1.97% | 0.54% | 4.3% |
| 40 | -1.07 | -0.77 | -2.47% | 0.44% | 3.5% |
| 60 | -1.16 | -0.86 | -2.52% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.85 | 0.85 | 0.68 | 0.55 | 0.58 | 0.52 | 0.51 | 0.51 | 0.49 | 0.50 | 0.33 | 0.53 | 0.46 | 0.43 | 0.38 | 0.57 | 0.44 | 0.48 | 0.54 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.67 | 0.08 | -0.58 | 0.08 | -0.58 | 0.08 | -0.58 |
| 2023 | 1.04 | 1.63 | 1.07 | 1.63 | 1.07 | 1.63 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 136% of the gross P&L (42% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.82% against 2.68%).
- Against the market: long side 0.97% a year (Sharpe 0.29), short side 1.67% (Sharpe 0.58; positive = its names lagged the market); long share 37%. Raw: long -2.79%, short 5.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.85% | -0.34 | 0.34 |
| mid | 94% | 2.53% | 1.17 | 0.27 |
| high | 37% | 1.00% | 0.54 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | -0.828% | -30.9% | 442 |
| BBBY@2004-01-02 | BBBY | 0.664% | 24.8% | 183 |
| AEHR@2004-01-02 | AEHR | 0.642% | 24.0% | 482 |
| BAND@2017-11-10 | BAND | -0.598% | -22.3% | 482 |
| UPLD@2014-11-06 | UPLD | -0.482% | -18.0% | 295 |
| IHRT@2019-07-18 | IHRT | -0.468% | -17.5% | 294 |
| CVNA@2017-04-28 | CVNA | -0.407% | -15.2% | 470 |
| SWM@2004-01-02 | MATV | -0.388% | -14.5% | 482 |
| FLWS@2004-01-02 | FLWS | 0.372% | 13.9% | 482 |
| OSTK@2004-01-02 | BYON | 0.368% | 13.8% | 482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.01289 | -42.9% | -0.5532% | -10.4% |  |
| 2022-08-05 | BBBY@2004-01-02 | BBBY | 0.01621 | 32.7% | 0.5299% | 10.0% |  |
| 2022-08-08 | BBBY@2004-01-02 | BBBY | 0.01324 | 39.8% | 0.5274% | 9.9% |  |
| 2023-10-30 | AEHR@2004-01-02 | AEHR | -0.02586 | -19.8% | 0.5113% | 9.6% |  |
| 2022-09-28 | QTRX@2017-12-07 | QTRX | 0.01589 | 29.2% | 0.4634% | 8.7% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.01420 | 31.6% | 0.4490% | 8.4% |  |
| 2023-03-27 | VPRT@2005-09-30 | CMPR | 0.01257 | 34.0% | 0.4270% | 8.0% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00503 | 82.0% | -0.4122% | -7.7% |  |
| 2023-10-17 | CUTR@2004-03-31 | CUTR | 0.02657 | 15.5% | 0.4115% | 7.7% |  |
| 2022-12-08 | CVNA@2017-04-28 | CVNA | 0.01295 | 29.5% | 0.3820% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.52 | 1.02 |

## Trials

Trials in this window, every evaluation counted: **3,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
