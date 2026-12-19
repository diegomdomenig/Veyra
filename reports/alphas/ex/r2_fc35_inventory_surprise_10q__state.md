# r2_fc35_inventory_surprise_10q__state

-SUR(d), d = 365 x inventory / cogs_ttm (else inventory / revenue_ttm), the seasonal surprise standardised by its previous 8 values, public by the 10-Q; SIC 20-39 or 50-59 and inventory / assets > 5%; held until the next quarter replaces it (state); other names neutral; no position on sessions with fewer than 30 live names (FC35 b).

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 12% / 67% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.43 |
| residual Sharpe after momentum and reversal | 0.24 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.42 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 1.63 | 1.46 |
| P&L t-stat, gross, unsmoothed | 1.06 | 1.36 |
| Sharpe, gross, best-net half-life | 0.33 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.09 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.24** | 0.09 | 0.00 | 0.06 |
| unsmoothed (h0) | 0.33 | 0.24 | 0.09 | 0.00 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.03 | -0.03 | 0.01 | -0.03 | 0.20 | -0.02 | -0.02 | 0.13 | -0.10 | -0.09 | -0.04 | -0.03 | 0.15 | 0.09 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.33 | -0.19% | 0.51% | 4.1% |
| 2 | -0.16 | 0.22 | -0.27% | 0.41% | 3.2% |
| 5 | -0.19 | 0.16 | -0.34% | 0.37% | 2.9% |
| 10 | -0.22 | 0.12 | -0.38% | 0.34% | 2.7% |
| 20 | -0.24 | 0.09 | -0.42% | 0.32% | 2.5% |
| 40 | -0.28 | 0.03 | -0.50% | 0.30% | 2.4% |
| 60 | -0.30 | -0.00 | -0.54% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.05 | 0.06 | 0.05 | 0.05 | 0.06 | 0.05 | 0.05 | 0.04 | 0.05 | 0.04 | 0.04 | 0.05 | 0.04 | 0.06 | 0.05 | 0.05 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.40 | -0.03 | 0.40 | -0.03 | 0.40 | -0.03 |
| 2013 | -0.07 | 0.33 | -0.28 | 0.33 | -0.28 | 0.33 | -0.28 |
| 2014 | 0.24 | 1.09 | 0.54 | 1.09 | 0.54 | 1.09 | 0.54 |
| 2015 | 0.27 | 0.88 | 0.38 | 0.88 | 0.38 | 0.88 | 0.38 |
| 2016 | 0.13 | 0.79 | 0.28 | 0.79 | 0.28 | 0.79 | 0.28 |
| 2017 | 0.03 | 0.13 | -0.38 | 0.13 | -0.38 | 0.13 | -0.38 |
| 2018 | 0.17 | 1.06 | 0.61 | 1.06 | 0.61 | 1.06 | 0.61 |
| 2019 | -0.10 | 0.19 | -0.19 | 0.19 | -0.19 | 0.19 | -0.19 |
| 2020 | -0.22 | -0.98 | -1.30 | -0.98 | -1.30 | -0.98 | -1.30 |
| 2021 | 0.19 | 0.54 | 0.13 | 0.54 | 0.13 | 0.54 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: -52% of the gross P&L (12% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.57% against 0.57%).
- Against the market: long side 0.92% a year (Sharpe 0.45), short side -0.35% (Sharpe -0.17; positive = its names lagged the market); long share 163%. Raw: long 8.25%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.41% | 0.39 | 0.30 |
| mid | 47% | 0.27% | 0.25 | 0.29 |
| high | -19% | -0.11% | -0.10 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.120% | 20.9% | 2064 |
| HPQ@2004-01-02 | HPQ | 0.113% | 19.7% | 2468 |
| JOYG@2004-01-02 |  | 0.107% | 18.7% | 1297 |
| PLCE@2004-01-02 | PLCE | -0.098% | -17.1% | 2287 |
| AMZN@2004-01-02 | AMZN | -0.083% | -14.6% | 2483 |
| CONN@2004-01-02 | CONN | 0.079% | 13.9% | 1513 |
| SOLR@2008-07-24 |  | 0.078% | 13.5% | 60 |
| AAOI@2013-09-26 | AAOI | 0.073% | 12.7% | 1440 |
| SIG@2004-11-16 | SIG | -0.071% | -12.3% | 2293 |
| IRBT@2005-11-09 | IRBT | 0.069% | 12.1% | 1708 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-16 | JCP@2004-01-02 | JCP | 0.02641 | -19.7% | -0.5208% | -9.1% |  |
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.01453 | 29.2% | 0.4242% | 7.4% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.02431 | 15.7% | -0.3828% | -6.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00287 | 124.5% | 0.3574% | 6.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00382 | -92.8% | 0.3546% | 6.2% | yes |
| 2012-11-29 | KSS@2004-01-02 | KSS | -0.02532 | -12.0% | 0.3034% | 5.3% |  |
| 2012-02-21 | JWN@2004-01-02 | JWN | -0.08699 | 3.2% | -0.2807% | -4.9% |  |
| 2012-07-26 | GTI@2004-01-02 | GTI | -0.01564 | 17.8% | -0.2785% | -4.9% |  |
| 2012-02-16 | JWN@2004-01-02 | JWN | -0.11605 | 2.3% | -0.2685% | -4.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00314 | 84.2% | -0.2641% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.14 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **84,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
