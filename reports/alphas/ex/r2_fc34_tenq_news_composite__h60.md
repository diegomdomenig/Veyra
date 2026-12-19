# r2_fc34_tenq_news_composite__h60

The main at DECAY 60; other names neutral; no position on sessions with fewer than 50 live names (FC34 c).

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.73 |
| residual Sharpe after momentum and reversal | 0.90 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.69 |
| rank IC x 100 | 0.15 | 0.14 |
| IC t-stat | 2.85 | 2.70 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.21 |
| Sharpe, gross, best-net half-life | 0.62 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.90** | 0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.83 | 0.90 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.06 | -0.04 | 0.02 | -0.00 | 0.04 | 0.03 | -0.22 | 0.05 | 0.04 | 0.01 | 0.07 | 0.07 | 0.06 | 0.09 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.83 | -0.28% | 1.05% | 8.3% |
| 2 | -0.29 | 0.52 | -0.35% | 0.72% | 5.7% |
| 5 | -0.22 | 0.46 | -0.26% | 0.57% | 4.5% |
| 10 | -0.10 | 0.48 | -0.12% | 0.46% | 3.7% |
| 20 | 0.06 | 0.57 | 0.08% | 0.39% | 3.1% |
| 40 | 0.19 | 0.63 | 0.24% | 0.34% | 2.7% |
| 60 | 0.20 | 0.62 | 0.27% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.11 | 0.07 | 0.07 | 0.06 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.07 | 0.07 | 0.08 | 0.06 | 0.06 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.08 | 1.12 | 2.08 | 1.12 | 1.93 | 1.60 |
| 2013 | 0.07 | -0.11 | -1.36 | -0.11 | -1.36 | 1.50 | 0.96 |
| 2014 | 0.25 | 3.25 | 1.91 | 3.25 | 1.91 | 2.42 | 1.88 |
| 2015 | 0.23 | 2.21 | 1.01 | 2.21 | 1.01 | 1.42 | 0.94 |
| 2016 | 0.27 | 1.10 | -0.14 | 1.10 | -0.14 | 0.65 | 0.17 |
| 2017 | 0.50 | 1.92 | 0.78 | 1.92 | 0.78 | 0.50 | 0.07 |
| 2018 | 0.23 | 0.60 | -0.48 | 0.60 | -0.48 | 0.27 | -0.18 |
| 2019 | -0.34 | -0.74 | -1.91 | -0.74 | -1.91 | -1.03 | -1.47 |
| 2020 | -0.18 | -1.99 | -2.81 | -1.99 | -2.81 | -1.94 | -2.29 |
| 2021 | 0.21 | 1.47 | 0.56 | 1.47 | 0.56 | 1.93 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.94% against 1.02%).
- Against the market: long side 0.82% a year (Sharpe 0.72), short side 0.19% (Sharpe 0.16; positive = its names lagged the market); long share 81%. Raw: long 8.69%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.25% | 0.34 | 0.29 |
| mid | 2% | 0.02% | 0.03 | 0.31 |
| high | 73% | 0.74% | 0.93 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.058% | 5.7% | 2270 |
| NVAX@2004-01-02 | NVAX | 0.050% | 4.9% | 838 |
| TEX@2004-01-02 | TEX | 0.048% | 4.7% | 2270 |
| CLF@2004-01-02 | CLF | -0.047% | -4.6% | 1849 |
| APOL@2004-01-02 |  | 0.045% | 4.4% | 1175 |
| EDMC@2009-10-02 | EDMC | 0.035% | 3.5% | 106 |
| SCHL@2004-01-02 | SCHL | 0.032% | 3.2% | 2216 |
| UCTT@2004-03-25 | UCTT | 0.032% | 3.1% | 1066 |
| W@2014-10-02 | W | -0.031% | -3.1% | 1175 |
| GPS@2004-01-02 | GPS | -0.031% | -3.1% | 2332 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00146 | 168.1% | -0.2457% | -2.4% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.00357 | 47.5% | 0.1699% | 1.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00170 | 95.9% | -0.1635% | -1.6% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.00504 | 31.1% | 0.1564% | 1.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00156 | 96.0% | 0.1494% | 1.5% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | -0.00291 | 51.2% | -0.1490% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 130.4% | 0.1446% | 1.4% |  |
| 2012-07-06 | INFA@2004-01-02 | INFA | -0.00518 | -27.6% | 0.1430% | 1.4% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | -0.00317 | 43.1% | -0.1366% | -1.3% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00274 | -48.4% | -0.1327% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.07 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **82,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
