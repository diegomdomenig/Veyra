# r2_fc35_inventory_surprise_10q__rpos

The main where the release's revenue_sue > 0; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 14% / 45% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.34 |
| residual Sharpe after momentum and reversal | 0.34 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.33 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 1.88 | 1.97 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.22 |
| Sharpe, gross, best-net half-life | 0.17 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.06 |
| best-net half-life | 60 | 40 |
| style R² | 0.05 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.34** | 0.08 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.38 | 0.34 | 0.08 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.00 | 0.03 | -0.02 | -0.02 | 0.13 | 0.05 | -0.06 | 0.13 | -0.07 | -0.05 | -0.01 | 0.02 | 0.08 | 0.05 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.38 | -1.16% | 1.88% | 14.9% |
| 2 | -0.42 | 0.20 | -0.98% | 1.22% | 9.7% |
| 5 | -0.32 | 0.20 | -0.70% | 0.90% | 7.1% |
| 10 | -0.23 | 0.18 | -0.48% | 0.63% | 5.0% |
| 20 | -0.16 | 0.17 | -0.34% | 0.46% | 3.6% |
| 40 | -0.14 | 0.17 | -0.28% | 0.37% | 2.9% |
| 60 | -0.12 | 0.17 | -0.25% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.05 | 0.05 | 0.05 | 0.08 | 0.05 | 0.05 | 0.06 | 0.05 | 0.05 | 0.04 | 0.05 | 0.06 | 0.05 | 0.07 | 0.03 | 0.04 | 0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 0.93 | 0.28 | 0.93 | 0.28 | 0.39 | 0.16 |
| 2013 | 0.06 | 0.05 | -1.14 | 0.05 | -1.14 | 0.46 | 0.10 |
| 2014 | 0.27 | 1.27 | 0.17 | 1.27 | 0.17 | 0.00 | -0.37 |
| 2015 | 0.11 | 1.32 | 0.57 | 1.32 | 0.57 | 0.62 | 0.29 |
| 2016 | 0.10 | 1.05 | 0.06 | 1.05 | 0.06 | 0.48 | 0.14 |
| 2017 | -0.08 | -0.40 | -1.54 | -0.40 | -1.54 | -1.78 | -2.17 |
| 2018 | 0.14 | 0.91 | -0.11 | 0.91 | -0.11 | 1.85 | 1.52 |
| 2019 | -0.25 | -1.09 | -1.92 | -1.09 | -1.92 | -0.09 | -0.39 |
| 2020 | 0.11 | -0.06 | -0.63 | -0.06 | -0.63 | -0.78 | -1.02 |
| 2021 | 0.28 | 0.26 | -0.61 | 0.26 | -0.61 | 0.68 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 26% of the gross P&L (14% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.94% against 0.95%).
- Against the market: long side 0.09% a year (Sharpe 0.03), short side 0.87% (Sharpe 0.30; positive = its names lagged the market); long share 9%. Raw: long 7.39%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.86% | 0.54 | 0.27 |
| mid | 9% | 0.09% | 0.05 | 0.29 |
| high | 1% | 0.00% | 0.00 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.213% | 22.4% | 677 |
| RAD@2004-01-02 | RAD | 0.161% | 16.9% | 797 |
| MTSI@2012-03-15 | MTSI | 0.148% | 15.6% | 693 |
| UNFI@2004-01-02 | UNFI | -0.147% | -15.4% | 1101 |
| HZO@2004-01-02 | HZO | 0.133% | 14.0% | 447 |
| FSLR@2006-11-17 | FSLR | 0.133% | 13.9% | 756 |
| AAOI@2013-09-26 | AAOI | 0.114% | 12.0% | 480 |
| LCI@2004-01-02 | LCI | -0.109% | -11.4% | 648 |
| DE@2004-01-02 | DE | -0.109% | -11.4% | 477 |
| FIVE@2012-07-19 | FIVE | -0.105% | -11.1% | 1099 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.02849 | 42.6% | 1.2138% | 12.8% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.02373 | 40.2% | -0.9532% | -10.0% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | 0.02386 | 23.6% | 0.5619% | 5.9% |  |
| 2021-01-27 | RAD@2004-01-02 | RAD | 0.02611 | 19.1% | 0.4982% | 5.2% |  |
| 2012-11-07 | TEX@2004-01-02 | TEX | 0.07339 | -6.7% | -0.4944% | -5.2% |  |
| 2012-11-12 | GILD@2004-01-02 | GILD | 0.03519 | 13.7% | 0.4827% | 5.1% |  |
| 2015-10-28 | CAB@2004-06-25 | CAB | -0.02728 | 17.5% | -0.4767% | -5.0% |  |
| 2020-08-05 | EBS@2006-11-15 | EBS | 0.04658 | 9.6% | 0.4494% | 4.7% |  |
| 2015-10-26 | PBY@2004-01-02 | PBY | 0.01888 | 23.4% | 0.4413% | 4.6% |  |
| 2021-01-11 | HZO@2004-01-02 | HZO | 0.03950 | 10.6% | 0.4177% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.06 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **85,332**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
