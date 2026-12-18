# r2_fq49_owner_earnings_yield__oe_a

Owner earnings over assets: (TTM operating cash flow - stock pay - maintenance capex + after-tax interest) / assets; profitability instead of value.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 12% / 32% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.95 |
| IC t-stat (Newey-West, 10 lags) | 5.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 5.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.13 |
| residual Sharpe after momentum and reversal | 0.52 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.25 |
| rank IC x 100 | 0.69 | 1.03 |
| IC t-stat | 5.56 | 5.25 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.35 |
| Sharpe, gross, best-net half-life | 0.41 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.53 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.52** | -0.11 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.41 | 0.52 | -0.11 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | -0.45 | 0.05 | 0.03 | -0.24 | -0.21 | 0.03 | -0.30 | 0.20 | 0.27 | 0.20 | 0.63 | 0.27 | -0.25 | 0.53 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.41 | 0.37% | 0.39% | 3.1% |
| 2 | 0.06 | 0.29 | 0.14% | 0.32% | 2.6% |
| 5 | -0.00 | 0.23 | -0.00% | 0.30% | 2.4% |
| 10 | -0.04 | 0.18 | -0.10% | 0.29% | 2.3% |
| 20 | -0.07 | 0.15 | -0.18% | 0.28% | 2.2% |
| 40 | -0.09 | 0.14 | -0.21% | 0.28% | 2.2% |
| 60 | -0.09 | 0.14 | -0.21% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.65 | 0.62 | 0.61 | 0.60 | 0.59 | 0.59 | 0.59 | 0.57 | 0.57 | 0.57 | 0.56 | 0.56 | 0.55 | 0.55 | 0.54 | 0.54 | 0.53 | 0.52 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.42 | -0.01 | 0.42 | -0.01 | 0.42 | -0.01 |
| 2013 | 0.64 | -0.21 | -0.66 | -0.21 | -0.66 | -0.21 | -0.66 |
| 2014 | 0.74 | -0.34 | -0.66 | -0.34 | -0.66 | -0.34 | -0.66 |
| 2015 | 0.72 | 0.84 | 0.53 | 0.84 | 0.53 | 0.84 | 0.53 |
| 2016 | 1.02 | 2.79 | 2.48 | 2.79 | 2.48 | 2.79 | 2.48 |
| 2017 | 0.88 | -0.52 | -0.84 | -0.52 | -0.84 | -0.52 | -0.84 |
| 2018 | 0.80 | 0.56 | 0.27 | 0.56 | 0.27 | 0.56 | 0.27 |
| 2019 | 0.01 | -1.01 | -1.31 | -1.01 | -1.31 | -1.01 | -1.31 |
| 2020 | -0.53 | -1.53 | -1.73 | -1.53 | -1.73 | -1.53 | -1.73 |
| 2021 | 1.97 | 2.85 | 2.67 | 2.85 | 2.67 | 2.85 | 2.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -71% of the gross P&L (12% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.26% against 1.01%).
- Against the market: long side 0.60% a year (Sharpe 0.43), short side 0.37% (Sharpe 0.18; positive = its names lagged the market); long share 62%. Raw: long 8.48%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.69% | 0.59 | 0.32 |
| mid | 3% | 0.03% | 0.02 | 0.34 |
| high | 29% | 0.29% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.069% | 6.8% | 2424 |
| TSLA@2010-06-29 | TSLA | -0.066% | -6.5% | 2478 |
| UBNT@2011-10-14 | UI | 0.063% | 6.2% | 2307 |
| MED@2004-01-02 | MED | 0.058% | 5.8% | 2465 |
| BLNK@2018-02-14 | BLNK | 0.056% | 5.6% | 336 |
| AVII@2004-01-02 | SRPT | -0.054% | -5.4% | 2328 |
| CD@2004-01-02 | CAR | 0.050% | 4.9% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.049% | 4.8% | 2517 |
| HEES@2006-01-31 | HEES | 0.048% | 4.8% | 2412 |
| MANH@2004-01-02 | MANH | 0.047% | 4.7% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2361% | -2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00116 | 199.7% | -0.2319% | -2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00157 | 146.0% | 0.2292% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00127 | 168.1% | -0.2128% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1691% | -1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00172 | 87.7% | 0.1507% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1474% | -1.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00160 | 91.1% | 0.1456% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1453% | -1.4% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00198 | 66.3% | 0.1311% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.51 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **59,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
