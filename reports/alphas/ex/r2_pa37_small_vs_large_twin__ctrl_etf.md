# r2_pa37_small_vs_large_twin__ctrl_etf

Control: PA37 with PA1's replica, OLS on SPY and the stock's best-fit sector or industry ETF over the same 252 sessions.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.02 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 107% / 12% / 0% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.19 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.96 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 13.8% |
| cost-model cost a year | 6.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.15% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.66 |
| residual Sharpe after momentum and reversal | -0.02 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.72 |
| rank IC x 100 | -0.18 | -0.20 |
| IC t-stat | -1.33 | -1.38 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.56 |
| Sharpe, gross, best-net half-life | 0.41 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **-0.02** | -0.01 | 0.63 | 0.74 |
| unsmoothed (h0) | 0.66 | -0.02 | -0.01 | 0.63 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.31 | 0.00 | -0.09 | 0.06 | 0.21 | -0.40 | -0.42 | -0.08 | -0.32 | 0.16 | 0.25 | 0.14 | 0.19 | -0.05 | 0.46 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.19 | 0.66 | -6.04% | 7.61% | 60.4% |
| 2 | -0.98 | 0.59 | -2.78% | 4.23% | 33.6% |
| 5 | -0.58 | 0.58 | -1.64% | 3.04% | 24.1% |
| 10 | -0.29 | 0.59 | -0.84% | 2.29% | 18.1% |
| 20 | -0.26 | 0.41 | -0.78% | 1.74% | 13.8% |
| 40 | -0.33 | 0.17 | -1.04% | 1.33% | 10.5% |
| 60 | -0.37 | 0.06 | -1.20% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.15 | -0.18 | -0.24 | -0.25 | -0.17 | -0.10 | 0.03 | 0.09 | 0.14 | 0.16 | 0.08 | 0.01 | -0.08 | -0.08 | -0.02 | -0.14 | -0.21 | -0.15 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.75 | -2.04 | 2.75 | -2.04 | 1.63 | 0.74 |
| 2013 | -0.20 | 1.05 | -3.93 | 1.05 | -3.93 | -1.25 | -2.35 |
| 2014 | -0.33 | -0.46 | -4.49 | -0.46 | -4.49 | -0.22 | -1.00 |
| 2015 | -0.19 | 0.67 | -3.16 | 0.67 | -3.16 | -0.68 | -1.41 |
| 2016 | -0.85 | -1.67 | -5.60 | -1.67 | -5.60 | 1.19 | 0.36 |
| 2017 | 0.05 | 0.06 | -4.51 | 0.06 | -4.51 | 1.08 | 0.08 |
| 2018 | -0.12 | 0.84 | -3.11 | 0.84 | -3.11 | -0.43 | -1.25 |
| 2019 | -0.67 | -0.99 | -4.96 | -0.99 | -4.96 | 0.85 | 0.09 |
| 2020 | 0.05 | 1.72 | 0.42 | 1.72 | 0.42 | 0.32 | -0.04 |
| 2021 | 0.15 | 1.46 | -1.20 | 1.46 | -1.20 | 1.53 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 107% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.95% against 1.82%).
- Against the market: long side 1.06% a year (Sharpe 0.51), short side 0.76% (Sharpe 0.34; positive = its names lagged the market); long share 58%. Raw: long 8.94%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.88% | 0.44 | 0.66 |
| mid | 50% | 0.92% | 0.68 | 0.34 |
| high | 1% | 0.02% | 0.40 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.073% | -4.0% | 1157 |
| MGNX@2013-10-10 | MGNX | 0.067% | 3.7% | 1402 |
| HOLI@2008-08-01 | HOLI | 0.059% | 3.2% | 2373 |
| MXWL@2004-01-02 | MXWL | -0.056% | -3.1% | 873 |
| CHRS@2014-11-06 | CHRS | 0.053% | 2.9% | 1488 |
| BZH@2004-01-02 | BZH | 0.050% | 2.8% | 2102 |
| SSRI@2004-01-02 | SSRM | -0.048% | -2.6% | 2056 |
| KOP@2006-02-01 | KOP | 0.046% | 2.6% | 2471 |
| ICPT@2012-10-11 | ICPT | -0.046% | -2.5% | 297 |
| SGMS@2004-01-02 | SGMS | -0.045% | -2.5% | 1732 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00150 | 281.1% | -0.4217% | -2.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00235 | 109.7% | 0.2580% | 1.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00249 | 95.1% | -0.2368% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00159 | 145.0% | 0.2309% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00188 | 121.7% | 0.2290% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00125 | 171.6% | 0.2150% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00162 | 130.4% | 0.2110% | 1.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00212 | 95.9% | 0.2035% | 1.1% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00224 | 82.0% | 0.1836% | 1.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00222 | -82.8% | -0.1835% | -1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.19 | nan |

## Trials

Trials in this window, every evaluation counted: **81,139**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
