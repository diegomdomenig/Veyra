# r2_ps31_ats_signed_move__1530_perp_k1_smallats

__1530_perp_k1 within names usually traded in small lots (PSC17).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.70** |
| Sharpe, gross, unsmoothed | 1.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.60 / 1.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.76 / 1.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 5.13 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 6.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.27 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -3.21 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 15.9% |
| cost-model cost a year | 7.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.43% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.70 | 1.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.70 | 1.64 |
| residual Sharpe after momentum and reversal | 1.60 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 1.76 | 1.68 |
| rank IC x 100 | 0.27 | 0.27 |
| IC t-stat | 5.13 | 5.09 |
| P&L t-stat, gross, unsmoothed | 5.30 | 5.21 |
| Sharpe, gross, best-net half-life | 0.44 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.70 | **1.60** | -0.01 | 0.09 | 0.04 |
| unsmoothed (h0) | 1.70 | 1.60 | -0.01 | 0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.19 | 0.21 | -0.06 | -0.03 | 0.23 | -0.11 | -0.40 | 0.00 | -0.07 | -0.02 | 0.10 | -0.01 | 0.06 | 0.09 | 0.25 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.27 | 1.70 | -13.72% | 16.68% | 132.4% |
| 2 | -3.30 | 1.40 | -7.17% | 9.96% | 79.0% |
| 5 | -1.93 | 1.19 | -4.32% | 6.73% | 53.4% |
| 10 | -1.28 | 1.01 | -2.85% | 4.84% | 38.4% |
| 20 | -0.92 | 0.75 | -2.02% | 3.43% | 27.2% |
| 40 | -0.72 | 0.52 | -1.55% | 2.44% | 19.3% |
| 60 | -0.63 | 0.44 | -1.33% | 2.01% | 15.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.02 | -0.05 | 0.03 | -0.02 | 0.09 | 0.03 | 0.01 | -0.00 | -0.04 | -0.08 | -0.06 | 0.05 | 0.02 | -0.03 | -0.03 | -0.08 | 0.05 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.36 | -10.72 | 1.36 | -10.72 | -0.63 | -1.97 |
| 2013 | 0.36 | 1.48 | -10.39 | 1.48 | -10.39 | 0.51 | -0.95 |
| 2014 | 0.38 | 1.45 | -9.48 | 1.45 | -9.48 | -0.15 | -1.15 |
| 2015 | 0.21 | 0.51 | -9.49 | 0.51 | -9.49 | -0.61 | -1.59 |
| 2016 | 0.01 | 1.13 | -8.01 | 1.13 | -8.01 | 1.41 | 0.21 |
| 2017 | 0.49 | 3.50 | -7.41 | 3.50 | -7.41 | -0.02 | -1.47 |
| 2018 | 0.45 | 4.46 | -6.12 | 4.46 | -6.12 | 0.98 | -0.50 |
| 2019 | 0.18 | 1.44 | -8.75 | 1.44 | -8.75 | 0.46 | -1.09 |
| 2020 | 0.16 | 0.19 | -4.69 | 0.19 | -4.69 | 1.23 | 0.62 |
| 2021 | 0.25 | 4.23 | -5.63 | 4.23 | -5.63 | 0.78 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.70

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.76 (return a year 3.00% against 3.21%).
- Against the market: long side 1.29% a year (Sharpe 0.50), short side 1.93% (Sharpe 0.83; positive = its names lagged the market); long share 40%. Raw: long 9.17%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.80% | 1.38 | 0.54 |
| mid | 34% | 1.08% | 0.94 | 0.34 |
| high | 10% | 0.33% | 0.48 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.077% | 2.4% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.055% | -1.7% | 2517 |
| STRP@2013-08-01 | STRP | 0.051% | 1.6% | 266 |
| THRX@2004-10-05 | INVA | -0.050% | -1.5% | 2338 |
| PENN@2004-01-02 | PENN | -0.049% | -1.5% | 1637 |
| UNT@2004-01-02 | UNT | -0.048% | -1.5% | 1185 |
| HTI@2004-11-01 | HALO | -0.048% | -1.5% | 2502 |
| ZAGG@2009-11-10 | ZAGG | 0.048% | 1.5% | 1017 |
| ITCI@2014-01-31 | ITCI | 0.047% | 1.5% | 1408 |
| SRNE@2013-10-25 | SRNE | -0.047% | -1.5% | 780 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00208 | 171.6% | -0.3575% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00235 | 146.0% | 0.3429% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00226 | 151.2% | 0.3413% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00190 | 130.4% | 0.2482% | 0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00236 | 99.8% | 0.2357% | 0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00232 | 92.6% | 0.2147% | 0.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00208 | 95.9% | -0.1997% | -0.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00223 | 89.7% | 0.1996% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00151 | 130.0% | 0.1958% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1938% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.24 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **30,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
