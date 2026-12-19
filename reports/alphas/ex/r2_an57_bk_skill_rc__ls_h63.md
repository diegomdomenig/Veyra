# r2_an57_bk_skill_rc__ls_h63

As ls with the skill over k'+1 .. k'+63.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 14% / -15% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.39 |
| residual Sharpe after momentum and reversal | 0.50 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.32 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.18 | -0.44 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.29 |
| Sharpe, gross, best-net half-life | 0.31 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.36 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.50** | 0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.44 | 0.50 | 0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.01 | -0.02 | -0.04 | -0.00 | 0.03 | 0.14 | 0.02 | 0.05 | 0.01 | -0.05 | -0.03 | -0.00 | -0.01 | 0.03 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.44 | -1.11% | 1.66% | 13.2% |
| 2 | -0.43 | 0.39 | -0.75% | 1.18% | 9.4% |
| 5 | -0.41 | 0.31 | -0.68% | 0.95% | 7.6% |
| 10 | -0.47 | 0.18 | -0.74% | 0.77% | 6.1% |
| 20 | -0.62 | -0.02 | -0.88% | 0.60% | 4.8% |
| 40 | -0.72 | -0.17 | -0.95% | 0.47% | 3.7% |
| 60 | -0.72 | -0.21 | -0.93% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | -0.02 | -0.05 | -0.05 | -0.03 | -0.02 | -0.02 | 0.02 | 0.01 | 0.01 | -0.01 | 0.02 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | 0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.01 | -0.01 | 1.01 | -0.01 | 0.68 | -0.03 |
| 2013 | -0.09 | -0.36 | -1.62 | -0.36 | -1.62 | -0.88 | -1.73 |
| 2014 | 0.11 | 1.07 | -0.08 | 1.07 | -0.08 | 1.28 | 0.54 |
| 2015 | 0.08 | 1.48 | 0.31 | 1.48 | 0.31 | 0.53 | -0.26 |
| 2016 | 0.08 | 0.29 | -0.95 | 0.29 | -0.95 | 0.57 | -0.26 |
| 2017 | -0.00 | 0.66 | -0.49 | 0.66 | -0.49 | 1.17 | 0.39 |
| 2018 | 0.02 | 0.79 | -0.47 | 0.79 | -0.47 | 1.21 | 0.39 |
| 2019 | -0.37 | -1.54 | -2.53 | -1.54 | -2.53 | -1.24 | -1.94 |
| 2020 | -0.01 | 0.05 | -0.78 | 0.05 | -0.78 | -0.87 | -1.45 |
| 2021 | 0.00 | 1.18 | 0.33 | 1.18 | 0.33 | 1.04 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 83% of the gross P&L (14% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.66% against 0.80%).
- Against the market: long side 0.69% a year (Sharpe 0.43), short side 0.12% (Sharpe 0.08; positive = its names lagged the market); long share 85%. Raw: long 8.55%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.20% | 0.22 | 0.16 |
| mid | 49% | 0.39% | 0.33 | 0.31 |
| high | 26% | 0.21% | 0.15 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.116% | 14.5% | 270 |
| CLR@2007-05-15 | CLR | -0.096% | -12.1% | 1920 |
| AMC@2013-12-18 | AMC | 0.070% | 8.8% | 611 |
| NVAX@2004-01-02 | NVAX | -0.070% | -8.8% | 180 |
| GME@2004-01-02 | GME | -0.067% | -8.4% | 976 |
| TSLA@2010-06-29 | TSLA | -0.065% | -8.1% | 1922 |
| XENT@2014-07-24 | XENT | -0.063% | -7.9% | 472 |
| BCEI@2011-12-15 | BCEI | 0.061% | 7.7% | 403 |
| APA@2004-01-02 | APA | -0.061% | -7.6% | 1432 |
| MU@2004-01-02 | MU | 0.057% | 7.1% | 1944 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00762 | -92.8% | 0.7072% | 8.9% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00565 | 95.2% | 0.5378% | 6.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00300 | 134.8% | -0.4049% | -5.1% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | -0.00802 | -46.1% | 0.3700% | 4.6% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00713 | 51.2% | -0.3652% | -4.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00498 | -66.0% | 0.3288% | 4.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00375 | 87.0% | 0.3261% | 4.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00425 | 74.6% | 0.3169% | 4.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00234 | 130.4% | -0.3058% | -3.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00570 | -51.9% | 0.2956% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.08 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **93,669**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
