# r2_fc32_cash_confirmation__vs

The main sized by inverse volatility.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.12 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -458% / 11% / 44% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 6.15 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0061 / 6.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | 0.06 |
| residual Sharpe after momentum and reversal | -0.12 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.10 |
| rank IC x 100 | 0.49 | 0.57 |
| IC t-stat | 6.15 | 5.98 |
| P&L t-stat, gross, unsmoothed | 0.57 | 0.20 |
| Sharpe, gross, best-net half-life | 0.15 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.32 |
| best-net half-life | 60 | 40 |
| style R² | 0.49 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.18 | **-0.12** | 0.23 | 0.01 | 0.46 |
| unsmoothed (h0) | 0.18 | -0.12 | 0.23 | 0.01 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.19 | -0.04 | 0.05 | -0.02 | -0.06 | 0.59 | -0.02 | 0.22 | 0.20 | -0.22 | -0.25 | 0.02 | -0.13 | 0.31 | 0.49 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.18 | -1.03% | 1.06% | 8.4% |
| 2 | -0.53 | 0.11 | -0.81% | 0.73% | 5.8% |
| 5 | -0.46 | 0.07 | -0.72% | 0.58% | 4.6% |
| 10 | -0.40 | 0.07 | -0.62% | 0.49% | 3.9% |
| 20 | -0.32 | 0.11 | -0.50% | 0.43% | 3.4% |
| 40 | -0.26 | 0.14 | -0.42% | 0.39% | 3.1% |
| 60 | -0.23 | 0.15 | -0.38% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.45 | 0.42 | 0.42 | 0.40 | 0.38 | 0.36 | 0.36 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.33 | 0.34 | 0.34 | 0.33 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 0.64 | -0.32 | 0.64 | -0.32 | 1.06 | 0.64 |
| 2013 | 0.29 | -1.02 | -2.47 | -1.02 | -2.47 | -0.70 | -1.29 |
| 2014 | 0.62 | 0.72 | -0.86 | 0.72 | -0.86 | 1.26 | 0.55 |
| 2015 | 1.20 | 1.95 | 0.99 | 1.95 | 0.99 | 1.42 | 1.01 |
| 2016 | 0.50 | 0.00 | -1.00 | 0.00 | -1.00 | -1.21 | -1.59 |
| 2017 | 1.01 | 1.55 | 0.37 | 1.55 | 0.37 | 0.52 | 0.04 |
| 2018 | 0.14 | -0.58 | -1.73 | -0.58 | -1.73 | 0.23 | -0.23 |
| 2019 | -0.25 | -1.78 | -2.88 | -1.78 | -2.88 | -2.23 | -2.73 |
| 2020 | 0.09 | -0.88 | -1.31 | -0.88 | -1.31 | -0.65 | -0.89 |
| 2021 | 0.80 | 2.22 | 1.39 | 2.22 | 1.39 | 2.25 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.18

- Top 1% of name-days: -458% of the gross P&L (11% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.31% against 0.28%).
- Against the market: long side 0.53% a year (Sharpe 0.30), short side -0.27% (Sharpe -0.18; positive = its names lagged the market); long share 201%. Raw: long 8.40%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.11% | 0.16 | 0.27 |
| mid | 19% | 0.05% | 0.07 | 0.31 |
| high | 43% | 0.12% | 0.13 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.042% | 15.1% | 2284 |
| CRM@2004-06-23 | CRM | -0.035% | -12.6% | 2348 |
| NFLX@2004-01-02 | NFLX | 0.034% | 12.2% | 2321 |
| GPS@2004-01-02 | GPS | -0.032% | -11.5% | 2332 |
| LLY@2004-01-02 | LLY | -0.030% | -10.6% | 2221 |
| AAPL@2004-01-02 | AAPL | 0.030% | 10.6% | 2391 |
| HPQ@2004-01-02 | HPQ | 0.030% | 10.6% | 2334 |
| MTD@2004-01-02 | MTD | 0.029% | 10.3% | 2230 |
| HD@2004-01-02 | HD | 0.028% | 10.1% | 2228 |
| IDXX@2004-01-02 | IDXX | 0.027% | 9.5% | 2170 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.00828 | 18.5% | -0.1535% | -5.5% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00791 | 18.8% | -0.1486% | -5.3% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | -0.01350 | 10.6% | -0.1437% | -5.1% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.00283 | 44.0% | -0.1242% | -4.4% |  |
| 2012-01-11 | URBN@2004-01-02 | URBN | -0.00634 | -18.6% | 0.1182% | 4.2% |  |
| 2012-02-23 | DDS@2004-01-02 | DDS | 0.01091 | 10.8% | 0.1177% | 4.2% |  |
| 2012-02-03 | GILD@2004-01-02 | GILD | 0.01030 | 10.9% | 0.1125% | 4.0% |  |
| 2012-01-03 | WMB@2004-01-02 | WMB | 0.00588 | -18.8% | -0.1104% | -4.0% |  |
| 2012-02-23 | HPQ@2004-01-02 | HPQ | -0.01600 | -6.5% | 0.1045% | 3.7% |  |
| 2012-06-07 | MW@2004-01-02 | MW | 0.00521 | -18.9% | -0.0984% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.43 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **77,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
