# r2_in25_sell_abnormal_breadth__past_w21_large

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 21 from 21 to 756 sessions before that the issuer's Form 4 history covers (at least two) (the firm's norm over every past window, at least two years of them); score -(NS - b) / sqrt(b + 1); W = 21 sessions, traded in the more liquid half only.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.66 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.13 |
| residual Sharpe after momentum and reversal | 0.28 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.33 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 2.66 | 2.76 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.43 |
| Sharpe, gross, best-net half-life | -0.11 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.28** | -0.06 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.24 | 0.28 | -0.06 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.18 | 0.10 | -0.04 | -0.08 | -0.28 | -0.07 | 0.04 | 0.00 | -0.01 | 0.02 | 0.15 | 0.08 | 0.00 | 0.16 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.24 | -1.14% | 1.21% | 9.6% |
| 2 | -0.79 | 0.07 | -1.06% | 0.91% | 7.2% |
| 5 | -0.90 | -0.13 | -1.22% | 0.79% | 6.3% |
| 10 | -0.96 | -0.29 | -1.33% | 0.67% | 5.3% |
| 20 | -0.85 | -0.32 | -1.22% | 0.52% | 4.1% |
| 40 | -0.65 | -0.21 | -0.95% | 0.39% | 3.1% |
| 60 | -0.51 | -0.11 | -0.75% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.10 | 0.08 | 0.09 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.03 | 0.03 | 0.03 | 0.03 | 0.04 | 0.03 | 0.00 | 0.00 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -1.16 | -2.27 | -1.16 | -2.27 | -1.57 | -1.98 |
| 2013 | 0.03 | -0.86 | -2.46 | -0.86 | -2.46 | -0.51 | -1.01 |
| 2014 | -0.00 | -0.60 | -1.94 | -0.60 | -1.94 | -0.54 | -0.96 |
| 2015 | 0.03 | -0.02 | -1.29 | -0.02 | -1.29 | -0.67 | -1.09 |
| 2016 | 0.19 | 1.16 | 0.01 | 1.16 | 0.01 | 1.18 | 0.79 |
| 2017 | 0.19 | 0.72 | -0.66 | 0.72 | -0.66 | -0.05 | -0.58 |
| 2018 | 0.13 | 0.30 | -0.88 | 0.30 | -0.88 | 0.50 | 0.06 |
| 2019 | 0.10 | 0.98 | -0.22 | 0.98 | -0.22 | 0.63 | 0.15 |
| 2020 | 0.23 | 1.81 | 1.01 | 1.81 | 1.01 | 0.17 | -0.19 |
| 2021 | 0.19 | -0.42 | -1.22 | -0.42 | -1.22 | -0.34 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: -7% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.58% against 0.32%).
- Against the market: long side 0.24% a year (Sharpe 0.13), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 76%. Raw: long 8.11%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -10% | -0.03% | -0.04 | 0.31 |
| high | 110% | 0.35% | 0.33 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.065% | -20.2% | 2225 |
| CD@2004-01-02 | CAR | 0.061% | 18.9% | 2220 |
| NVTA@2015-02-12 | NVTA | -0.059% | -18.4% | 699 |
| GME@2004-01-02 | GME | -0.059% | -18.3% | 2249 |
| MOH@2004-01-02 | MOH | 0.054% | 16.9% | 2147 |
| AMBA@2012-10-10 | AMBA | 0.053% | 16.4% | 1374 |
| RUN@2015-08-05 | RUN | -0.052% | -16.0% | 521 |
| MUR@2004-01-02 | MUR | 0.051% | 15.7% | 2517 |
| CCL@2004-01-02 | CCL | -0.050% | -15.6% | 2517 |
| NFX@2004-01-02 |  | 0.050% | 15.5% | 1801 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00221 | 199.7% | -0.4413% | -13.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00119 | 295.4% | -0.3529% | -10.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00212 | 134.8% | -0.2859% | -8.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00166 | 140.1% | -0.2319% | -7.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00209 | 92.7% | -0.1940% | -6.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00198 | 95.2% | -0.1889% | -5.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00266 | 68.6% | -0.1827% | -5.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00147 | 112.2% | -0.1652% | -5.1% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00202 | 73.1% | 0.1473% | 4.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00209 | 67.9% | -0.1420% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.13 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **54,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
