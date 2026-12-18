# r2_ma25_release_day_return_seasonality__long

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the return minus its leave-one-out SIC2 mean (no fitted residual) over all events of the kind within 1,000 sessions (at least 20; about 47 monthly events, 31 FOMC meetings), t-statistic.

Family MA, catalogue idea MA25; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 10% / 6% |
| rank IC (1 session ahead), mean | 0.0138 |
| IC information ratio, annualised | 3.45 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0139 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.33 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.22.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.80 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.65 | 0.72 |
| residual Sharpe after momentum and reversal | 0.64 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.87 |
| rank IC x 100 | 1.38 | 1.84 |
| IC t-stat | 1.52 | 1.49 |
| P&L t-stat, gross, unsmoothed | 0.94 | 0.98 |
| Sharpe, gross, best-net half-life | -0.27 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | 0.09 |
| best-net half-life | 60 | 5 |
| style R² | 0.39 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.64** | -0.00 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.65 | 0.64 | -0.00 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.05 | 0.32 | 0.15 | 0.07 | -0.01 | 0.17 | 0.14 | 0.35 | -0.18 | -0.21 | -0.33 | -0.23 | -0.36 | 0.15 | 0.39 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.33 | 0.65 | -2.53% | 3.18% | 25.2% |
| 2 | -1.46 | 0.06 | -2.63% | 2.61% | 20.7% |
| 5 | -0.62 | 0.52 | -1.27% | 2.11% | 16.8% |
| 10 | -1.04 | -0.67 | -2.01% | 0.47% | 3.7% |
| 20 | -0.95 | -0.60 | -1.75% | 0.39% | 3.1% |
| 40 | -0.77 | -0.44 | -1.40% | 0.36% | 2.8% |
| 60 | -0.60 | -0.27 | -1.08% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.38 | -0.50 | -0.43 | -0.73 | 0.94 | -0.05 | 0.98 | 1.17 | -0.04 | 0.11 | -0.85 | 0.51 | 0.48 | -1.46 | 0.41 | 0.34 | 1.07 | -1.09 | -0.36 | 1.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.23 | 0.78 | -2.68 | 0.78 | -2.68 | -0.75 | -1.06 |
| 2023 | 1.53 | 0.56 | -2.10 | 0.56 | -2.10 | 0.35 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -64% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.70% against 0.68%).
- Against the market: long side 0.55% a year (Sharpe 0.94), short side 0.12% (Sharpe 0.24; positive = its names lagged the market); long share 82%. Raw: long 4.94%, short -4.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.14% | 0.28 | 0.04 |
| mid | 14% | 0.10% | 0.21 | 0.04 |
| high | 66% | 0.45% | 1.16 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPTX@2019-04-17 | TPTX | -0.063% | -9.2% | 21 |
| CDLX@2018-02-09 | CDLX | 0.044% | 6.5% | 37 |
| ROG@2004-01-02 | ROG | -0.038% | -5.6% | 64 |
| TWOU@2014-03-28 | TWOU | -0.038% | -5.6% | 45 |
| TPL@2004-01-02 | TPL | 0.036% | 5.3% | 64 |
| CENX@2004-01-02 | CENX | 0.036% | 5.2% | 61 |
| AEHR@2004-01-02 | AEHR | 0.032% | 4.8% | 64 |
| YETI@2018-10-25 | YETI | 0.032% | 4.8% | 64 |
| BLI@2004-01-02 | BIG | 0.032% | 4.7% | 59 |
| GRPN@2011-11-04 | GRPN | -0.032% | -4.7% | 48 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00097 | 118.4% | -0.1149% | -8.5% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | 0.00167 | -44.3% | -0.0742% | -5.5% |  |
| 2022-11-02 | TUP@2004-01-02 | TUP | -0.00157 | -41.7% | 0.0653% | 4.8% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00105 | 58.8% | 0.0619% | 4.6% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00087 | 63.4% | 0.0552% | 4.1% |  |
| 2022-11-10 | EBIX@2004-01-02 | EBIX | 0.00119 | 42.1% | 0.0503% | 3.7% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.00150 | 33.2% | 0.0500% | 3.7% |  |
| 2022-05-04 | PRTS@2007-02-09 | PRTS | -0.00182 | 27.2% | -0.0496% | -3.7% |  |
| 2023-07-26 | FCBP@2004-01-02 | PACW | -0.00183 | 26.9% | -0.0491% | -3.6% |  |
| 2022-11-04 | INCR@2014-11-07 | SYNH | -0.00090 | -46.2% | 0.0416% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.24 | 1.35 | 1.84 |

## Trials

Trials in this window, every evaluation counted: **3,984**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
