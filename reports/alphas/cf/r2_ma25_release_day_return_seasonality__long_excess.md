# r2_ma25_release_day_return_seasonality__long_excess

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: ``__long`` as an excess: the event mean of the industry-relative return minus its mean over all of the last 1,000 sessions, over the event mean's standard error.

Family MA, catalogue idea MA25; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 10% / 6% |
| rank IC (1 session ahead), mean | 0.0118 |
| IC information ratio, annualised | 2.96 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0118 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.30 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.25.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.91 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.59 | 0.72 |
| residual Sharpe after momentum and reversal | 0.60 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 1.00 |
| rank IC x 100 | 1.18 | 1.74 |
| IC t-stat | 1.30 | 1.42 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.98 |
| Sharpe, gross, best-net half-life | 0.06 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | 0.22 |
| best-net half-life | 60 | 5 |
| style R² | 0.17 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.60** | -0.02 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.59 | 0.60 | -0.02 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | 0.25 | 0.07 | 0.05 | 0.00 | 0.14 | 0.18 | 0.07 | -0.11 | 0.04 | 0.01 | -0.10 | -0.08 | 0.03 | 0.17 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.30 | 0.59 | -2.57% | 3.18% | 25.2% |
| 2 | -1.43 | 0.14 | -2.51% | 2.62% | 20.8% |
| 5 | -0.66 | 0.57 | -1.26% | 2.13% | 16.9% |
| 10 | -0.77 | -0.35 | -1.32% | 0.47% | 3.7% |
| 20 | -0.67 | -0.28 | -1.11% | 0.39% | 3.1% |
| 40 | -0.52 | -0.14 | -0.83% | 0.36% | 2.8% |
| 60 | -0.32 | 0.06 | -0.50% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.18 | -0.26 | -0.58 | -0.88 | 0.65 | 0.11 | 0.78 | 1.15 | -0.02 | 0.12 | -0.92 | 0.26 | 0.42 | -1.35 | 0.41 | 0.16 | 0.96 | -1.22 | -0.47 | 0.95 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.05 | 0.69 | -2.57 | 0.69 | -2.57 | 0.11 | -0.25 |
| 2023 | 1.31 | 0.52 | -2.11 | 0.52 | -2.11 | 0.01 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -44% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.67% against 0.64%).
- Against the market: long side 0.54% a year (Sharpe 0.88), short side 0.09% (Sharpe 0.17; positive = its names lagged the market); long share 85%. Raw: long 4.93%, short -4.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.16% | 0.32 | 0.04 |
| mid | 8% | 0.05% | 0.11 | 0.04 |
| high | 67% | 0.43% | 1.05 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPTX@2019-04-17 | TPTX | -0.059% | -9.2% | 21 |
| TWOU@2014-03-28 | TWOU | -0.045% | -7.1% | 45 |
| CDLX@2018-02-09 | CDLX | 0.043% | 6.8% | 37 |
| ROG@2004-01-02 | ROG | -0.037% | -5.8% | 64 |
| CENX@2004-01-02 | CENX | 0.037% | 5.7% | 61 |
| TPL@2004-01-02 | TPL | 0.036% | 5.6% | 64 |
| BLI@2004-01-02 | BIG | 0.033% | 5.2% | 59 |
| FTI@2004-01-02 | FTI | 0.032% | 5.0% | 64 |
| CLB@2004-01-02 | CLB | 0.031% | 4.9% | 64 |
| GRPN@2011-11-04 | GRPN | -0.031% | -4.9% | 48 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00090 | 118.4% | -0.1062% | -8.4% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | 0.00161 | -44.3% | -0.0713% | -5.6% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00112 | 58.8% | 0.0661% | 5.2% |  |
| 2022-11-02 | TUP@2004-01-02 | TUP | -0.00157 | -41.7% | 0.0654% | 5.1% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00092 | 63.4% | 0.0585% | 4.6% |  |
| 2022-11-10 | EBIX@2004-01-02 | EBIX | 0.00128 | 42.1% | 0.0539% | 4.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00039 | 135.8% | -0.0525% | -4.1% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.00156 | 33.2% | 0.0519% | 4.1% |  |
| 2022-05-04 | PRTS@2007-02-09 | PRTS | -0.00186 | 27.2% | -0.0506% | -4.0% |  |
| 2023-07-26 | FCBP@2004-01-02 | PACW | -0.00179 | 26.9% | -0.0483% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.20 | 1.10 | 1.52 |

## Trials

Trials in this window, every evaluation counted: **3,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
