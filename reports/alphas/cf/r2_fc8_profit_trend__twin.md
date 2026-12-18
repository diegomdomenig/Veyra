# r2_fc8_profit_trend__twin

Twin-momentum style (FC8 e): for NI / equity[1], NI / assets[1], CFO / assets[1] and op income / assets[1], the mean of the last 2 quarters minus the mean of the last 8; mean of the centred ranks (at least 2).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.46 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 627% / 11% / 63% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.21% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | -0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.14 | -0.30 |
| residual Sharpe after momentum and reversal | -0.46 | -0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.12 |
| rank IC x 100 | 0.47 | 0.50 |
| IC t-stat | 2.12 | 1.93 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.47 |
| Sharpe, gross, best-net half-life | -0.14 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.58 |
| best-net half-life | 0 | 0 |
| style R² | 0.58 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.14 | **-0.46** | 0.32 | 0.05 | 0.52 |
| unsmoothed (h0) | -0.14 | -0.46 | 0.32 | 0.05 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.22 | -0.02 | 0.05 | -0.09 | -0.21 | 0.67 | -0.04 | -0.02 | 0.30 | -0.04 | 0.14 | 0.22 | 0.15 | 0.29 | 0.58 | -1.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.14 | -1.08% | 0.52% | 4.1% |
| 2 | -0.50 | -0.20 | -1.13% | 0.44% | 3.5% |
| 5 | -0.56 | -0.27 | -1.27% | 0.41% | 3.2% |
| 10 | -0.67 | -0.39 | -1.53% | 0.39% | 3.1% |
| 20 | -0.78 | -0.51 | -1.79% | 0.37% | 2.9% |
| 40 | -0.75 | -0.49 | -1.73% | 0.35% | 2.8% |
| 60 | -0.70 | -0.44 | -1.62% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.44 | 0.44 | 0.44 | 0.46 | 0.46 | 0.47 | 0.47 | 0.47 | 0.46 | 0.47 | 0.47 | 0.49 | 0.48 | 0.46 | 0.45 | 0.44 | 0.44 | 0.42 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.50 | -0.11 | -0.43 | -0.11 | -0.43 | -0.11 | -0.43 |
| 2023 | 0.44 | -0.17 | -0.54 | -0.17 | -0.54 | -0.17 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.14

- Top 1% of name-days: 627% of the gross P&L (11% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.12% against -0.31%).
- Against the market: long side -0.09% a year (Sharpe -0.08), short side -0.21% (Sharpe -0.12; positive = its names lagged the market); long share 31%. Raw: long 0.81%, short -1.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | -0.28% | -0.27 | 0.34 |
| mid | 95% | -0.29% | -0.27 | 0.33 |
| high | -86% | 0.27% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDFN@2017-07-28 | RDFN | 0.132% | -42.6% | 420 |
| BBIO@2019-06-27 | BBIO | -0.125% | 40.5% | 501 |
| CDLX@2018-02-09 | CDLX | -0.109% | 35.4% | 293 |
| ELF@2016-09-22 | ELF | 0.109% | -35.2% | 501 |
| SNTA@2007-02-06 | MDGL | -0.105% | 33.9% | 501 |
| SMCI@2007-03-29 | SMCI | 0.103% | -33.4% | 376 |
| PSAC@2020-09-02 | FFIE | -0.101% | 32.7% | 20 |
| SNAP@2017-03-02 | SNAP | -0.097% | 31.6% | 501 |
| FLWS@2004-01-02 | FLWS | -0.093% | 30.0% | 501 |
| TGTX@2013-05-30 | TGTX | 0.092% | -29.6% | 416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00099 | 268.1% | -0.2642% | 43.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00079 | 259.7% | -0.2056% | 33.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00115 | 118.4% | -0.1363% | 22.2% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00132 | 82.8% | 0.1094% | -17.8% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00152 | 68.4% | 0.1040% | -17.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00052 | 198.9% | -0.1030% | 16.8% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00117 | 87.5% | -0.1020% | 16.6% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00142 | -62.6% | -0.0889% | 14.5% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00133 | 66.3% | 0.0881% | -14.3% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00090 | 97.0% | -0.0869% | 14.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.43 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **2,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
