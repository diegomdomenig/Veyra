# r2_fc32_cash_confirmation__h10

The main held 10 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 24% / 66% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 4.63 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0080 / 3.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.28 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.40 | 0.11 |
| residual Sharpe after momentum and reversal | 0.35 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.31 |
| rank IC x 100 | 0.32 | 0.31 |
| IC t-stat | 4.63 | 4.02 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.39 |
| Sharpe, gross, best-net half-life | 0.04 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.28 |
| best-net half-life | 60 | 20 |
| style R² | 0.50 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.35** | 0.21 | -0.05 | 0.10 |
| unsmoothed (h0) | 0.40 | 0.35 | 0.21 | -0.05 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.20 | -0.03 | 0.03 | -0.02 | -0.05 | 0.59 | -0.03 | 0.20 | 0.20 | -0.22 | -0.26 | 0.03 | -0.13 | 0.33 | 0.50 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.40 | -3.06% | 4.16% | 33.0% |
| 2 | -0.88 | 0.13 | -2.20% | 2.35% | 18.7% |
| 5 | -0.56 | 0.35 | -1.09% | 1.57% | 12.5% |
| 10 | -0.63 | 0.18 | -1.15% | 1.24% | 9.9% |
| 20 | -0.34 | 0.12 | -0.62% | 0.59% | 4.7% |
| 40 | -0.33 | 0.03 | -0.62% | 0.43% | 3.4% |
| 60 | -0.30 | 0.04 | -0.57% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.28 | 0.22 | 0.21 | 0.22 | 0.21 | 0.22 | 0.22 | 0.20 | 0.19 | 0.16 | 0.16 | 0.13 | 0.14 | 0.16 | 0.09 | 0.10 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -0.04 | -1.96 | -0.04 | -1.96 | 0.65 | 0.26 |
| 2013 | 0.02 | -1.21 | -3.31 | -1.21 | -3.31 | -0.74 | -1.28 |
| 2014 | 0.14 | -0.48 | -2.68 | -0.48 | -2.68 | 0.55 | -0.02 |
| 2015 | 0.49 | 0.98 | -0.75 | 0.98 | -0.75 | 1.47 | 1.13 |
| 2016 | 0.52 | 1.57 | -0.19 | 1.57 | -0.19 | -1.32 | -1.66 |
| 2017 | 0.96 | 1.27 | -0.44 | 1.27 | -0.44 | 0.84 | 0.47 |
| 2018 | 0.34 | 1.14 | -0.71 | 1.14 | -0.71 | 0.17 | -0.23 |
| 2019 | 0.18 | -0.38 | -1.76 | -0.38 | -1.76 | -1.73 | -2.14 |
| 2020 | 0.13 | 0.44 | -0.26 | 0.44 | -0.26 | -0.86 | -1.07 |
| 2021 | 0.18 | 0.46 | -0.80 | 0.46 | -0.80 | 1.76 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 34% of the gross P&L (24% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.40% against 1.27%).
- Against the market: long side 1.15% a year (Sharpe 0.43), short side 0.12% (Sharpe 0.04; positive = its names lagged the market); long share 91%. Raw: long 6.69%, short -5.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.09% | 0.54 | 0.19 |
| mid | 11% | 0.13% | 0.07 | 0.21 |
| high | 4% | 0.05% | 0.03 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FD@2004-01-02 | M | 0.165% | 13.0% | 350 |
| TPNL@2018-08-10 | PAYS | 0.162% | 12.7% | 46 |
| LCI@2004-01-02 | LCI | 0.156% | 12.3% | 250 |
| LAKE@2004-01-02 | LAKE | 0.151% | 11.8% | 59 |
| PVH@2004-01-02 | PVH | -0.149% | -11.7% | 334 |
| DDS@2004-01-02 | DDS | 0.127% | 10.0% | 368 |
| BKE@2004-01-02 | BKE | 0.118% | 9.2% | 310 |
| OSTK@2004-01-02 | OSTK | 0.114% | 9.0% | 290 |
| MW@2004-01-02 | TLRD | -0.112% | -8.8% | 252 |
| OYOG@2004-01-02 | GEOS | 0.104% | 8.2% | 150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02668 | 58.4% | -1.5580% | -12.2% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | -0.04312 | 28.1% | -1.2133% | -9.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.01219 | 71.9% | -0.8767% | -6.9% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | 0.03797 | 22.2% | 0.8439% | 6.6% |  |
| 2020-04-06 | DKS@2004-01-02 | DKS | -0.03800 | 21.1% | -0.8027% | -6.3% |  |
| 2020-06-24 | LAKE@2004-01-02 | LAKE | 0.04883 | 16.3% | 0.7945% | 6.2% |  |
| 2021-06-03 | PETS@2004-01-23 | PETS | -0.02742 | -28.3% | 0.7767% | 6.1% |  |
| 2020-04-07 | PVH@2004-01-02 | PVH | -0.04365 | 17.7% | -0.7716% | -6.1% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | -0.01701 | 45.2% | -0.7692% | -6.0% |  |
| 2020-06-24 | VVI@2004-01-02 | VVI | -0.05079 | -14.1% | 0.7185% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.31 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **78,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
