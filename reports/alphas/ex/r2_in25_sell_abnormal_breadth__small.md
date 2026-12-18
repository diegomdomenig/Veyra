# r2_in25_sell_abnormal_breadth__small

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 63 sessions, traded in the less liquid half only.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.46 / 1.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.45 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.27 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 0.99 |
| residual Sharpe after momentum and reversal | 1.46 | 1.30 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.90 |
| rank IC x 100 | 0.14 | 0.11 |
| IC t-stat | 2.45 | 1.86 |
| P&L t-stat, gross, unsmoothed | 3.27 | 3.18 |
| Sharpe, gross, best-net half-life | 0.90 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.40 |
| best-net half-life | 5 | 5 |
| style R² | 0.30 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.46** | -0.19 | 0.01 | 0.29 |
| unsmoothed (h0) | 1.04 | 1.46 | -0.19 | 0.01 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.16 | 0.03 | 0.02 | -0.01 | -0.51 | -0.02 | -0.20 | -0.08 | 0.21 | 0.25 | 0.23 | 0.18 | -0.18 | 0.30 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 1.04 | 0.41% | 1.01% | 8.0% |
| 2 | 0.39 | 0.96 | 0.63% | 0.68% | 5.4% |
| 5 | 0.40 | 0.90 | 0.67% | 0.57% | 4.5% |
| 10 | 0.33 | 0.77 | 0.57% | 0.50% | 4.0% |
| 20 | 0.20 | 0.59 | 0.36% | 0.44% | 3.5% |
| 40 | 0.09 | 0.42 | 0.16% | 0.38% | 3.0% |
| 60 | 0.01 | 0.33 | 0.02% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.11 | 0.10 | 0.10 | 0.11 | 0.12 | 0.12 | 0.11 | 0.12 | 0.11 | 0.11 | 0.12 | 0.10 | 0.11 | 0.10 | 0.11 | 0.10 | 0.11 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.97 | 0.04 | 0.97 | 0.04 | 0.90 | 0.31 |
| 2013 | 0.22 | 1.58 | 0.56 | 1.58 | 0.56 | 1.34 | 0.72 |
| 2014 | 0.28 | 0.98 | -0.06 | 0.98 | -0.06 | 0.77 | 0.11 |
| 2015 | 0.10 | 0.21 | -0.47 | 0.21 | -0.47 | 0.18 | -0.25 |
| 2016 | 0.26 | 3.65 | 2.83 | 3.65 | 2.83 | 3.39 | 2.88 |
| 2017 | 0.17 | 1.11 | 0.28 | 1.11 | 0.28 | 0.57 | 0.06 |
| 2018 | -0.07 | 0.01 | -0.82 | 0.01 | -0.82 | 0.35 | -0.17 |
| 2019 | 0.50 | 2.79 | 1.95 | 2.79 | 1.95 | 2.19 | 1.65 |
| 2020 | -0.23 | -0.83 | -1.36 | -0.83 | -1.36 | -0.78 | -1.12 |
| 2021 | 0.10 | 1.69 | 0.83 | 1.69 | 0.83 | 1.76 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.48% against 1.66%).
- Against the market: long side 1.31% a year (Sharpe 0.59), short side 0.37% (Sharpe 0.18; positive = its names lagged the market); long share 78%. Raw: long 9.18%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 1.23% | 0.98 | 0.66 |
| mid | 26% | 0.43% | 0.43 | 0.34 |
| high | -0% | -0.00% | -0.43 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OIS@2004-01-02 | OIS | 0.064% | 3.8% | 945 |
| AIR@2004-01-02 | AIR | 0.051% | 3.0% | 2517 |
| PRI@2010-04-01 | PRI | 0.047% | 2.8% | 2173 |
| MED@2004-01-02 | MED | 0.046% | 2.8% | 2059 |
| FMI@2013-09-25 | FMI | -0.045% | -2.7% | 626 |
| LRW@2004-01-02 | TBI | 0.044% | 2.7% | 2517 |
| MTSI@2012-03-15 | MTSI | 0.044% | 2.7% | 1457 |
| CORE@2005-12-02 |  | 0.044% | 2.7% | 2454 |
| RTRX@2014-01-10 | TVTX | -0.043% | -2.6% | 1659 |
| FLGT@2016-09-29 | FLGT | -0.042% | -2.5% | 159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00221 | 124.5% | 0.2750% | 1.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00375 | 65.2% | 0.2445% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00161 | 151.2% | 0.2427% | 1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00197 | 120.1% | 0.2362% | 1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00247 | 92.6% | -0.2286% | -1.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00349 | 60.8% | 0.2126% | 1.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00258 | -81.4% | -0.2099% | -1.3% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00177 | 114.4% | 0.2029% | 1.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00218 | 92.8% | 0.2020% | 1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00172 | 106.0% | 0.1823% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.01 | -3.02 |

## Trials

Trials in this window, every evaluation counted: **52,838**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
