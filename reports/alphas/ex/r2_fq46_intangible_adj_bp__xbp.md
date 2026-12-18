# r2_fq46_intangible_adj_bp__xbp

Rank of the main score less its fit on the rank of plain book-to-price within industry: what the intangible correction adds.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / 10% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.69 |
| residual Sharpe after momentum and reversal | 1.14 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.58 |
| rank IC x 100 | -0.02 | -0.27 |
| IC t-stat | -0.23 | -2.41 |
| P&L t-stat, gross, unsmoothed | 3.19 | 2.16 |
| Sharpe, gross, best-net half-life | 0.98 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 | 0.41 |
| best-net half-life | 60 | 2 |
| style R² | 0.20 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **1.14** | 0.03 | -0.06 | 0.03 |
| unsmoothed (h0) | 1.05 | 1.14 | 0.03 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.04 | 0.17 | 0.03 | 0.04 | -0.00 | 0.07 | 0.17 | 0.06 | -0.03 | -0.12 | -0.11 | -0.28 | -0.32 | 0.09 | 0.20 | 1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.54 | 1.05 | 0.81% | 0.53% | 4.2% |
| 2 | 0.64 | 1.01 | 0.97% | 0.31% | 2.5% |
| 5 | 0.64 | 0.99 | 0.97% | 0.27% | 2.1% |
| 10 | 0.63 | 0.96 | 0.94% | 0.25% | 2.0% |
| 20 | 0.62 | 0.95 | 0.93% | 0.24% | 1.9% |
| 40 | 0.64 | 0.97 | 0.93% | 0.24% | 1.9% |
| 60 | 0.65 | 0.98 | 0.94% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.18 | -0.54 | 0.18 | -0.54 | 0.16 | -0.26 |
| 2013 | -0.25 | 1.34 | 0.58 | 1.34 | 0.58 | 1.88 | 1.42 |
| 2014 | 0.06 | 1.24 | 0.58 | 1.24 | 0.58 | 1.09 | 0.68 |
| 2015 | -0.30 | 0.87 | 0.18 | 0.87 | 0.18 | 0.48 | 0.05 |
| 2016 | 0.08 | 0.50 | -0.04 | 0.50 | -0.04 | 0.33 | -0.02 |
| 2017 | -0.07 | 0.79 | 0.24 | 0.79 | 0.24 | 0.69 | 0.34 |
| 2018 | 0.52 | 2.75 | 2.18 | 2.75 | 2.18 | 2.72 | 2.37 |
| 2019 | -0.53 | -0.70 | -1.25 | -0.70 | -1.25 | -0.76 | -1.13 |
| 2020 | 0.16 | 1.51 | 1.17 | 1.51 | 1.17 | 1.22 | 0.98 |
| 2021 | 0.39 | 2.01 | 1.52 | 2.01 | 1.52 | 2.11 | 1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.47% against 1.60%).
- Against the market: long side 1.31% a year (Sharpe 1.45), short side 0.29% (Sharpe 0.26; positive = its names lagged the market); long share 82%. Raw: long 9.19%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.94% | 0.96 | 0.33 |
| mid | 3% | 0.05% | 0.05 | 0.34 |
| high | 38% | 0.61% | 0.90 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.058% | 3.6% | 2517 |
| AVII@2004-01-02 | SRPT | 0.056% | 3.5% | 2327 |
| BOOT@2014-10-30 | BOOT | -0.043% | -2.7% | 1471 |
| SGMS@2004-01-02 | SGMS | -0.041% | -2.6% | 2517 |
| URI@2004-01-02 | URI | -0.038% | -2.4% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.037% | 2.3% | 2516 |
| RCAP@2013-06-05 | RCAP | 0.037% | 2.3% | 252 |
| STX@2004-01-02 | STX | 0.033% | 2.1% | 2517 |
| MSFT@2004-01-02 | MSFT | 0.033% | 2.1% | 2517 |
| RLGY@2012-10-11 | RLGY | 0.033% | 2.1% | 1722 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1929% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00096 | 199.7% | 0.1920% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00099 | 193.5% | 0.1908% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00109 | 171.6% | 0.1871% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1752% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00094 | 170.8% | 0.1601% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00056 | 281.1% | -0.1574% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00086 | 168.1% | 0.1449% | 0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00166 | -87.3% | 0.1447% | 0.9% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00094 | 145.0% | -0.1363% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.05 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **48,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
