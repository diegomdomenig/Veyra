# r2_pr20_semibeta_spread__w504

As the main one over 504 sessions.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.04 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 244% / 12% / 31% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.91 |
| IC t-stat (Newey-West, 10 lags) | -2.56 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0041 / -2.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.37% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.20 |
| residual Sharpe after momentum and reversal | 0.04 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.18 |
| rank IC x 100 | -0.41 | -0.45 |
| IC t-stat | -2.56 | -2.55 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.56 |
| Sharpe, gross, best-net half-life | 0.22 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.57 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.04** | -0.38 | 0.44 | 0.51 |
| unsmoothed (h0) | 0.22 | 0.04 | -0.38 | 0.44 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.29 | -0.02 | -0.03 | 0.00 | 0.23 | -0.50 | -0.48 | -0.16 | -0.15 | 0.17 | 0.31 | 0.23 | 0.26 | -0.01 | 0.57 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.22 | -0.23% | 0.72% | 5.7% |
| 2 | -0.09 | 0.13 | -0.28% | 0.43% | 3.4% |
| 5 | -0.15 | 0.06 | -0.44% | 0.36% | 2.8% |
| 10 | -0.22 | -0.02 | -0.62% | 0.32% | 2.5% |
| 20 | -0.29 | -0.09 | -0.79% | 0.30% | 2.3% |
| 40 | -0.34 | -0.14 | -0.92% | 0.28% | 2.2% |
| 60 | -0.38 | -0.18 | -1.02% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.43 | -0.44 | -0.45 | -0.46 | -0.46 | -0.47 | -0.47 | -0.47 | -0.47 | -0.46 | -0.48 | -0.48 | -0.48 | -0.47 | -0.47 | -0.48 | -0.48 | -0.48 | -0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | 0.44 | 0.07 | 0.44 | 0.07 | 0.44 | 0.07 |
| 2013 | -0.25 | 0.00 | -0.58 | 0.00 | -0.58 | 0.00 | -0.58 |
| 2014 | -0.40 | -0.17 | -0.65 | -0.17 | -0.65 | -0.17 | -0.65 |
| 2015 | -1.96 | -1.56 | -1.83 | -1.56 | -1.83 | -1.56 | -1.83 |
| 2016 | 0.32 | 1.29 | 0.92 | 1.29 | 0.92 | 1.29 | 0.92 |
| 2017 | -0.11 | -0.33 | -0.79 | -0.33 | -0.79 | -0.33 | -0.79 |
| 2018 | -0.82 | -0.17 | -0.66 | -0.17 | -0.66 | -0.17 | -0.66 |
| 2019 | -0.20 | 0.62 | 0.35 | 0.62 | 0.35 | 0.62 | 0.35 |
| 2020 | -0.31 | 1.13 | 0.96 | 1.13 | 0.96 | 1.13 | 0.96 |
| 2021 | -0.02 | -0.18 | -0.49 | -0.18 | -0.49 | -0.18 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 244% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.63% against 0.74%).
- Against the market: long side 0.38% a year (Sharpe 0.20), short side 0.37% (Sharpe 0.21; positive = its names lagged the market); long share 50%. Raw: long 8.23%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.11% | -0.08 | 0.36 |
| mid | 47% | 0.35% | 0.26 | 0.34 |
| high | 68% | 0.50% | 0.36 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.052% | 7.1% | 1897 |
| STRP@2013-08-01 |  | -0.046% | -6.1% | 565 |
| BOOT@2014-10-30 | BOOT | 0.039% | 5.3% | 1451 |
| PI@2016-07-21 | PI | 0.038% | 5.1% | 1018 |
| SM@2004-01-02 | SM | 0.038% | 5.1% | 2307 |
| MGNX@2013-10-10 | MGNX | 0.036% | 4.8% | 1717 |
| AMHC@2004-01-02 | TVTY | 0.035% | 4.7% | 2517 |
| ITMN@2004-01-02 |  | 0.035% | 4.7% | 691 |
| CD@2004-01-02 | CAR | 0.035% | 4.7% | 2517 |
| LGF@2004-01-02 | LGF.A | -0.034% | -4.6% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00089 | 295.4% | 0.2619% | 3.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 230.9% | 0.2225% | 3.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00125 | 170.8% | 0.2128% | 2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00125 | 168.1% | -0.2104% | -2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00136 | 140.1% | -0.1900% | -2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1564% | 2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1490% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1430% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00093 | 145.0% | -0.1347% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00119 | 109.7% | -0.1302% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.34 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **4,762**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
