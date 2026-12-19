# r2_an57_bk_skill_rc__ctrl_eq

Control: the same events (eligible brokers with a skill) unweighted, x = a, DECAY 42.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 16% / 60% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.42 |
| residual Sharpe after momentum and reversal | 0.48 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.65 |
| rank IC x 100 | 0.16 | 0.19 |
| IC t-stat | 3.24 | 3.77 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.40 |
| Sharpe, gross, best-net half-life | 0.66 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.48** | 0.16 | 0.04 | 0.19 |
| unsmoothed (h0) | 0.50 | 0.48 | 0.11 | -0.04 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.03 | 0.03 | 0.07 | 0.02 | -0.11 | 0.41 | -0.13 | 0.12 | 0.02 | -0.21 | -0.12 | -0.13 | -0.09 | 0.12 | 0.26 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.50 | -0.86% | 1.65% | 13.1% |
| 2 | -0.31 | 0.40 | -0.62% | 1.17% | 9.3% |
| 5 | -0.24 | 0.37 | -0.47% | 0.94% | 7.4% |
| 10 | -0.16 | 0.39 | -0.30% | 0.75% | 6.0% |
| 20 | -0.02 | 0.47 | -0.04% | 0.59% | 4.6% |
| 40 | 0.16 | 0.59 | 0.26% | 0.46% | 3.6% |
| 60 | 0.26 | 0.66 | 0.44% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.13 | 0.13 | 0.12 | 0.14 | 0.16 | 0.13 | 0.11 | 0.14 | 0.11 | 0.13 | 0.11 | 0.11 | 0.09 | 0.09 | 0.06 | 0.07 | 0.07 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 1.21 | 0.76 | 0.45 | -0.62 | 1.21 | 0.76 |
| 2013 | 0.54 | 1.99 | 1.50 | 3.04 | 1.94 | 1.99 | 1.50 |
| 2014 | 0.11 | 1.86 | 1.41 | 0.96 | -0.04 | 1.86 | 1.41 |
| 2015 | 0.21 | 1.30 | 0.85 | 2.13 | 1.05 | 1.30 | 0.85 |
| 2016 | 0.14 | -1.31 | -1.69 | -0.45 | -1.40 | -1.31 | -1.69 |
| 2017 | 0.00 | 0.72 | 0.27 | -0.08 | -1.22 | 0.72 | 0.27 |
| 2018 | -0.06 | -0.05 | -0.52 | -1.39 | -2.41 | -0.05 | -0.52 |
| 2019 | 0.20 | 0.77 | 0.31 | 0.56 | -0.40 | 0.77 | 0.31 |
| 2020 | 0.12 | -1.16 | -1.47 | -0.18 | -0.82 | -1.16 | -1.47 |
| 2021 | 0.31 | 2.52 | 2.20 | 0.71 | 0.02 | 2.52 | 2.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -60% of the gross P&L (16% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.12% against 1.10%).
- Against the market: long side 0.78% a year (Sharpe 0.66), short side 0.26% (Sharpe 0.20; positive = its names lagged the market); long share 75%. Raw: long 8.66%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.28% | 0.43 | 0.18 |
| mid | 41% | 0.45% | 0.50 | 0.32 |
| high | 34% | 0.37% | 0.31 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.110% | 10.0% | 464 |
| SOLR@2008-07-24 |  | 0.084% | 7.7% | 368 |
| FB@2012-05-18 | FB | 0.076% | 6.9% | 2162 |
| XEC@2004-01-02 |  | 0.068% | 6.2% | 2475 |
| AMD@2004-01-02 | AMD | 0.058% | 5.3% | 1532 |
| ARNA@2004-01-02 | ARNA | 0.055% | 5.0% | 1530 |
| WLL@2004-01-02 | WLL | 0.054% | 4.9% | 1971 |
| AR@2013-10-10 | AR | 0.053% | 4.9% | 849 |
| TNDM@2013-11-14 | TNDM | 0.050% | 4.5% | 903 |
| TDSC@2004-01-02 | DDD | 0.049% | 4.5% | 2296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00339 | -92.8% | 0.3147% | 2.9% | yes |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00676 | 36.7% | 0.2483% | 2.3% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00822 | 29.6% | 0.2435% | 2.2% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00896 | 26.0% | -0.2330% | -2.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00347 | 62.5% | 0.2172% | 2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00217 | 97.6% | -0.2122% | -1.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00244 | 85.8% | -0.2092% | -1.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00377 | -55.0% | 0.2072% | 1.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00358 | -51.9% | 0.1855% | 1.7% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00284 | 65.0% | -0.1842% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -56% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.14% against 1.05%).
- Against the market: long side 1.16% a year (Sharpe 0.75), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 112%. Raw: long 9.04%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.22% | 0.24 | 0.16 |
| mid | 65% | 0.68% | 0.59 | 0.31 |
| high | 14% | 0.15% | 0.10 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.106% | 10.1% | 270 |
| AMD@2004-01-02 | AMD | 0.082% | 7.8% | 1093 |
| XEC@2004-01-02 |  | 0.078% | 7.4% | 1634 |
| VRX@2004-01-02 | BHC | 0.072% | 6.9% | 1031 |
| PLUG@2004-01-02 | PLUG | 0.071% | 6.7% | 274 |
| OXY@2004-01-02 | OXY | -0.069% | -6.6% | 1798 |
| APA@2004-01-02 | APA | -0.069% | -6.6% | 1432 |
| RRC@2004-01-02 | RRC | -0.065% | -6.3% | 1712 |
| WLL@2004-01-02 | WLL | 0.060% | 5.7% | 1248 |
| BCEI@2011-12-15 | BCEI | 0.059% | 5.6% | 444 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00661 | -92.8% | 0.6133% | 5.9% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00450 | -87.3% | 0.3930% | 3.8% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00613 | 51.2% | -0.3141% | -3.0% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00674 | -46.1% | -0.3110% | -3.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00319 | 95.2% | -0.3038% | -2.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00276 | 106.0% | 0.2930% | 2.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00387 | 74.6% | -0.2887% | -2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00238 | 112.4% | 0.2679% | 2.6% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00514 | 48.9% | -0.2516% | -2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00191 | 130.4% | -0.2485% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.19 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **93,515**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
