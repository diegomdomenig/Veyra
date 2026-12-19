# r2_fc35_inventory_surprise_10q__sue

-SUR(d) residualised each session (OLS) on the release's eps_sue and revenue_sue (clipped +-6) over eligible names whose 10-Q became usable in the last 63 sessions; DECAY 40; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 14% / -19% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.67 |
| residual Sharpe after momentum and reversal | 0.53 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.64 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 2.53 | 2.42 |
| P&L t-stat, gross, unsmoothed | 1.78 | 2.18 |
| Sharpe, gross, best-net half-life | 0.45 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.15 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.53** | 0.06 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.55 | 0.53 | 0.06 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | 0.05 | -0.04 | 0.03 | -0.02 | 0.15 | 0.02 | -0.05 | 0.08 | -0.08 | -0.09 | -0.08 | -0.01 | 0.10 | 0.06 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.55 | -0.92% | 1.82% | 14.4% |
| 2 | -0.28 | 0.44 | -0.57% | 1.20% | 9.5% |
| 5 | -0.12 | 0.49 | -0.23% | 0.88% | 7.0% |
| 10 | -0.04 | 0.45 | -0.07% | 0.60% | 4.7% |
| 20 | -0.07 | 0.32 | -0.12% | 0.43% | 3.4% |
| 40 | -0.14 | 0.19 | -0.26% | 0.35% | 2.8% |
| 60 | -0.18 | 0.13 | -0.33% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.06 | 0.06 | 0.06 | 0.06 | 0.08 | 0.08 | 0.06 | 0.06 | 0.04 | 0.03 | 0.05 | 0.03 | 0.04 | 0.05 | 0.03 | 0.05 | 0.05 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.66 | -0.21 | 0.66 | -0.21 | -0.15 | -0.47 |
| 2013 | 0.02 | 0.03 | -1.18 | 0.03 | -1.18 | 0.85 | 0.28 |
| 2014 | 0.45 | 2.52 | 1.48 | 2.52 | 1.48 | 1.55 | 0.99 |
| 2015 | 0.23 | 1.59 | 0.52 | 1.59 | 0.52 | 1.21 | 0.61 |
| 2016 | 0.10 | 0.43 | -0.73 | 0.43 | -0.73 | 0.63 | 0.00 |
| 2017 | 0.02 | -0.69 | -1.92 | -0.69 | -1.92 | -0.74 | -1.38 |
| 2018 | 0.23 | 1.93 | 0.86 | 1.93 | 0.86 | 1.45 | 0.96 |
| 2019 | -0.14 | -1.22 | -2.14 | -1.22 | -2.14 | -0.61 | -1.08 |
| 2020 | -0.10 | -0.41 | -1.23 | -0.41 | -1.23 | -0.55 | -0.96 |
| 2021 | 0.22 | 1.13 | 0.25 | 1.13 | 0.25 | 1.42 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 41% of the gross P&L (14% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.16% against 1.14%).
- Against the market: long side 0.34% a year (Sharpe 0.13), short side 0.80% (Sharpe 0.33; positive = its names lagged the market); long share 30%. Raw: long 7.92%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.09% | 0.82 | 0.29 |
| mid | 18% | 0.20% | 0.16 | 0.29 |
| high | -13% | -0.15% | -0.11 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KSS@2004-01-02 | KSS | -0.187% | -16.4% | 1133 |
| CONN@2004-01-02 | CONN | 0.141% | 12.3% | 960 |
| FSLR@2006-11-17 | FSLR | 0.141% | 12.3% | 1277 |
| ANF@2004-01-02 | ANF | -0.107% | -9.3% | 1417 |
| LTD@2004-01-02 | LB | -0.105% | -9.1% | 1487 |
| GBX@2004-01-02 | GBX | 0.096% | 8.4% | 800 |
| MOV@2004-01-02 | MOV | -0.096% | -8.4% | 1302 |
| MDT@2004-01-02 | MDT | -0.095% | -8.3% | 213 |
| A@2004-01-02 | A | -0.092% | -8.0% | 1541 |
| MTSI@2012-03-15 | MTSI | 0.090% | 7.8% | 1093 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00602 | 134.8% | -0.8112% | -7.1% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01133 | 52.1% | 0.5906% | 5.2% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01335 | 43.4% | 0.5801% | 5.1% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.01526 | -36.4% | -0.5553% | -4.9% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01267 | 42.6% | 0.5399% | 4.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00581 | -92.8% | 0.5393% | 4.7% | yes |
| 2012-07-05 | KSS@2004-01-02 | KSS | -0.08268 | 6.3% | -0.5175% | -4.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00504 | 92.7% | -0.4677% | -4.1% |  |
| 2012-07-27 | MDT@2004-01-02 | MDT | -0.10788 | 3.9% | -0.4222% | -3.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00613 | 67.9% | -0.4160% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.11 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **85,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
