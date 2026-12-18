# r2_in27_stake_depletion__small

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); W = 252 sessions, the less liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.34 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -189% / 12% / 34% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -1.37 |
| IC t-stat (Newey-West, 10 lags) | -4.21 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | -0.0027 / -2.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.74 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 2.3% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / -0.50% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | -0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.24 | -0.01 |
| residual Sharpe after momentum and reversal | 0.05 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.34 | -0.11 |
| rank IC x 100 | -0.29 | -0.35 |
| IC t-stat | -4.21 | -4.57 |
| P&L t-stat, gross, unsmoothed | -0.74 | -0.03 |
| Sharpe, gross, best-net half-life | -0.28 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.28 |
| best-net half-life | 40 | 2 |
| style R² | 0.44 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.24 | **0.05** | -0.27 | -0.04 | 0.35 |
| unsmoothed (h0) | -0.24 | 0.05 | -0.27 | -0.04 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.08 | -0.10 | -0.01 | -0.04 | -0.05 | -0.50 | 0.03 | -0.47 | -0.02 | 0.37 | 0.35 | 0.19 | 0.34 | -0.29 | 0.44 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.24 | -1.27% | 0.51% | 4.1% |
| 2 | -0.56 | -0.25 | -1.17% | 0.39% | 3.1% |
| 5 | -0.56 | -0.26 | -1.15% | 0.35% | 2.8% |
| 10 | -0.55 | -0.27 | -1.13% | 0.33% | 2.6% |
| 20 | -0.55 | -0.28 | -1.12% | 0.31% | 2.4% |
| 40 | -0.55 | -0.28 | -1.11% | 0.29% | 2.3% |
| 60 | -0.56 | -0.30 | -1.13% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.30 | -0.30 | -0.30 | -0.31 | -0.30 | -0.30 | -0.30 | -0.29 | -0.29 | -0.29 | -0.27 | -0.27 | -0.28 | -0.28 | -0.29 | -0.29 | -0.29 | -0.30 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.98 | 0.50 | 0.98 | 0.50 | 0.65 | 0.29 |
| 2013 | -0.36 | -0.87 | -1.39 | -0.87 | -1.39 | -0.84 | -1.22 |
| 2014 | -0.25 | -1.11 | -1.58 | -1.11 | -1.58 | -0.74 | -1.09 |
| 2015 | -0.55 | -1.44 | -1.77 | -1.44 | -1.77 | -1.30 | -1.55 |
| 2016 | 0.14 | 2.28 | 1.92 | 2.28 | 1.92 | 1.89 | 1.64 |
| 2017 | -0.18 | -0.59 | -1.04 | -0.59 | -1.04 | -0.83 | -1.15 |
| 2018 | -0.46 | -1.58 | -1.94 | -1.58 | -1.94 | -1.69 | -1.95 |
| 2019 | -0.34 | 1.42 | 1.06 | 1.42 | 1.06 | 0.85 | 0.59 |
| 2020 | -0.48 | -0.97 | -1.25 | -0.97 | -1.25 | -0.82 | -1.05 |
| 2021 | -0.25 | -0.33 | -0.67 | -0.33 | -0.67 | -0.09 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.24

- Top 1% of name-days: -189% of the gross P&L (12% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.68% against -0.51%).
- Against the market: long side -0.12% a year (Sharpe -0.05), short side -0.39% (Sharpe -0.19; positive = its names lagged the market); long share 23%. Raw: long 7.75%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -65% | 0.33% | 0.22 | 0.67 |
| mid | 165% | -0.84% | -0.69 | 0.33 |
| high | -0% | 0.00% | 0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.086% | 17.0% | 1395 |
| SCST@2004-01-02 | SAIA | -0.062% | 12.3% | 2393 |
| MHO@2004-01-02 | MHO | -0.059% | 11.6% | 2517 |
| OYOG@2004-01-02 | GEOS | -0.052% | 10.2% | 1298 |
| WWE@2004-01-02 | WWE | -0.051% | 10.1% | 1691 |
| SGMS@2004-01-02 | SGMS | 0.050% | -9.8% | 1782 |
| HTI@2004-11-01 | HALO | 0.045% | -8.9% | 2231 |
| BRKR@2004-01-02 | BRKR | 0.045% | -8.9% | 2067 |
| GPAC@2015-10-29 | PRPL | -0.045% | 8.8% | 378 |
| HEES@2006-01-31 | HEES | 0.044% | -8.8% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00318 | 146.0% | -0.4640% | 9.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00224 | 145.0% | 0.3243% | -6.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00174 | 172.2% | 0.2999% | -5.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00221 | 121.7% | 0.2691% | -5.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00283 | -87.3% | 0.2474% | -4.9% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00138 | 170.8% | -0.2350% | 4.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00267 | -82.8% | 0.2209% | -4.4% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00202 | 103.9% | 0.2102% | -4.2% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00276 | -73.9% | -0.2040% | 4.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00164 | 119.6% | -0.1956% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.36 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **64,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
