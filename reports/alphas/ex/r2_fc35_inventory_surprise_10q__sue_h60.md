# r2_fc35_inventory_surprise_10q__sue_h60

__sue (residualised on eps_sue and revenue_sue) at DECAY 60; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 12% / 31% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.78 |
| residual Sharpe after momentum and reversal | 0.61 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.74 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 2.28 | 2.47 |
| P&L t-stat, gross, unsmoothed | 2.05 | 2.54 |
| Sharpe, gross, best-net half-life | 0.39 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.12 |
| best-net half-life | 5 | 5 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.61** | 0.07 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.65 | 0.61 | 0.07 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.05 | 0.03 | -0.02 | 0.03 | -0.02 | 0.15 | 0.01 | -0.05 | 0.08 | -0.08 | -0.09 | -0.07 | -0.02 | 0.10 | 0.06 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.65 | -0.20% | 1.06% | 8.4% |
| 2 | -0.08 | 0.49 | -0.14% | 0.71% | 5.6% |
| 5 | -0.08 | 0.39 | -0.14% | 0.54% | 4.3% |
| 10 | -0.10 | 0.30 | -0.18% | 0.44% | 3.5% |
| 20 | -0.14 | 0.22 | -0.24% | 0.36% | 2.9% |
| 40 | -0.20 | 0.12 | -0.35% | 0.32% | 2.6% |
| 60 | -0.23 | 0.08 | -0.41% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.10 | 0.08 | 0.09 | 0.08 | 0.07 | 0.09 | 0.11 | 0.09 | 0.10 | 0.08 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.49 | -1.15 | -0.49 | -1.15 | -0.49 | -0.86 |
| 2013 | -0.04 | 0.25 | -0.65 | 0.25 | -0.65 | 0.74 | 0.18 |
| 2014 | 0.19 | 2.39 | 1.50 | 2.39 | 1.50 | 1.16 | 0.60 |
| 2015 | 0.27 | 1.57 | 0.64 | 1.57 | 0.64 | 1.05 | 0.48 |
| 2016 | 0.15 | 0.88 | -0.00 | 0.88 | -0.00 | 1.01 | 0.43 |
| 2017 | 0.15 | 0.40 | -0.48 | 0.40 | -0.48 | -0.63 | -1.21 |
| 2018 | 0.39 | 2.20 | 1.41 | 2.20 | 1.41 | 1.46 | 1.00 |
| 2019 | -0.11 | -0.16 | -0.85 | -0.16 | -0.85 | -0.41 | -0.85 |
| 2020 | -0.12 | -0.47 | -1.13 | -0.47 | -1.13 | -0.53 | -0.95 |
| 2021 | 0.19 | 1.19 | 0.46 | 1.19 | 0.46 | 1.41 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 31% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.03% against 1.10%).
- Against the market: long side 1.00% a year (Sharpe 0.49), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 92%. Raw: long 8.27%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.67% | 0.62 | 0.30 |
| mid | 53% | 0.58% | 0.55 | 0.29 |
| high | -13% | -0.15% | -0.13 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.141% | 12.8% | 1937 |
| FSLR@2006-11-17 | FSLR | 0.131% | 11.9% | 1783 |
| HPQ@2004-01-02 | HPQ | 0.113% | 10.3% | 2285 |
| JOYG@2004-01-02 |  | 0.104% | 9.4% | 1195 |
| JCP@2004-01-02 | JCP | -0.086% | -7.9% | 1240 |
| SOLR@2008-07-24 |  | 0.079% | 7.2% | 60 |
| ABMD@2004-01-02 | ABMD | 0.079% | 7.2% | 1700 |
| LTD@2004-01-02 |  | -0.079% | -7.2% | 2200 |
| BSX@2004-01-02 | BSX | -0.074% | -6.7% | 1812 |
| COHR@2004-01-02 | COHR | -0.072% | -6.5% | 1788 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-16 | JCP@2004-01-02 | JCP | 0.02570 | -19.7% | -0.5067% | -4.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00396 | -92.8% | 0.3675% | 3.3% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00354 | 84.2% | -0.2984% | -2.7% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00570 | 52.1% | 0.2974% | 2.7% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.01527 | 17.3% | 0.2634% | 2.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00281 | 92.8% | 0.2608% | 2.4% |  |
| 2012-06-12 | FSLR@2006-11-17 | FSLR | -0.01162 | 21.2% | -0.2468% | -2.2% |  |
| 2012-07-18 | GWW@2004-01-02 | GWW | -0.02103 | 11.4% | -0.2403% | -2.2% |  |
| 2012-08-07 | FLEX@2004-01-02 | FLEX | 0.03664 | 6.3% | 0.2311% | 2.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00426 | -51.9% | 0.2207% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.18 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **85,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
