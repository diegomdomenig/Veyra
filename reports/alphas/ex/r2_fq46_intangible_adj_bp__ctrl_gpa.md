# r2_fq46_intangible_adj_bp__ctrl_gpa

Control: gross profitability, TTM gross profit / assets (FQ4's quantity); ex-financials.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.73 |
| IC t-stat (Newey-West, 10 lags) | 5.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 5.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.72 |
| Sharpe, net, traded one session later | 0.76 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 1.58% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 0.46% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.58 |
| residual Sharpe after momentum and reversal | 1.04 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.60 |
| rank IC x 100 | 0.60 | 0.56 |
| IC t-stat | 5.05 | 4.09 |
| P&L t-stat, gross, unsmoothed | 2.83 | 1.73 |
| Sharpe, gross, best-net half-life | 0.98 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 | 0.39 |
| best-net half-life | 60 | 0 |
| style R² | 0.37 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **1.04** | 0.20 | -0.08 | 0.20 |
| unsmoothed (h0) | 0.98 | 1.04 | 0.20 | -0.08 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.29 | -0.08 | 0.03 | 0.05 | -0.10 | 0.31 | 0.17 | 0.27 | 0.11 | -0.28 | -0.44 | -0.08 | -0.33 | 0.16 | 0.37 | 1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.72 | 0.98 | 1.55% | 0.31% | 2.4% |
| 2 | 0.71 | 0.96 | 1.54% | 0.27% | 2.2% |
| 5 | 0.71 | 0.95 | 1.53% | 0.26% | 2.1% |
| 10 | 0.70 | 0.94 | 1.51% | 0.26% | 2.1% |
| 20 | 0.72 | 0.95 | 1.54% | 0.26% | 2.0% |
| 40 | 0.73 | 0.97 | 1.56% | 0.25% | 2.0% |
| 60 | 0.74 | 0.98 | 1.58% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.59 | 0.59 | 0.58 | 0.58 | 0.58 | 0.58 | 0.57 | 0.56 | 0.56 | 0.56 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.56 | 0.56 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | -0.72 | -1.03 | -0.72 | -1.03 | -0.77 | -1.05 |
| 2013 | -0.18 | -0.22 | -0.59 | -0.22 | -0.59 | -0.02 | -0.36 |
| 2014 | 0.77 | 1.82 | 1.54 | 1.82 | 1.54 | 1.51 | 1.26 |
| 2015 | 0.84 | 1.42 | 1.16 | 1.42 | 1.16 | 1.41 | 1.17 |
| 2016 | -0.03 | -0.36 | -0.61 | -0.36 | -0.61 | -0.66 | -0.90 |
| 2017 | 0.75 | 1.07 | 0.78 | 1.07 | 0.78 | 1.03 | 0.75 |
| 2018 | 1.76 | 3.39 | 3.15 | 3.39 | 3.15 | 3.48 | 3.26 |
| 2019 | 0.09 | -0.78 | -1.06 | -0.78 | -1.06 | -0.72 | -0.99 |
| 2020 | 0.59 | 1.15 | 0.94 | 1.15 | 0.94 | 1.50 | 1.30 |
| 2021 | 1.10 | 2.08 | 1.85 | 2.08 | 1.85 | 1.95 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: -11% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.14% against 2.11%).
- Against the market: long side 1.73% a year (Sharpe 0.88), short side 0.39% (Sharpe 0.28; positive = its names lagged the market); long share 82%. Raw: long 9.60%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.25% | 1.20 | 0.32 |
| mid | 37% | 0.77% | 0.78 | 0.33 |
| high | 4% | 0.09% | 0.08 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.084% | 4.0% | 2465 |
| STMP@2004-01-02 |  | 0.075% | 3.6% | 2424 |
| CROX@2006-02-08 | CROX | 0.070% | 3.3% | 2480 |
| STRP@2013-08-01 |  | -0.067% | -3.2% | 565 |
| TWP@2004-01-02 | TREX | 0.067% | 3.2% | 2471 |
| IDXX@2004-01-02 | IDXX | 0.064% | 3.1% | 2517 |
| UBNT@2011-10-14 | UI | 0.064% | 3.0% | 2307 |
| AMD@2004-01-02 | AMD | 0.063% | 3.0% | 1532 |
| TSLA@2010-06-29 | TSLA | -0.062% | -2.9% | 2478 |
| NVDA@2004-01-02 | NVDA | 0.061% | 2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00236 | 151.2% | -0.3563% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00197 | 170.8% | -0.3361% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00193 | 172.2% | -0.3320% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00171 | 146.0% | 0.2499% | 1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00234 | 97.6% | -0.2282% | -1.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00220 | -92.8% | 0.2042% | 1.0% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00138 | 130.0% | -0.1796% | -0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00200 | 85.3% | 0.1708% | 0.8% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00224 | -72.3% | 0.1619% | 0.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00233 | 68.6% | -0.1596% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.60 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **47,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
