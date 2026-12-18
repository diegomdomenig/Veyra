# r2_fq49_owner_earnings_yield__oe_a_nosbc

As __oe_a without the stock-pay charge.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.53 |
| IC t-stat (Newey-West, 10 lags) | 7.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 7.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.24 |
| residual Sharpe after momentum and reversal | 0.75 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.38 |
| rank IC x 100 | 0.80 | 1.08 |
| IC t-stat | 7.22 | 6.03 |
| P&L t-stat, gross, unsmoothed | 1.95 | 0.67 |
| Sharpe, gross, best-net half-life | 0.69 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.09 |
| best-net half-life | 0 | 0 |
| style R² | 0.44 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.75** | -0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.69 | 0.75 | -0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.42 | 0.08 | 0.02 | -0.23 | -0.10 | 0.04 | -0.21 | 0.21 | 0.16 | 0.09 | 0.58 | 0.17 | -0.16 | 0.44 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.69 | 0.88% | 0.37% | 3.0% |
| 2 | 0.30 | 0.56 | 0.65% | 0.32% | 2.5% |
| 5 | 0.23 | 0.49 | 0.50% | 0.30% | 2.4% |
| 10 | 0.19 | 0.44 | 0.41% | 0.29% | 2.3% |
| 20 | 0.16 | 0.41 | 0.34% | 0.28% | 2.2% |
| 40 | 0.16 | 0.41 | 0.33% | 0.27% | 2.2% |
| 60 | 0.16 | 0.41 | 0.34% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.76 | 0.73 | 0.72 | 0.70 | 0.70 | 0.69 | 0.69 | 0.68 | 0.67 | 0.67 | 0.66 | 0.66 | 0.66 | 0.65 | 0.65 | 0.64 | 0.64 | 0.63 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 0.17 | -0.23 | 0.17 | -0.23 | 0.17 | -0.23 |
| 2013 | 0.51 | -0.17 | -0.62 | -0.17 | -0.62 | -0.17 | -0.62 |
| 2014 | 0.93 | 0.05 | -0.29 | 0.05 | -0.29 | 0.05 | -0.29 |
| 2015 | 0.91 | 1.63 | 1.30 | 1.63 | 1.30 | 1.63 | 1.30 |
| 2016 | 0.90 | 2.64 | 2.29 | 2.64 | 2.29 | 2.64 | 2.29 |
| 2017 | 1.06 | -0.21 | -0.56 | -0.21 | -0.56 | -0.21 | -0.56 |
| 2018 | 1.23 | 1.62 | 1.31 | 1.62 | 1.31 | 1.62 | 1.31 |
| 2019 | 0.06 | -1.34 | -1.68 | -1.34 | -1.68 | -1.34 | -1.68 |
| 2020 | -0.22 | -1.16 | -1.39 | -1.16 | -1.39 | -1.16 | -1.39 |
| 2021 | 2.06 | 3.10 | 2.91 | 3.10 | 2.91 | 3.10 | 2.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: -61% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.79% against 1.50%).
- Against the market: long side 0.77% a year (Sharpe 0.54), short side 0.71% (Sharpe 0.36; positive = its names lagged the market); long share 52%. Raw: long 8.64%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.74% | 0.67 | 0.32 |
| mid | 16% | 0.24% | 0.20 | 0.34 |
| high | 35% | 0.52% | 0.55 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.070% | 4.6% | 2424 |
| MED@2004-01-02 | MED | 0.061% | 4.1% | 2465 |
| AVII@2004-01-02 | SRPT | -0.059% | -3.9% | 2328 |
| UBNT@2011-10-14 | UI | 0.058% | 3.8% | 2307 |
| BLNK@2018-02-14 | BLNK | 0.053% | 3.5% | 336 |
| TSLA@2010-06-29 | TSLA | -0.052% | -3.5% | 2478 |
| ALGN@2004-01-02 | ALGN | 0.051% | 3.4% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.049% | 3.3% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.049% | -3.3% | 2517 |
| CD@2004-01-02 | CAR | 0.049% | 3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00133 | 199.7% | -0.2663% | -1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2509% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00145 | 168.1% | -0.2430% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00161 | 146.0% | 0.2350% | 1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1874% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1697% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1521% | -1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00160 | 87.7% | 0.1407% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1332% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00145 | 91.1% | 0.1317% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.87 | 0.63 | 0.90 |

## Trials

Trials in this window, every evaluation counted: **59,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
