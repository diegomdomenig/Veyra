# r2_fc35_inventory_surprise_10q__h60

The main at DECAY 60; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 12% / 50% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.66 |
| residual Sharpe after momentum and reversal | 0.47 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.64 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 2.13 | 2.29 |
| P&L t-stat, gross, unsmoothed | 1.69 | 2.12 |
| Sharpe, gross, best-net half-life | 0.36 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.04 |
| best-net half-life | 2 | 2 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.47** | 0.09 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.53 | 0.47 | 0.09 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | 0.02 | -0.01 | 0.01 | -0.04 | 0.20 | 0.01 | -0.02 | 0.11 | -0.09 | -0.10 | -0.07 | -0.02 | 0.14 | 0.08 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.53 | -0.39% | 1.02% | 8.1% |
| 2 | -0.22 | 0.36 | -0.36% | 0.70% | 5.5% |
| 5 | -0.23 | 0.24 | -0.39% | 0.54% | 4.3% |
| 10 | -0.26 | 0.15 | -0.43% | 0.43% | 3.4% |
| 20 | -0.26 | 0.09 | -0.45% | 0.36% | 2.9% |
| 40 | -0.28 | 0.05 | -0.48% | 0.32% | 2.5% |
| 60 | -0.29 | 0.02 | -0.52% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.07 | 0.08 | 0.06 | 0.05 | 0.06 | 0.06 | 0.06 | 0.05 | 0.04 | 0.02 | 0.05 | 0.05 | 0.04 | 0.04 | 0.01 | 0.02 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.14 | -0.80 | -0.14 | -0.80 | -0.33 | -0.79 |
| 2013 | 0.03 | 0.25 | -0.76 | 0.25 | -0.76 | 0.42 | -0.32 |
| 2014 | 0.26 | 2.37 | 1.49 | 2.37 | 1.49 | 2.00 | 1.31 |
| 2015 | 0.34 | 1.38 | 0.43 | 1.38 | 0.43 | 1.11 | 0.39 |
| 2016 | 0.18 | 1.23 | 0.37 | 1.23 | 0.37 | 1.48 | 0.80 |
| 2017 | 0.05 | -0.42 | -1.34 | -0.42 | -1.34 | -1.00 | -1.73 |
| 2018 | 0.27 | 1.63 | 0.81 | 1.63 | 0.81 | 1.07 | 0.48 |
| 2019 | -0.17 | -0.28 | -0.97 | -0.28 | -0.97 | -0.48 | -1.01 |
| 2020 | -0.17 | -0.82 | -1.40 | -0.82 | -1.40 | -0.84 | -1.28 |
| 2021 | 0.25 | 1.31 | 0.61 | 1.31 | 0.61 | 1.19 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 13% of the gross P&L (12% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.85% against 0.88%).
- Against the market: long side 0.92% a year (Sharpe 0.45), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 8.18%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.73% | 0.71 | 0.30 |
| mid | 29% | 0.26% | 0.25 | 0.29 |
| high | -13% | -0.11% | -0.10 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.145% | 16.5% | 2285 |
| SPWRA@2008-09-30 | SPWR | 0.135% | 15.3% | 1937 |
| FSLR@2006-11-17 | FSLR | 0.129% | 14.6% | 1783 |
| PLCE@2004-01-02 | PLCE | -0.117% | -13.3% | 2049 |
| JOYG@2004-01-02 |  | 0.088% | 10.0% | 1195 |
| JCP@2004-01-02 | JCP | -0.087% | -9.9% | 1240 |
| SOLR@2008-07-24 |  | 0.078% | 8.8% | 60 |
| ABMD@2004-01-02 | ABMD | 0.075% | 8.5% | 1700 |
| COHR@2004-01-02 | COHR | -0.074% | -8.4% | 1788 |
| GBX@2004-01-02 | GBX | 0.072% | 8.2% | 1231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-16 | JCP@2004-01-02 | JCP | 0.02400 | -19.7% | -0.4732% | -5.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00379 | -92.8% | 0.3515% | 4.0% | yes |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00576 | 52.1% | 0.3004% | 3.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00340 | 84.2% | -0.2864% | -3.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00279 | 92.8% | 0.2586% | 2.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00335 | 68.6% | -0.2302% | -2.6% |  |
| 2012-08-07 | FLEX@2004-01-02 | FLEX | 0.03602 | 6.3% | 0.2273% | 2.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00409 | -55.0% | 0.2250% | 2.6% |  |
| 2012-02-22 | CE@2005-01-21 | CE | -0.08397 | -2.7% | 0.2238% | 2.5% |  |
| 2012-06-12 | FSLR@2006-11-17 | FSLR | -0.01047 | 21.2% | -0.2225% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.11 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **85,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
