# r2_fl28_rare_item_reaction_drift__x502

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; bare 5.02 filings (officer change, no other item) left out; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 21% / -2% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 3.14 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.91 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.47 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.60 | 0.45 |
| residual Sharpe after momentum and reversal | 0.69 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.54 |
| rank IC x 100 | 0.28 | 0.15 |
| IC t-stat | 3.14 | 1.72 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.36 |
| Sharpe, gross, best-net half-life | 0.27 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.69** | 0.00 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.60 | 0.69 | 0.00 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.02 | 0.02 | -0.05 | -0.07 | 0.02 | 0.09 | -0.01 | -0.02 | -0.01 | 0.02 | -0.03 | 0.00 | -0.02 | 0.02 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.60 | -2.81% | 3.44% | 27.3% |
| 2 | -1.45 | 0.55 | -2.01% | 2.51% | 19.9% |
| 5 | -1.25 | 0.47 | -1.58% | 1.93% | 15.4% |
| 10 | -0.93 | 0.48 | -1.10% | 1.41% | 11.2% |
| 20 | -0.64 | 0.46 | -0.72% | 0.99% | 7.8% |
| 40 | -0.50 | 0.34 | -0.58% | 0.72% | 5.7% |
| 60 | -0.45 | 0.27 | -0.54% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.08 | 0.03 | -0.00 | 0.07 | -0.02 | 0.03 | 0.06 | -0.02 | -0.03 | -0.07 | -0.03 | -0.04 | -0.04 | 0.03 | 0.04 | 0.04 | 0.11 | 0.22 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.16 | -3.14 | -0.16 | -3.14 | -1.40 | -2.27 |
| 2013 | 0.39 | 1.19 | -2.26 | 1.19 | -2.26 | 1.03 | 0.14 |
| 2014 | 0.36 | 1.03 | -2.25 | 1.03 | -2.25 | 0.98 | 0.12 |
| 2015 | -0.22 | -0.99 | -3.65 | -0.99 | -3.65 | -0.49 | -1.25 |
| 2016 | 0.49 | 1.35 | -1.40 | 1.35 | -1.40 | 0.10 | -0.68 |
| 2017 | 0.27 | 0.37 | -2.33 | 0.37 | -2.33 | 0.60 | -0.20 |
| 2018 | 0.09 | 2.42 | -0.15 | 2.42 | -0.15 | 0.89 | 0.16 |
| 2019 | 0.55 | 0.18 | -2.10 | 0.18 | -2.10 | -1.04 | -1.83 |
| 2020 | 0.38 | 0.66 | -1.01 | 0.66 | -1.01 | 0.92 | 0.42 |
| 2021 | 0.42 | 0.23 | -2.09 | 0.23 | -2.09 | 0.63 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 64% of the gross P&L (21% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.95% against 0.88%).
- Against the market: long side 0.10% a year (Sharpe 0.08), short side 0.78% (Sharpe 0.59; positive = its names lagged the market); long share 11%. Raw: long 7.94%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.08% | 0.09 | 0.30 |
| mid | 75% | 0.66% | 0.67 | 0.32 |
| high | 16% | 0.14% | 0.16 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CZR@2012-02-08 |  | -0.059% | -6.7% | 1827 |
| NXST@2004-01-02 | NXST | -0.054% | -6.1% | 2162 |
| CWEI@2004-01-02 |  | 0.053% | 6.1% | 1340 |
| PATK@2004-01-02 | PATK | -0.052% | -5.9% | 1491 |
| CADE@2017-04-13 | CADE | 0.048% | 5.5% | 775 |
| IHP@2004-01-02 | DIN | 0.048% | 5.5% | 2517 |
| VVUS@2004-01-02 | VVUS | 0.048% | 5.4% | 628 |
| MGG@2004-01-02 | MGM | 0.047% | 5.3% | 2517 |
| CDIS@2004-01-02 | HLX | -0.047% | -5.3% | 1968 |
| NBR@2004-01-02 | NBR | -0.046% | -5.3% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00229 | 172.2% | -0.3948% | -4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00163 | 230.9% | 0.3772% | 4.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00279 | 130.4% | -0.3635% | -4.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00240 | 103.9% | -0.2497% | -2.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00296 | 81.4% | -0.2406% | -2.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00286 | -81.2% | 0.2325% | 2.6% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00235 | 96.0% | -0.2252% | -2.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00251 | 87.7% | -0.2203% | -2.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00248 | 81.6% | 0.2026% | 2.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00269 | 74.6% | -0.2003% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.26 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **23,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
