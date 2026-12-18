# r2_in25_sell_abnormal_breadth__past_w21_small

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 21 from 21 to 756 sessions before that the issuer's Form 4 history covers (at least two) (the firm's norm over every past window, at least two years of them); score -(NS - b) / sqrt(b + 1); W = 21 sessions, traded in the less liquid half only.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.37 / 1.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.23 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 11% / 24% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.87 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.23 | 1.15 |
| residual Sharpe after momentum and reversal | 1.37 | 1.24 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 1.18 |
| rank IC x 100 | 0.21 | 0.25 |
| IC t-stat | 4.11 | 4.66 |
| P&L t-stat, gross, unsmoothed | 3.87 | 3.70 |
| Sharpe, gross, best-net half-life | 0.75 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.16 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.23 | **1.37** | -0.09 | 0.01 | 0.07 |
| unsmoothed (h0) | 1.23 | 1.37 | -0.09 | 0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | -0.20 | 0.05 | 0.04 | -0.12 | -0.30 | 0.09 | -0.05 | -0.01 | 0.12 | 0.16 | 0.24 | 0.11 | -0.15 | 0.16 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 1.23 | 0.39% | 1.18% | 9.3% |
| 2 | 0.22 | 0.98 | 0.33% | 0.88% | 7.0% |
| 5 | 0.21 | 0.87 | 0.32% | 0.77% | 6.1% |
| 10 | 0.26 | 0.83 | 0.42% | 0.65% | 5.2% |
| 20 | 0.29 | 0.75 | 0.49% | 0.51% | 4.1% |
| 40 | 0.24 | 0.62 | 0.41% | 0.40% | 3.2% |
| 60 | 0.18 | 0.53 | 0.30% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.17 | 0.14 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.13 | 0.12 | 0.10 | 0.10 | 0.10 | 0.09 | 0.11 | 0.12 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.75 | -0.31 | 0.75 | -0.31 | 0.28 | -0.23 |
| 2013 | -0.04 | -1.52 | -2.94 | -1.52 | -2.94 | -1.22 | -1.83 |
| 2014 | 0.45 | 1.73 | 0.53 | 1.73 | 0.53 | 1.67 | 1.12 |
| 2015 | 0.32 | 1.23 | 0.29 | 1.23 | 0.29 | 0.44 | 0.01 |
| 2016 | 0.30 | 2.86 | 1.87 | 2.86 | 1.87 | 3.03 | 2.59 |
| 2017 | 0.15 | 2.16 | 0.97 | 2.16 | 0.97 | 0.60 | 0.06 |
| 2018 | 0.19 | 1.21 | 0.29 | 1.21 | 0.29 | 1.26 | 0.81 |
| 2019 | 0.40 | 1.73 | 0.83 | 1.73 | 0.83 | 0.86 | 0.42 |
| 2020 | 0.10 | 0.42 | -0.21 | 0.42 | -0.21 | -0.52 | -0.84 |
| 2021 | 0.17 | 1.87 | 0.86 | 1.87 | 0.86 | 1.52 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.23

- Top 1% of name-days: 22% of the gross P&L (11% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 1.77% against 1.81%).
- Against the market: long side 1.01% a year (Sharpe 0.46), short side 0.80% (Sharpe 0.42; positive = its names lagged the market); long share 56%. Raw: long 8.88%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.16% | 0.95 | 0.66 |
| mid | 36% | 0.65% | 0.73 | 0.34 |
| high | 0% | 0.00% | 0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRKS@2004-01-02 | BRKS | 0.071% | 3.9% | 2268 |
| GIII@2004-01-02 | GIII | 0.062% | 3.4% | 2375 |
| ROG@2004-01-02 | ROG | 0.056% | 3.1% | 2418 |
| SCSS@2004-01-02 | SNBR | 0.054% | 3.0% | 1707 |
| GPI@2004-01-02 | GPI | 0.053% | 2.9% | 2306 |
| UFPI@2004-01-02 | UFPI | 0.049% | 2.7% | 2517 |
| MED@2004-01-02 | MED | 0.048% | 2.6% | 2059 |
| NKTR@2004-01-02 | NKTR | -0.046% | -2.6% | 1816 |
| USNA@2004-01-02 | USNA | 0.046% | 2.6% | 2517 |
| AEL@2004-01-02 | AEL | 0.046% | 2.5% | 2438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00240 | 114.4% | 0.2749% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 230.9% | -0.2421% | -1.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00347 | 65.2% | 0.2262% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00114 | 168.1% | 0.1910% | 1.1% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00253 | -73.9% | -0.1868% | -1.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00190 | 86.9% | -0.1651% | -0.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00270 | 60.8% | 0.1641% | 0.9% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | 0.00252 | -64.1% | -0.1615% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00100 | 151.2% | 0.1514% | 0.8% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00236 | 62.4% | 0.1471% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.11 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **54,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
