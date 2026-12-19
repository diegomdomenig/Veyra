# r2_fc34_tenq_news_composite__rec_h60

__rec (receivables alone) at DECAY 60; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.38 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.35 |
| residual Sharpe after momentum and reversal | 0.30 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.32 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 1.84 | 1.96 |
| P&L t-stat, gross, unsmoothed | 0.90 | 1.07 |
| Sharpe, gross, best-net half-life | 0.18 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.30** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.30 | 0.30 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.06 | -0.02 | 0.00 | -0.03 | 0.06 | 0.00 | -0.14 | 0.02 | 0.04 | 0.01 | 0.02 | 0.08 | -0.03 | 0.05 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.30 | -0.88% | 1.06% | 8.4% |
| 2 | -0.63 | 0.05 | -0.90% | 0.72% | 5.7% |
| 5 | -0.59 | -0.02 | -0.84% | 0.55% | 4.4% |
| 10 | -0.52 | -0.02 | -0.73% | 0.45% | 3.6% |
| 20 | -0.40 | 0.04 | -0.57% | 0.38% | 3.0% |
| 40 | -0.26 | 0.15 | -0.37% | 0.33% | 2.6% |
| 60 | -0.20 | 0.18 | -0.29% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.03 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.00 | 0.02 | 0.02 | 0.02 | -0.00 | 0.01 | -0.00 | -0.01 | -0.02 | -0.01 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.97 | 0.22 | 0.97 | 0.22 | 1.77 | 1.46 |
| 2013 | 0.12 | -0.14 | -1.25 | -0.14 | -1.25 | 1.61 | 1.16 |
| 2014 | 0.16 | 2.48 | 1.51 | 2.48 | 1.51 | 1.27 | 0.85 |
| 2015 | -0.04 | -1.03 | -2.01 | -1.03 | -2.01 | -0.52 | -0.89 |
| 2016 | 0.17 | 1.46 | 0.48 | 1.46 | 0.48 | -1.16 | -1.57 |
| 2017 | 0.31 | 1.34 | 0.33 | 1.34 | 0.33 | -0.16 | -0.52 |
| 2018 | 0.22 | 0.22 | -0.82 | 0.22 | -0.82 | -0.17 | -0.56 |
| 2019 | 0.02 | 0.41 | -0.62 | 0.41 | -0.62 | 0.02 | -0.40 |
| 2020 | -0.11 | -1.29 | -2.08 | -1.29 | -2.08 | -1.30 | -1.68 |
| 2021 | -0.14 | -0.90 | -1.73 | -0.90 | -1.73 | 0.75 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 39% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.34% against 0.43%).
- Against the market: long side 0.77% a year (Sharpe 0.52), short side -0.35% (Sharpe -0.24; positive = its names lagged the market); long share 184%. Raw: long 8.64%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.24% | 0.27 | 0.29 |
| mid | -6% | -0.02% | -0.03 | 0.31 |
| high | 50% | 0.21% | 0.23 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.119% | 28.1% | 106 |
| ABMD@2004-01-02 | ABMD | 0.072% | 17.0% | 1929 |
| BID@2004-01-02 |  | -0.060% | -14.2% | 1790 |
| NVDA@2004-01-02 | NVDA | -0.054% | -12.8% | 2305 |
| AKS@2004-01-02 | AKS | 0.054% | 12.7% | 799 |
| WDC@2004-01-02 | WDC | 0.053% | 12.5% | 2310 |
| DISH@2004-01-02 | DISH | -0.051% | -12.1% | 2314 |
| W@2014-10-02 | W | -0.050% | -11.7% | 1175 |
| INFA@2004-01-02 |  | 0.049% | 11.4% | 762 |
| PSS@2004-01-02 |  | -0.048% | -11.2% | 188 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00135 | 230.9% | 0.3112% | 7.3% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.00642 | 47.5% | 0.3053% | 7.2% |  |
| 2012-01-11 | URBN@2004-01-02 | URBN | 0.01478 | -18.6% | -0.2754% | -6.5% |  |
| 2012-07-06 | INFA@2004-01-02 | INFA | -0.00882 | -27.6% | 0.2436% | 5.7% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | -0.00979 | 20.9% | -0.2050% | -4.8% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | -0.00449 | 43.1% | -0.1936% | -4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00117 | 151.2% | 0.1767% | 4.2% |  |
| 2012-07-26 | AKAM@2004-01-02 | AKAM | -0.00709 | 24.0% | -0.1703% | -4.0% |  |
| 2012-02-16 | WDC@2004-01-02 | WDC | 0.02810 | 6.0% | 0.1680% | 4.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 130.4% | 0.1652% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.11 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **83,813**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
