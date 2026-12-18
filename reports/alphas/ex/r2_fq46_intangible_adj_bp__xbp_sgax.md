# r2_fq46_intangible_adj_bp__xbp_sgax

__xbp with the implied SG&A (__sgax).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 12% / 5% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.24 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.57 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 0.74 |
| residual Sharpe after momentum and reversal | 1.23 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.62 |
| rank IC x 100 | -0.02 | -0.31 |
| IC t-stat | -0.24 | -2.54 |
| P&L t-stat, gross, unsmoothed | 3.57 | 2.28 |
| Sharpe, gross, best-net half-life | 1.10 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 | 0.46 |
| best-net half-life | 2 | 2 |
| style R² | 0.20 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **1.23** | 0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | 1.16 | 1.23 | 0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.03 | 0.18 | -0.00 | 0.04 | 0.08 | -0.03 | 0.12 | 0.02 | -0.10 | -0.12 | -0.09 | -0.28 | -0.29 | 0.09 | 0.20 | 1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.63 | 1.16 | 0.93% | 0.54% | 4.2% |
| 2 | 0.72 | 1.10 | 1.06% | 0.31% | 2.5% |
| 5 | 0.71 | 1.06 | 1.04% | 0.27% | 2.1% |
| 10 | 0.68 | 1.03 | 1.01% | 0.25% | 2.0% |
| 20 | 0.67 | 1.00 | 0.98% | 0.24% | 1.9% |
| 40 | 0.67 | 1.01 | 0.98% | 0.24% | 1.9% |
| 60 | 0.68 | 1.02 | 0.98% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.03 | -0.04 | -0.03 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.12 | -0.54 | 0.12 | -0.54 | 0.05 | -0.41 |
| 2013 | -0.29 | 1.16 | 0.42 | 1.16 | 0.42 | 1.20 | 0.68 |
| 2014 | 0.21 | 1.84 | 1.16 | 1.84 | 1.16 | 1.87 | 1.40 |
| 2015 | -0.30 | 0.97 | 0.28 | 0.97 | 0.28 | 0.81 | 0.32 |
| 2016 | 0.10 | 0.83 | 0.27 | 0.83 | 0.27 | 0.79 | 0.39 |
| 2017 | -0.01 | 1.15 | 0.60 | 1.15 | 0.60 | 1.08 | 0.69 |
| 2018 | 0.62 | 2.85 | 2.28 | 2.85 | 2.28 | 2.79 | 2.38 |
| 2019 | -0.60 | -1.11 | -1.68 | -1.11 | -1.68 | -1.17 | -1.59 |
| 2020 | 0.11 | 1.85 | 1.49 | 1.85 | 1.49 | 1.71 | 1.45 |
| 2021 | 0.23 | 1.73 | 1.22 | 1.73 | 1.22 | 1.69 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.57% against 1.72%).
- Against the market: long side 1.30% a year (Sharpe 1.39), short side 0.42% (Sharpe 0.39; positive = its names lagged the market); long share 76%. Raw: long 9.18%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.91% | 0.95 | 0.33 |
| mid | 9% | 0.16% | 0.17 | 0.34 |
| high | 38% | 0.65% | 0.91 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.057% | 3.3% | 2517 |
| AVII@2004-01-02 | SRPT | 0.051% | 3.0% | 2327 |
| BOOT@2014-10-30 | BOOT | -0.048% | -2.8% | 1471 |
| SGMS@2004-01-02 | SGMS | -0.045% | -2.6% | 2517 |
| URI@2004-01-02 | URI | -0.040% | -2.3% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.039% | 2.3% | 2516 |
| RCAP@2013-06-05 | RCAP | 0.038% | 2.2% | 252 |
| AMHC@2004-01-02 | TVTY | -0.036% | -2.1% | 2517 |
| ASF@2004-01-02 | NSP | 0.035% | 2.0% | 2517 |
| RLGY@2012-10-11 | RLGY | 0.034% | 2.0% | 1722 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1840% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1821% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1820% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1789% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00087 | 199.7% | 0.1731% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00094 | 170.8% | 0.1599% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1581% | -0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00164 | -87.3% | 0.1434% | 0.8% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00098 | 145.0% | -0.1422% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00082 | 168.1% | 0.1383% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.04 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **49,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
