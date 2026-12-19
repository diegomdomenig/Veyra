# r2_fc35_inventory_surprise_10q__all

The main without the SIC or inventory / assets filter (every name with the ratio); DECAY 40; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 15% / -8% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.46 |
| residual Sharpe after momentum and reversal | 0.40 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.47 |
| rank IC x 100 | 0.09 | 0.07 |
| IC t-stat | 2.06 | 1.67 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.54 |
| Sharpe, gross, best-net half-life | -0.03 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.40** | 0.08 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.46 | 0.40 | 0.08 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.05 | -0.02 | -0.00 | 0.03 | 0.18 | -0.01 | 0.00 | 0.11 | -0.10 | -0.13 | -0.04 | -0.05 | 0.18 | 0.08 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.46 | -1.28% | 1.88% | 15.0% |
| 2 | -0.67 | 0.18 | -1.16% | 1.22% | 9.7% |
| 5 | -0.59 | 0.10 | -0.94% | 0.86% | 6.8% |
| 10 | -0.51 | 0.06 | -0.75% | 0.59% | 4.7% |
| 20 | -0.47 | -0.01 | -0.69% | 0.43% | 3.4% |
| 40 | -0.43 | -0.03 | -0.65% | 0.35% | 2.8% |
| 60 | -0.40 | -0.03 | -0.62% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.05 | 0.01 | 0.04 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.01 | 0.01 | 0.01 | 0.03 | 0.03 | 0.03 | 0.01 | 0.01 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.99 | 1.07 | 1.99 | 1.07 | 0.86 | 0.55 |
| 2013 | 0.02 | -0.58 | -1.93 | -0.58 | -1.93 | -1.37 | -1.79 |
| 2014 | 0.33 | 1.24 | -0.01 | 1.24 | -0.01 | 0.32 | -0.14 |
| 2015 | 0.27 | 2.28 | 0.94 | 2.28 | 0.94 | 0.86 | 0.43 |
| 2016 | 0.13 | 0.44 | -0.92 | 0.44 | -0.92 | -0.26 | -0.69 |
| 2017 | 0.09 | -0.30 | -1.82 | -0.30 | -1.82 | -0.37 | -0.84 |
| 2018 | 0.09 | 0.47 | -0.75 | 0.47 | -0.75 | 0.99 | 0.59 |
| 2019 | -0.22 | -1.11 | -2.25 | -1.11 | -2.25 | -0.46 | -0.81 |
| 2020 | -0.16 | -0.77 | -1.72 | -0.77 | -1.72 | -0.91 | -1.23 |
| 2021 | 0.28 | 0.89 | -0.22 | 0.89 | -0.22 | 0.02 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 62% of the gross P&L (15% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.92% against 0.85%).
- Against the market: long side 0.18% a year (Sharpe 0.09), short side 0.66% (Sharpe 0.33; positive = its names lagged the market); long share 22%. Raw: long 7.41%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.78% | 0.71 | 0.27 |
| mid | -21% | -0.17% | -0.15 | 0.28 |
| high | 29% | 0.24% | 0.18 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KSS@2004-01-02 | KSS | -0.167% | -19.8% | 1194 |
| CONN@2004-01-02 | CONN | 0.102% | 12.0% | 960 |
| MRVL@2004-01-02 | MRVL | 0.093% | 11.0% | 1348 |
| FSLR@2006-11-17 | FSLR | 0.084% | 9.9% | 1597 |
| GME@2004-01-02 | GME | -0.083% | -9.8% | 1417 |
| CMVT@2004-01-02 | CMVT | -0.083% | -9.8% | 26 |
| BBBY@2004-01-02 | BBBY | -0.080% | -9.4% | 1353 |
| ANF@2004-01-02 | ANF | -0.079% | -9.3% | 1417 |
| HPQ@2004-01-02 | HPQ | 0.074% | 8.7% | 1568 |
| JOYG@2004-01-02 |  | 0.074% | 8.7% | 833 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.02208 | -48.4% | -1.0695% | -12.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00634 | 134.8% | -0.8543% | -10.1% |  |
| 2012-10-19 | MRVL@2004-01-02 | MRVL | -0.04639 | -14.3% | 0.6638% | 7.8% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01049 | 52.1% | 0.5469% | 6.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00444 | 92.7% | -0.4119% | -4.9% |  |
| 2012-10-11 | JCP@2004-01-02 | JCP | 0.04672 | 8.4% | 0.3927% | 4.6% |  |
| 2013-01-24 | KSS@2004-01-02 | KSS | -0.10897 | 3.3% | -0.3636% | -4.3% |  |
| 2012-07-05 | KSS@2004-01-02 | KSS | -0.05592 | 6.3% | -0.3500% | -4.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00364 | -92.8% | 0.3380% | 4.0% | yes |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00782 | 42.6% | 0.3330% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.05 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **85,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
