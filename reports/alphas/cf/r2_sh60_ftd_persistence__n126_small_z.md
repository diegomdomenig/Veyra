# r2_sh60_ftd_persistence__n126_small_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.25** |
| Sharpe, gross, unsmoothed | 2.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.23 / 2.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.28 / 2.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 23% / 42% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 53% |
| event IC (scored names only), mean / t-stat | 0.0038 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 2.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.95 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.95 |
| Sharpe, net, traded one session later | 1.66 |
| Sharpe, net of the cost model ($100M) | 0.57 |
| annual return, net of 5 bps | 8.97% |
| daily turnover | 8.6% |
| cost-model cost a year | 7.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 10.24% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.25 | 1.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.25 | 1.57 |
| residual Sharpe after momentum and reversal | 2.23 | 2.14 |
| Sharpe, gross, returns clipped at ±30% | 2.28 | 1.60 |
| rank IC x 100 | -0.04 | 0.45 |
| IC t-stat | -0.14 | 1.65 |
| P&L t-stat, gross, unsmoothed | 3.47 | 2.50 |
| Sharpe, gross, best-net half-life | 2.25 | 1.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.95 | 1.43 |
| best-net half-life | 0 | 0 |
| style R² | 0.41 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.25 | **2.23** | 0.08 | 0.00 | 0.01 |
| unsmoothed (h0) | 2.25 | 2.23 | 0.08 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.27 | -0.29 | -0.13 | 0.02 | -0.48 | 0.05 | -0.06 | -0.06 | 0.31 | -0.00 | 0.26 | 0.42 | 0.28 | -0.15 | 0.41 | 2.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.95 | 2.25 | 8.97% | 1.08% | 8.6% |
| 2 | 1.74 | 1.98 | 7.96% | 0.85% | 6.8% |
| 5 | 1.66 | 1.88 | 7.53% | 0.71% | 5.7% |
| 10 | 1.66 | 1.86 | 7.49% | 0.61% | 4.8% |
| 20 | 1.67 | 1.85 | 7.51% | 0.53% | 4.2% |
| 40 | 1.68 | 1.85 | 7.57% | 0.50% | 3.9% |
| 60 | 1.70 | 1.87 | 7.63% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.00 | -0.02 | -0.09 | -0.07 | -0.04 | -0.03 | 0.01 | 0.01 | -0.06 | 0.01 | 0.05 | 0.06 | 0.06 | 0.01 | 0.03 | -0.01 | 0.01 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.40 | 2.21 | 1.93 | 2.21 | 1.93 | 2.21 | 1.93 |
| 2023 | 0.33 | 2.30 | 1.99 | 2.30 | 1.99 | 2.30 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.25

- Top 1% of name-days: 41% of the gross P&L (23% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 2.28 (return a year 10.11% against 10.30%).
- Against the market: long side -0.04% a year (Sharpe -0.01), short side 10.24% (Sharpe 1.70; positive = its names lagged the market); long share -0%. Raw: long 0.87%, short 9.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 7.67% | 1.80 | 0.65 |
| mid | 26% | 2.64% | 0.65 | 0.35 |
| high | -0% | -0.01% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.688% | 6.7% | 377 |
| MOTV@2021-02-01 | FRGE | 0.673% | 6.5% | 63 |
| PSAC@2020-09-02 | FFIE | 0.630% | 6.1% | 19 |
| DMYI@2021-01-04 | IONQ | 0.530% | 5.1% | 213 |
| BTAI@2018-03-08 | BTAI | 0.480% | 4.7% | 419 |
| CUTR@2004-03-31 | CUTR | 0.479% | 4.6% | 461 |
| AAOI@2013-09-26 | AAOI | -0.469% | -4.6% | 60 |
| FMCI@2018-09-12 | TTCF | 0.453% | 4.4% | 189 |
| CLII@2020-11-20 | EVGO | 0.435% | 4.2% | 258 |
| CRTX@2019-05-09 | CRTX | 0.427% | 4.1% | 38 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00323 | 259.7% | -0.8382% | -4.1% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.01027 | 66.5% | -0.6828% | -3.3% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00986 | -61.5% | 0.6062% | 3.0% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.01063 | 50.3% | -0.5346% | -2.6% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | -0.01048 | -49.9% | 0.5236% | 2.6% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00934 | -44.3% | 0.4140% | 2.0% |  |
| 2023-08-14 | BTAI@2018-03-08 | BTAI | -0.00979 | -41.5% | 0.4063% | 2.0% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.01044 | -35.0% | 0.3658% | 1.8% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | -0.01044 | -34.8% | 0.3637% | 1.8% |  |
| 2022-02-25 | AERI@2013-10-25 | AERI | -0.01097 | 29.5% | -0.3236% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.02 | -2.20 |

## Trials

Trials in this window, every evaluation counted: **5,342**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
