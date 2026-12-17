# r2_ps6_rev_ex_jump__1530_top

__1530 within the more liquid half (63-session dollar volume).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.82 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.09 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 15% / 2% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 17.9% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 1.59% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.57 |
| residual Sharpe after momentum and reversal | 0.82 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.76 |
| rank IC x 100 | 0.31 | 0.38 |
| IC t-stat | 3.05 | 2.90 |
| P&L t-stat, gross, unsmoothed | 2.47 | 1.81 |
| Sharpe, gross, best-net half-life | 0.86 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.51 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **0.82** | -0.01 | 0.80 | 0.77 |
| unsmoothed (h0) | 0.87 | 0.42 | 0.02 | 0.72 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | 0.04 | -0.10 | 0.06 | 0.20 | -0.24 | -0.62 | -0.09 | -0.22 | 0.11 | 0.23 | 0.18 | 0.06 | -0.05 | 0.51 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | 0.87 | -4.98% | 7.63% | 60.5% |
| 2 | -0.28 | 1.05 | -0.94% | 4.26% | 33.8% |
| 5 | 0.05 | 1.00 | 0.16% | 3.03% | 24.0% |
| 10 | 0.14 | 0.86 | 0.48% | 2.25% | 17.9% |
| 20 | 0.06 | 0.60 | 0.23% | 1.65% | 13.1% |
| 40 | -0.07 | 0.32 | -0.25% | 1.20% | 9.5% |
| 60 | -0.16 | 0.17 | -0.61% | 1.00% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.18 | 0.17 | 0.14 | 0.14 | 0.13 | 0.03 | 0.04 | 0.01 | 0.05 | 0.07 | -0.00 | -0.00 | -0.05 | -0.06 | -0.05 | -0.04 | -0.06 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.51 | -1.01 | 1.48 | -3.38 | 1.76 | 0.60 |
| 2013 | 0.55 | 3.15 | 0.27 | 2.81 | -2.52 | 2.26 | 0.87 |
| 2014 | 0.44 | 0.26 | -1.75 | 0.43 | -3.56 | -0.62 | -1.59 |
| 2015 | 0.60 | 1.01 | -0.75 | 1.80 | -1.50 | 0.02 | -0.82 |
| 2016 | 0.09 | 0.36 | -1.47 | 0.41 | -2.58 | 1.15 | 0.11 |
| 2017 | 0.64 | 2.90 | 0.49 | 2.39 | -1.83 | 2.63 | 1.28 |
| 2018 | 0.07 | 0.91 | -1.10 | 0.67 | -2.90 | 0.49 | -0.55 |
| 2019 | -0.14 | 1.05 | -0.77 | -0.39 | -3.75 | 2.56 | 1.49 |
| 2020 | 0.48 | 1.49 | 0.88 | 1.62 | 0.54 | 0.58 | 0.24 |
| 2021 | 0.16 | 0.59 | -0.38 | -0.20 | -1.93 | 0.98 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 45% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.63% against 3.57%).
- Against the market: long side 1.72% a year (Sharpe 0.71), short side 1.85% (Sharpe 0.78; positive = its names lagged the market); long share 48%. Raw: long 9.57%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.04 | 0.00 |
| mid | 39% | 1.38% | 1.02 | 0.34 |
| high | 61% | 2.18% | 0.88 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.058% | -1.6% | 586 |
| UAUA@2006-02-02 | UAL | 0.056% | 1.6% | 2517 |
| WFR@2004-01-02 | SUNE | 0.054% | 1.5% | 669 |
| CLF@2004-01-02 | CLF | -0.049% | -1.4% | 2219 |
| SCTY@2012-12-13 |  | -0.047% | -1.3% | 755 |
| TRIP@2011-12-21 | TRIP | 0.045% | 1.3% | 2265 |
| I@2013-04-18 | I | 0.044% | 1.2% | 419 |
| AMC@2013-12-18 | AMC | -0.043% | -1.2% | 1007 |
| NBL@2004-01-02 |  | 0.042% | 1.2% | 2224 |
| CLVS@2011-11-16 | CLVS | 0.042% | 1.2% | 1909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00098 | 295.4% | 0.2893% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00289 | 95.2% | -0.2751% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00196 | 140.1% | 0.2744% | 0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00188 | 97.6% | 0.1840% | 0.5% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00260 | 69.2% | -0.1796% | -0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00195 | 85.8% | -0.1672% | -0.5% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | 0.00344 | -48.5% | -0.1669% | -0.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00245 | 65.5% | -0.1604% | -0.5% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00254 | 63.2% | 0.1604% | 0.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00263 | -57.8% | -0.1522% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.96% against 2.90%).
- Against the market: long side 1.25% a year (Sharpe 0.52), short side 1.65% (Sharpe 0.69; positive = its names lagged the market); long share 43%. Raw: long 9.11%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 38% | 1.10% | 0.80 | 0.34 |
| high | 62% | 1.80% | 0.75 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.060% | -2.1% | 554 |
| MVIS@2004-01-02 | MVIS | -0.057% | -2.0% | 220 |
| WFR@2004-01-02 | SUNE | 0.056% | 1.9% | 669 |
| UAUA@2006-02-02 | UAL | 0.052% | 1.8% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.051% | -1.8% | 517 |
| SCTY@2012-12-13 |  | -0.047% | -1.6% | 748 |
| TRIP@2011-12-21 | TRIP | 0.046% | 1.6% | 2265 |
| SBNY@2004-03-23 | SBNY | 0.046% | 1.6% | 2329 |
| SIGY@2004-01-02 | SIG | 0.045% | 1.6% | 2376 |
| MRNA@2018-12-07 | MRNA | -0.044% | -1.5% | 524 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00140 | 295.4% | 0.4125% | 1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00322 | 95.2% | -0.3062% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00152 | 140.1% | 0.2126% | 0.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00287 | 68.6% | -0.1971% | -0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00194 | 98.0% | -0.1898% | -0.7% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00338 | 52.4% | -0.1770% | -0.6% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00356 | -49.7% | -0.1767% | -0.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00247 | 69.2% | -0.1710% | -0.6% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00330 | 50.9% | 0.1680% | 0.6% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00275 | 57.2% | -0.1575% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.22 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **2,620**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
