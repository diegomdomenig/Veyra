# r2_fc34_tenq_news_composite__bs

B = the mean of the four components other than cash flow (inventory, receivables, deferred revenue, stock pay; at least 2), residualised each session (OLS) on the release's eps_sue and revenue_sue over names whose 10-Q became usable in the last 63 sessions; DECAY 20; other names neutral; no position on sessions with fewer than 50 live names (FC34 e).

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 14% / 20% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.28 |
| residual Sharpe after momentum and reversal | 0.58 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.45 |
| rank IC x 100 | 0.06 | 0.04 |
| IC t-stat | 1.28 | 0.85 |
| P&L t-stat, gross, unsmoothed | 1.25 | 1.00 |
| Sharpe, gross, best-net half-life | 0.50 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.58** | -0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.34 | 0.45 | -0.04 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.02 | -0.02 | -0.00 | 0.05 | -0.06 | 0.09 | -0.27 | 0.03 | 0.03 | 0.01 | 0.06 | 0.08 | 0.01 | 0.10 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.34 | -2.55% | 3.23% | 25.6% |
| 2 | -0.83 | 0.14 | -1.96% | 2.06% | 16.4% |
| 5 | -0.71 | 0.10 | -1.35% | 1.29% | 10.3% |
| 10 | -0.31 | 0.40 | -0.47% | 0.84% | 6.7% |
| 20 | -0.09 | 0.43 | -0.14% | 0.54% | 4.3% |
| 40 | 0.04 | 0.48 | 0.07% | 0.41% | 3.2% |
| 60 | 0.10 | 0.50 | 0.15% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.02 | -0.02 | -0.03 | -0.00 | 0.01 | 0.02 | -0.02 | 0.01 | 0.01 | -0.02 | -0.02 | 0.01 | -0.01 | -0.00 | 0.00 | 0.03 | -0.00 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.34 | 0.07 | -1.46 | -2.63 | 0.34 | 0.07 |
| 2013 | 0.16 | 1.15 | 0.65 | 1.54 | -0.45 | 1.15 | 0.65 |
| 2014 | 0.10 | 1.77 | 1.22 | 0.37 | -1.30 | 1.77 | 1.22 |
| 2015 | 0.15 | 0.09 | -0.38 | 0.72 | -0.74 | 0.09 | -0.38 |
| 2016 | 0.11 | 1.16 | 0.67 | 0.39 | -0.95 | 1.16 | 0.67 |
| 2017 | 0.14 | -0.16 | -0.61 | 1.53 | 0.11 | -0.16 | -0.61 |
| 2018 | -0.06 | 0.38 | -0.04 | -1.18 | -2.58 | 0.38 | -0.04 |
| 2019 | 0.16 | -0.33 | -0.78 | 1.09 | -0.35 | -0.33 | -0.78 |
| 2020 | -0.16 | -0.78 | -1.15 | 0.43 | -0.46 | -0.78 | -1.15 |
| 2021 | -0.05 | 1.94 | 1.60 | -0.08 | -1.48 | 1.94 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 84% of the gross P&L (14% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.51% against 0.76%).
- Against the market: long side 0.96% a year (Sharpe 0.63), short side -0.22% (Sharpe -0.14; positive = its names lagged the market); long share 129%. Raw: long 8.84%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.10% | 0.11 | 0.29 |
| mid | 18% | 0.14% | 0.14 | 0.31 |
| high | 69% | 0.53% | 0.54 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.097% | 12.6% | 2023 |
| BIIB@2004-01-02 | BIIB | 0.060% | 7.9% | 2517 |
| PTC@2004-01-02 | PAR | -0.060% | -7.8% | 442 |
| VIA.B@2004-01-02 | VIAC | -0.057% | -7.5% | 2517 |
| JOYG@2004-01-02 |  | 0.056% | 7.4% | 1297 |
| NVAX@2004-01-02 | NVAX | 0.054% | 7.1% | 912 |
| SOLR@2008-07-24 |  | 0.052% | 6.8% | 311 |
| GKOS@2015-06-25 | GKOS | -0.051% | -6.6% | 1042 |
| W@2014-10-02 | W | -0.048% | -6.3% | 1219 |
| WRNC@2004-01-02 |  | 0.048% | 6.3% | 204 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.00910 | 38.7% | 0.3522% | 4.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00226 | 134.8% | 0.3043% | 4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 230.9% | 0.3006% | 3.9% |  |
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.01023 | 29.2% | 0.2988% | 3.9% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.01682 | 17.3% | 0.2901% | 3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00209 | 130.4% | 0.2726% | 3.6% |  |
| 2012-02-17 | GILD@2004-01-02 | GILD | 0.01737 | -14.2% | -0.2475% | -3.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00278 | 84.2% | -0.2338% | -3.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00193 | 114.4% | 0.2204% | 2.9% |  |
| 2012-10-04 | INFA@2004-01-02 | INFA | -0.00967 | -22.6% | 0.2184% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 68% of the gross P&L (19% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.78% against 0.90%).
- Against the market: long side 0.12% a year (Sharpe 0.05), short side 0.78% (Sharpe 0.31; positive = its names lagged the market); long share 13%. Raw: long 6.69%, short -5.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.87% | 0.49 | 0.25 |
| mid | -7% | -0.06% | -0.04 | 0.27 |
| high | 10% | 0.09% | 0.05 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.225% | 25.1% | 475 |
| GCO@2004-01-02 | GCO | 0.193% | 21.5% | 664 |
| HIBB@2004-01-02 | HIBB | 0.172% | 19.2% | 680 |
| RSC@2004-01-02 | REX | -0.170% | -19.0% | 501 |
| RH@2012-11-02 | RH | -0.152% | -17.0% | 550 |
| KMRT@2004-01-02 | SHLD | -0.144% | -16.1% | 380 |
| METH@2004-01-09 | MEI | -0.135% | -15.1% | 335 |
| GBX@2004-01-02 | GBX | 0.133% | 14.8% | 338 |
| ROST@2004-01-02 | ROST | 0.122% | 13.6% | 705 |
| AMBA@2012-10-10 | AMBA | 0.121% | 13.5% | 552 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00700 | 151.2% | 1.0585% | 11.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02912 | 24.8% | -0.7225% | -8.1% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | 0.02253 | 24.5% | 0.5514% | 6.2% |  |
| 2012-07-31 | MGLN@2004-01-06 | MGLN | 0.04165 | -13.2% | -0.5478% | -6.1% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02846 | -18.3% | -0.5222% | -5.8% |  |
| 2012-06-06 | IRM@2004-01-02 | IRM | -0.03537 | 13.8% | -0.4883% | -5.5% |  |
| 2016-01-21 | MU@2004-01-02 | MU | -0.05854 | 8.0% | -0.4660% | -5.2% |  |
| 2020-04-17 | GCO@2004-01-02 | GCO | 0.02206 | 20.2% | 0.4461% | 5.0% |  |
| 2016-04-13 | CONN@2004-01-02 | CONN | -0.02672 | 16.7% | -0.4461% | -5.0% |  |
| 2020-04-06 | URBN@2004-01-02 | URBN | -0.02217 | 20.0% | -0.4445% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.03 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **82,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
