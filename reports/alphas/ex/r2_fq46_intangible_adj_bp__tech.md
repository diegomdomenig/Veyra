# r2_fq46_intangible_adj_bp__tech

The main score within technology and health care (2-digit SIC 28, 35, 36, 38, 73, 80; names outside at 0).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / -24% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -1.04 |
| IC t-stat (Newey-West, 10 lags) | -3.12 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0034 / -2.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.85% / -0.91% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.29 |
| residual Sharpe after momentum and reversal | 0.67 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.24 |
| rank IC x 100 | -0.25 | -0.44 |
| IC t-stat | -3.12 | -3.94 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.89 |
| Sharpe, gross, best-net half-life | 0.35 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.40 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.67** | -0.33 | 0.01 | 0.31 |
| unsmoothed (h0) | 0.35 | 0.67 | -0.33 | 0.01 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.10 | -0.17 | 0.02 | 0.08 | -0.11 | -0.54 | 0.01 | -0.34 | -0.08 | 0.22 | 0.34 | 0.21 | 0.09 | -0.23 | 0.40 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.35 | 0.25% | 0.44% | 3.5% |
| 2 | 0.08 | 0.29 | 0.21% | 0.31% | 2.5% |
| 5 | 0.04 | 0.24 | 0.11% | 0.29% | 2.3% |
| 10 | 0.00 | 0.20 | 0.00% | 0.27% | 2.2% |
| 20 | -0.02 | 0.17 | -0.06% | 0.27% | 2.1% |
| 40 | -0.03 | 0.17 | -0.07% | 0.26% | 2.1% |
| 60 | -0.02 | 0.18 | -0.05% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.26 | -0.27 | -0.27 | -0.26 | -0.26 | -0.27 | -0.27 | -0.27 | -0.28 | -0.27 | -0.27 | -0.29 | -0.30 | -0.29 | -0.29 | -0.29 | -0.30 | -0.30 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 0.04 | -0.23 | 0.04 | -0.23 | 0.04 | -0.23 |
| 2013 | -0.02 | 0.42 | 0.10 | 0.42 | 0.10 | 0.42 | 0.10 |
| 2014 | 0.09 | 0.71 | 0.43 | 0.71 | 0.43 | 0.71 | 0.43 |
| 2015 | -0.93 | -0.97 | -1.18 | -0.97 | -1.18 | -0.97 | -1.18 |
| 2016 | 0.28 | 1.78 | 1.50 | 1.78 | 1.50 | 1.78 | 1.50 |
| 2017 | -0.39 | 0.08 | -0.24 | 0.08 | -0.24 | 0.08 | -0.24 |
| 2018 | -0.09 | 0.45 | 0.15 | 0.45 | 0.15 | 0.45 | 0.15 |
| 2019 | -0.45 | 0.14 | -0.13 | 0.14 | -0.13 | 0.14 | -0.13 |
| 2020 | -0.35 | -0.07 | -0.29 | -0.07 | -0.29 | -0.07 | -0.29 |
| 2021 | -0.32 | 1.48 | 1.22 | 1.48 | 1.22 | 1.48 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.01% against 0.94%).
- Against the market: long side 1.85% a year (Sharpe 0.74), short side -0.91% (Sharpe -0.29; positive = its names lagged the market); long share 196%. Raw: long 9.73%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 143% | 1.35% | 0.70 | 0.35 |
| mid | -94% | -0.88% | -0.42 | 0.34 |
| high | 51% | 0.48% | 0.44 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.159% | -16.9% | 2517 |
| MU@2004-01-02 | MU | 0.120% | 12.7% | 2517 |
| UBNT@2011-10-14 | UI | -0.103% | -10.9% | 2307 |
| GNRC@2010-02-11 | GNRC | -0.088% | -9.3% | 2517 |
| IMMU@2004-01-02 |  | -0.085% | -9.0% | 921 |
| AVII@2004-01-02 | SRPT | 0.084% | 8.9% | 2327 |
| MSFT@2004-01-02 | MSFT | 0.080% | 8.5% | 2517 |
| FB@2012-05-18 | FB | 0.078% | 8.3% | 2162 |
| AMHC@2004-01-02 | TVTY | -0.078% | -8.2% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.077% | -8.2% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00247 | 281.1% | -0.6936% | -7.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00186 | 230.9% | 0.4288% | 4.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00302 | 140.1% | -0.4233% | -4.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00204 | 193.5% | 0.3952% | 4.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00267 | 145.0% | -0.3875% | -4.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00119 | 295.4% | -0.3513% | -3.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00287 | 108.0% | -0.3095% | -3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00166 | 170.8% | 0.2837% | 3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00210 | 130.0% | 0.2735% | 2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00159 | 171.6% | 0.2733% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.18 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **48,428**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
