# r2_fs42_bb_price_anchor__ctrl_avg

Control: the anchor replaced by the mean log close of the same valid quarters (same dollar weights): price against its recent average, no buyback price.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 13% / 18% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0025 / -1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.69% / -0.46% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.37 |
| residual Sharpe after momentum and reversal | 0.39 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.36 |
| rank IC x 100 | -0.05 | -0.10 |
| IC t-stat | -0.82 | -1.40 |
| P&L t-stat, gross, unsmoothed | 1.21 | 1.23 |
| Sharpe, gross, best-net half-life | 0.34 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.12 |
| best-net half-life | 2 | 5 |
| style R² | 0.43 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.39** | -0.42 | 0.37 | 0.38 |
| unsmoothed (h0) | 0.40 | 0.39 | -0.42 | 0.37 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.25 | -0.07 | -0.12 | 0.08 | 0.11 | -0.51 | -0.27 | -0.18 | -0.22 | 0.23 | 0.27 | 0.26 | 0.22 | -0.12 | 0.43 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.40 | -0.47% | 1.76% | 14.0% |
| 2 | 0.03 | 0.34 | 0.11% | 0.89% | 7.1% |
| 5 | 0.02 | 0.27 | 0.06% | 0.66% | 5.2% |
| 10 | -0.06 | 0.16 | -0.23% | 0.53% | 4.2% |
| 20 | -0.17 | 0.04 | -0.57% | 0.44% | 3.5% |
| 40 | -0.23 | -0.05 | -0.79% | 0.37% | 3.0% |
| 60 | -0.28 | -0.10 | -0.95% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.07 | -0.10 | -0.10 | -0.11 | -0.10 | -0.09 | -0.11 | -0.12 | -0.13 | -0.13 | -0.15 | -0.12 | -0.12 | -0.12 | -0.14 | -0.14 | -0.15 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.25 | 0.51 | 1.25 | 0.51 | 1.45 | 1.04 |
| 2013 | -0.11 | -0.24 | -1.07 | -0.24 | -1.07 | -0.46 | -0.95 |
| 2014 | -0.08 | -0.57 | -1.32 | -0.57 | -1.32 | -0.69 | -1.13 |
| 2015 | -0.27 | -0.49 | -1.03 | -0.49 | -1.03 | -0.77 | -1.08 |
| 2016 | 0.03 | 0.43 | -0.28 | 0.43 | -0.28 | 0.27 | -0.13 |
| 2017 | -0.08 | 0.44 | -0.26 | 0.44 | -0.26 | 0.54 | 0.14 |
| 2018 | -0.30 | -1.20 | -1.73 | -1.20 | -1.73 | -1.24 | -1.54 |
| 2019 | 0.17 | 1.46 | 0.80 | 1.46 | 0.80 | 1.68 | 1.31 |
| 2020 | 0.07 | 1.32 | 1.02 | 1.32 | 1.02 | 1.24 | 1.05 |
| 2021 | 0.00 | 0.62 | 0.08 | 0.62 | 0.08 | 0.55 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 89% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.48% against 1.54%).
- Against the market: long side 1.95% a year (Sharpe 0.69), short side -0.42% (Sharpe -0.14; positive = its names lagged the market); long share 128%. Raw: long 9.83%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.46% | -0.32 | 0.22 |
| mid | 51% | 0.78% | 0.42 | 0.31 |
| high | 79% | 1.22% | 0.43 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLEX@2004-01-02 | FLEX | 0.232% | 15.1% | 1940 |
| DXC@2017-04-03 | DXC | -0.161% | -10.4% | 513 |
| VRTS@2009-01-02 | VRTS | -0.147% | -9.6% | 1526 |
| EBAY@2004-01-02 | EBAY | 0.135% | 8.8% | 1365 |
| KMRT@2004-01-02 | SHLD | 0.122% | 7.9% | 104 |
| VSI@2009-10-28 | VSI | -0.111% | -7.2% | 400 |
| QDEL@2004-01-02 | QDEL | 0.109% | 7.1% | 670 |
| CDN@2004-01-02 | CDNS | -0.109% | -7.1% | 1630 |
| QCOM@2004-01-02 | QCOM | 0.106% | 6.9% | 1493 |
| CFR@2004-01-02 | CFR | 0.106% | 6.9% | 1405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.01771 | -35.2% | -0.6228% | -4.0% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01178 | 51.9% | 0.6108% | 4.0% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00981 | 55.7% | 0.5459% | 3.5% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01329 | 35.8% | 0.4757% | 3.1% |  |
| 2017-11-21 | SIG@2004-11-16 | SIG | -0.01446 | -30.4% | 0.4396% | 2.9% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | 0.01859 | 23.2% | 0.4321% | 2.8% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00686 | 59.8% | 0.4102% | 2.7% |  |
| 2020-03-19 | MTG@2004-01-02 | MTG | 0.01536 | 25.2% | 0.3873% | 2.5% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | 0.01137 | 33.9% | 0.3860% | 2.5% |  |
| 2020-03-16 | PII@2004-01-02 | PII | -0.01960 | -19.5% | 0.3830% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.08 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **56,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
