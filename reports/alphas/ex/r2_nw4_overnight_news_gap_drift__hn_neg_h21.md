# r2_nw4_overnight_news_gap_drift__hn_neg_h21

Within every name with a focused hard OVN article (not earnings), any gap: min(g[t], 0) held 21 sessions, gated (the bad-gap names against the other news names).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 19% / 13% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.58 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.55% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.41 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.30 |
| residual Sharpe after momentum and reversal | 0.34 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.37 |
| rank IC x 100 | -0.10 | -0.08 |
| IC t-stat | -1.58 | -1.29 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.97 |
| Sharpe, gross, best-net half-life | 0.26 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.34** | 0.02 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.29 | 0.34 | 0.02 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.02 | 0.12 | -0.02 | 0.02 | 0.06 | 0.22 | -0.03 | 0.09 | -0.09 | -0.09 | -0.06 | -0.07 | -0.04 | 0.08 | 0.07 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.29 | -1.91% | 2.61% | 20.7% |
| 2 | -0.38 | 0.29 | -1.13% | 1.74% | 13.8% |
| 5 | -0.39 | 0.20 | -1.05% | 1.36% | 10.8% |
| 10 | -0.43 | 0.10 | -1.04% | 1.04% | 8.2% |
| 20 | -0.34 | 0.11 | -0.74% | 0.74% | 5.9% |
| 40 | -0.17 | 0.23 | -0.34% | 0.54% | 4.3% |
| 60 | -0.11 | 0.26 | -0.22% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.11 | -0.09 | -0.09 | -0.10 | -0.09 | -0.08 | -0.05 | -0.07 | -0.07 | -0.06 | -0.09 | -0.04 | 0.01 | -0.01 | -0.01 | 0.03 | 0.01 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.76 | -0.54 | 0.76 | -0.54 | -0.15 | -0.65 |
| 2013 | 0.13 | 3.22 | 2.23 | 3.22 | 2.23 | 2.39 | 1.95 |
| 2014 | -0.32 | -1.16 | -2.32 | -1.16 | -2.32 | -0.20 | -0.51 |
| 2015 | 0.17 | -0.09 | -1.03 | -0.09 | -1.03 | 0.45 | 0.05 |
| 2016 | -0.46 | -1.47 | -2.27 | -1.47 | -2.27 | -0.91 | -1.33 |
| 2017 | -0.04 | 0.13 | -0.82 | 0.13 | -0.82 | 0.87 | 0.45 |
| 2018 | -0.06 | 0.16 | -0.72 | 0.16 | -0.72 | 0.18 | -0.21 |
| 2019 | -0.15 | -0.12 | -0.99 | -0.12 | -0.99 | 0.11 | -0.29 |
| 2020 | -0.01 | 1.47 | 0.86 | 1.47 | 0.86 | -0.15 | -0.45 |
| 2021 | -0.38 | -0.10 | -0.90 | -0.10 | -0.90 | 0.54 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: -72% of the gross P&L (19% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.50% against 0.96%).
- Against the market: long side -1.03% a year (Sharpe -0.42), short side 1.99% (Sharpe 0.57; positive = its names lagged the market); long share -106%. Raw: long 6.84%, short -5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 125% | 1.20% | 0.58 | 0.27 |
| mid | 36% | 0.35% | 0.16 | 0.33 |
| high | -61% | -0.59% | -0.32 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MCRB@2015-06-26 | MCRB | 0.190% | 19.8% | 292 |
| ARIA@2004-01-02 |  | 0.171% | 17.9% | 948 |
| XENT@2014-07-24 | XENT | -0.126% | -13.2% | 524 |
| OSTK@2004-01-02 | OSTK | 0.124% | 12.9% | 694 |
| KOS@2011-05-11 | KOS | 0.124% | 12.9% | 347 |
| AL@2011-04-19 | AL | -0.123% | -12.9% | 883 |
| RLYP@2013-11-15 |  | -0.123% | -12.8% | 223 |
| LTD@2004-01-02 |  | 0.122% | 12.8% | 1118 |
| GBT@2015-08-12 | GBT | -0.118% | -12.4% | 430 |
| ALNY@2004-05-28 | ALNY | -0.113% | -11.8% | 1698 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.01602 | -61.8% | 0.9907% | 10.4% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01597 | 51.7% | -0.8258% | -8.6% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01632 | 45.9% | -0.7493% | -7.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00260 | 281.1% | 0.7302% | 7.6% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01262 | -54.2% | 0.6837% | 7.1% |  |
| 2021-06-28 | CVM@2004-01-02 | CVM | -0.01375 | -45.4% | 0.6246% | 6.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00833 | 73.9% | -0.6150% | -6.4% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.01073 | 56.9% | -0.6103% | -6.4% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01479 | -40.7% | 0.6013% | 6.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01327 | -44.4% | 0.5896% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.16 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **45,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
