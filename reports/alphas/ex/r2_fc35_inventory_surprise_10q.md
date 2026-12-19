# r2_fc35_inventory_surprise_10q

-SUR(d), d = 365 x inventory / cogs_ttm (else inventory / revenue_ttm), the seasonal surprise standardised by its previous 8 values, public by the 10-Q; SIC 20-39 or 50-59 and inventory / assets > 5%; DECAY 40 from the 10-Q; other names neutral; no position on sessions with fewer than 30 live names (FC35 a).

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.53 |
| residual Sharpe after momentum and reversal | 0.39 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.51 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 2.38 | 2.21 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.78 |
| Sharpe, gross, best-net half-life | 0.17 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.39** | 0.09 | -0.01 | 0.04 |
| unsmoothed (h0) | 0.44 | 0.39 | 0.09 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | 0.02 | -0.02 | 0.01 | -0.04 | 0.21 | -0.00 | -0.04 | 0.13 | -0.09 | -0.09 | -0.04 | -0.01 | 0.14 | 0.10 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.44 | -1.14% | 1.79% | 14.2% |
| 2 | -0.49 | 0.26 | -0.94% | 1.19% | 9.5% |
| 5 | -0.33 | 0.29 | -0.60% | 0.87% | 6.9% |
| 10 | -0.24 | 0.26 | -0.40% | 0.59% | 4.7% |
| 20 | -0.22 | 0.17 | -0.38% | 0.43% | 3.4% |
| 40 | -0.23 | 0.11 | -0.40% | 0.35% | 2.8% |
| 60 | -0.23 | 0.08 | -0.42% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.07 | 0.05 | 0.05 | 0.06 | 0.06 | 0.05 | 0.06 | 0.06 | 0.03 | 0.02 | 0.04 | 0.03 | 0.02 | 0.04 | 0.02 | 0.03 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.24 | 0.38 | 1.24 | 0.38 | -0.07 | -0.37 |
| 2013 | 0.02 | -0.24 | -1.42 | -0.24 | -1.42 | 0.38 | -0.10 |
| 2014 | 0.38 | 2.03 | 0.95 | 2.03 | 0.95 | 0.89 | 0.42 |
| 2015 | 0.18 | 1.49 | 0.39 | 1.49 | 0.39 | 0.64 | 0.15 |
| 2016 | 0.21 | 1.02 | -0.13 | 1.02 | -0.13 | 0.91 | 0.41 |
| 2017 | -0.01 | -0.71 | -1.91 | -0.71 | -1.91 | -1.24 | -1.77 |
| 2018 | 0.15 | 1.19 | 0.08 | 1.19 | 0.08 | 1.03 | 0.63 |
| 2019 | -0.24 | -1.51 | -2.46 | -1.51 | -2.46 | -0.50 | -0.87 |
| 2020 | -0.12 | -0.77 | -1.52 | -0.77 | -1.52 | -0.95 | -1.25 |
| 2021 | 0.37 | 1.31 | 0.36 | 1.31 | 0.36 | 1.31 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 16% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.94% against 0.89%).
- Against the market: long side 0.24% a year (Sharpe 0.10), short side 0.64% (Sharpe 0.26; positive = its names lagged the market); long share 27%. Raw: long 7.77%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 1.12% | 0.86 | 0.29 |
| mid | -20% | -0.18% | -0.14 | 0.29 |
| high | -6% | -0.05% | -0.04 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KSS@2004-01-02 | KSS | -0.200% | -22.5% | 1174 |
| FSLR@2006-11-17 | FSLR | 0.150% | 16.8% | 1277 |
| CONN@2004-01-02 | CONN | 0.122% | 13.7% | 960 |
| HPQ@2004-01-02 | HPQ | 0.107% | 12.0% | 1548 |
| ANF@2004-01-02 | ANF | -0.099% | -11.1% | 1417 |
| BBBY@2004-01-02 | BBBY | -0.097% | -10.9% | 1333 |
| A@2004-01-02 | A | -0.096% | -10.8% | 1542 |
| GBX@2004-01-02 | GBX | 0.093% | 10.4% | 880 |
| JOYG@2004-01-02 |  | 0.092% | 10.4% | 813 |
| SPWRA@2008-09-30 | SPWR | 0.092% | 10.3% | 1349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00817 | 134.8% | -1.1011% | -12.4% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01275 | 52.1% | 0.6649% | 7.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00582 | 92.7% | -0.5393% | -6.1% |  |
| 2012-07-05 | KSS@2004-01-02 | KSS | -0.08550 | 6.3% | -0.5351% | -6.0% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01068 | 42.6% | 0.4548% | 5.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00473 | -92.8% | 0.4389% | 4.9% | yes |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.01129 | -36.4% | -0.4109% | -4.6% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00922 | 43.4% | 0.4005% | 4.5% |  |
| 2012-07-27 | MDT@2004-01-02 | MDT | -0.10038 | 3.9% | -0.3929% | -4.4% |  |
| 2013-01-24 | KSS@2004-01-02 | KSS | -0.10859 | 3.3% | -0.3624% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.03 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **84,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
