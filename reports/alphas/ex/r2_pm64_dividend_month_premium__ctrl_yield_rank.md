# r2_pm64_dividend_month_premium__ctrl_yield_rank

Control: annualised dividend yield rank within the regular payers.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.36** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.11 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.39 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 12% / 66% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.50 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.17 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / -0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.36 | -0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.36 | -0.08 |
| residual Sharpe after momentum and reversal | -0.11 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.39 | -0.11 |
| rank IC x 100 | -0.12 | -0.08 |
| IC t-stat | -1.50 | -0.91 |
| P&L t-stat, gross, unsmoothed | -1.17 | -0.27 |
| Sharpe, gross, best-net half-life | -0.38 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.27 |
| best-net half-life | 2 | 0 |
| style R² | 0.67 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.36 | **-0.11** | -0.32 | -0.02 | 0.46 |
| unsmoothed (h0) | -0.36 | -0.11 | -0.32 | -0.02 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.19 | -0.17 | -0.06 | 0.06 | 0.11 | -0.61 | 0.07 | -0.43 | -0.10 | 0.61 | 0.36 | 0.26 | 0.29 | -0.31 | 0.67 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.36 | -1.34% | 0.32% | 2.5% |
| 2 | -0.62 | -0.38 | -1.33% | 0.26% | 2.1% |
| 5 | -0.64 | -0.40 | -1.37% | 0.25% | 2.0% |
| 10 | -0.66 | -0.44 | -1.41% | 0.23% | 1.9% |
| 20 | -0.71 | -0.48 | -1.49% | 0.23% | 1.8% |
| 40 | -0.77 | -0.54 | -1.57% | 0.22% | 1.7% |
| 60 | -0.81 | -0.57 | -1.62% | 0.22% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.13 | -0.12 | -0.13 | -0.13 | -0.14 | -0.13 | -0.13 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 | -0.15 | -0.15 | -0.14 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.18 | -0.55 | -0.18 | -0.55 | -0.15 | -0.47 |
| 2013 | 0.07 | 1.19 | 0.75 | 1.19 | 0.75 | 1.19 | 0.80 |
| 2014 | 0.30 | -0.23 | -0.62 | -0.23 | -0.62 | -0.20 | -0.55 |
| 2015 | -0.54 | -1.98 | -2.27 | -1.98 | -2.27 | -1.99 | -2.24 |
| 2016 | 0.17 | 0.36 | 0.09 | 0.36 | 0.09 | 0.35 | 0.10 |
| 2017 | -0.39 | -1.26 | -1.57 | -1.26 | -1.57 | -1.33 | -1.61 |
| 2018 | 0.06 | 0.42 | 0.13 | 0.42 | 0.13 | 0.44 | 0.17 |
| 2019 | -0.37 | -0.75 | -0.98 | -0.75 | -0.98 | -0.80 | -1.00 |
| 2020 | -0.55 | -0.60 | -0.80 | -0.60 | -0.80 | -0.69 | -0.87 |
| 2021 | -0.14 | 0.00 | -0.23 | 0.00 | -0.23 | 0.01 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.36

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.83% against -0.77%).
- Against the market: long side -0.27% a year (Sharpe -0.10), short side -0.51% (Sharpe -0.27; positive = its names lagged the market); long share 35%. Raw: long 7.60%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | -0.48% | -0.52 | 0.31 |
| mid | 73% | -0.56% | -0.60 | 0.30 |
| high | -35% | 0.27% | 0.21 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMI@2004-01-02 | OMI | -0.080% | 10.4% | 2367 |
| NVDA@2004-01-02 | NVDA | -0.068% | 8.8% | 2170 |
| COKE@2004-01-02 | COKE | -0.068% | 8.8% | 2517 |
| MDC@2004-01-02 | MDC | 0.066% | -8.6% | 2354 |
| MKTX@2004-11-05 | MKTX | -0.064% | 8.3% | 2517 |
| ELY@2004-01-02 | ELY | -0.064% | 8.3% | 2335 |
| WCN@2004-01-02 | WCN | -0.064% | 8.2% | 2517 |
| FCNCA@2004-01-02 | FCNCA | -0.059% | 7.7% | 2517 |
| TCK@2006-06-29 | TECK | -0.056% | 7.2% | 2370 |
| TUP@2004-01-02 | TUP | -0.056% | 7.2% | 2064 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00305 | 62.4% | 0.1902% | -2.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00232 | 81.4% | -0.1889% | 2.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00252 | -59.5% | -0.1501% | 1.9% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00295 | -49.1% | -0.1449% | 1.9% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00196 | 73.1% | 0.1433% | -1.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00231 | -61.3% | 0.1412% | -1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00163 | 83.0% | 0.1351% | -1.8% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | 0.00271 | 46.9% | 0.1272% | -1.6% |  |
| 2020-02-25 | TUP@2004-01-02 | TUP | 0.00277 | -45.6% | -0.1262% | 1.6% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00219 | 57.4% | 0.1260% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.25 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **58,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
