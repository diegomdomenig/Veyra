# r2_an35_pt_breadth__xown_w126

As xown over 126 sessions (breadth window and own return).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.74 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 4.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.60 |
| residual Sharpe after momentum and reversal | 0.33 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.66 |
| rank IC x 100 | 0.30 | 0.44 |
| IC t-stat | 3.74 | 4.46 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.89 |
| Sharpe, gross, best-net half-life | 0.69 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.33** | 0.21 | 0.16 | 0.38 |
| unsmoothed (h0) | 0.71 | 0.33 | 0.21 | 0.16 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.04 | 0.06 | 0.06 | -0.01 | -0.08 | 0.44 | -0.15 | 0.33 | 0.04 | -0.34 | -0.19 | -0.18 | -0.13 | 0.25 | 0.33 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.71 | 0.10% | 0.97% | 7.7% |
| 2 | 0.13 | 0.60 | 0.23% | 0.59% | 4.7% |
| 5 | 0.16 | 0.58 | 0.27% | 0.48% | 3.8% |
| 10 | 0.18 | 0.58 | 0.30% | 0.42% | 3.3% |
| 20 | 0.23 | 0.60 | 0.37% | 0.37% | 2.9% |
| 40 | 0.32 | 0.67 | 0.54% | 0.33% | 2.6% |
| 60 | 0.36 | 0.69 | 0.62% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.28 | 0.28 | 0.28 | 0.28 | 0.29 | 0.29 | 0.29 | 0.27 | 0.28 | 0.29 | 0.29 | 0.30 | 0.30 | 0.31 | 0.31 | 0.30 | 0.28 | 0.27 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.12 | -0.92 | 0.12 | -0.92 | -0.03 | -0.46 |
| 2013 | 0.71 | 1.97 | 0.82 | 1.97 | 0.82 | 0.39 | -0.11 |
| 2014 | 0.41 | 1.40 | 0.42 | 1.40 | 0.42 | 1.85 | 1.37 |
| 2015 | 0.22 | 1.80 | 0.90 | 1.80 | 0.90 | 1.04 | 0.55 |
| 2016 | -0.06 | -0.47 | -1.23 | -0.47 | -1.23 | 0.44 | 0.01 |
| 2017 | -0.59 | 0.04 | -0.64 | 0.04 | -0.64 | 0.91 | 0.51 |
| 2018 | 0.14 | 0.82 | 0.15 | 0.82 | 0.15 | 0.52 | 0.18 |
| 2019 | 0.27 | -0.51 | -1.27 | -0.51 | -1.27 | -0.52 | -0.85 |
| 2020 | 0.68 | 0.74 | 0.28 | 0.74 | 0.28 | 0.97 | 0.72 |
| 2021 | 1.03 | 1.65 | 1.18 | 1.65 | 1.18 | 1.38 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 17% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.32% against 1.31%).
- Against the market: long side 0.67% a year (Sharpe 0.51), short side 0.64% (Sharpe 0.54; positive = its names lagged the market); long share 51%. Raw: long 8.53%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.22% | 0.25 | 0.21 |
| mid | 44% | 0.58% | 0.63 | 0.33 |
| high | 40% | 0.52% | 0.36 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -4.3% | 2276 |
| TRGP@2010-12-07 | TRGP | 0.051% | 3.9% | 2487 |
| ZYNE@2015-08-05 | ZYNE | -0.049% | -3.7% | 632 |
| CWEI@2004-01-02 | CWEI | -0.048% | -3.7% | 1281 |
| NAV@2004-01-02 | NAV | 0.043% | 3.3% | 2344 |
| SQ@2015-11-19 | SQ | 0.043% | 3.2% | 1279 |
| BE@2018-07-25 | BE | -0.042% | -3.2% | 547 |
| AMD@2004-01-02 | AMD | 0.036% | 2.7% | 1532 |
| FOSL@2004-01-02 | FOSL | -0.035% | -2.7% | 1893 |
| SHOP@2015-05-21 | SHOP | 0.033% | 2.5% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00389 | 74.6% | 0.2903% | 2.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00159 | 121.7% | 0.1936% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00134 | 134.8% | -0.1810% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00089 | 199.7% | -0.1776% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00191 | 87.7% | -0.1671% | -1.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00156 | 106.0% | 0.1653% | 1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00059 | 281.1% | 0.1648% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00094 | 170.8% | 0.1613% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00154 | 103.9% | -0.1597% | -1.2% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00441 | -35.5% | 0.1566% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.34 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **92,717**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
