# r2_ps31_ats_signed_move__1530_perp_lowpx

__1530_perp within below-median price (close of t-1).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.29 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.01 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -2.00 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 10.7% |
| cost-model cost a year | 4.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.32% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 1.07 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.25 | 1.03 |
| residual Sharpe after momentum and reversal | 1.05 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 1.08 |
| rank IC x 100 | 0.22 | 0.21 |
| IC t-stat | 4.42 | 4.05 |
| P&L t-stat, gross, unsmoothed | 3.88 | 3.42 |
| Sharpe, gross, best-net half-life | 0.31 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.25 | **1.05** | -0.01 | 0.20 | 0.12 |
| unsmoothed (h0) | 1.25 | 1.05 | -0.01 | 0.20 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.24 | 0.18 | -0.05 | -0.03 | 0.26 | -0.15 | -0.39 | 0.02 | -0.10 | 0.00 | 0.13 | 0.03 | 0.08 | 0.08 | 0.27 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.01 | 1.25 | -8.53% | 10.94% | 86.8% |
| 2 | -1.66 | 1.18 | -3.81% | 6.26% | 49.7% |
| 5 | -0.91 | 1.05 | -2.12% | 4.32% | 34.3% |
| 10 | -0.61 | 0.88 | -1.39% | 3.15% | 25.0% |
| 20 | -0.49 | 0.63 | -1.09% | 2.26% | 18.0% |
| 40 | -0.46 | 0.40 | -1.00% | 1.63% | 12.9% |
| 60 | -0.44 | 0.31 | -0.94% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.01 | 0.06 | 0.11 | 0.02 | 0.07 | 0.03 | -0.02 | -0.03 | -0.05 | -0.01 | 0.00 | 0.03 | -0.05 | -0.03 | -0.04 | -0.00 | 0.10 | 0.08 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.88 | -7.18 | 0.88 | -7.18 | -0.57 | -1.56 |
| 2013 | 0.51 | 1.99 | -5.25 | 1.99 | -5.25 | -0.06 | -1.13 |
| 2014 | 0.17 | -0.47 | -6.66 | -0.47 | -6.66 | -0.82 | -1.51 |
| 2015 | -0.01 | -0.22 | -6.35 | -0.22 | -6.35 | -0.42 | -1.09 |
| 2016 | -0.07 | 1.06 | -4.45 | 1.06 | -4.45 | 1.47 | 0.62 |
| 2017 | 0.47 | 3.19 | -3.59 | 3.19 | -3.59 | -0.09 | -1.09 |
| 2018 | 0.51 | 4.61 | -2.26 | 4.61 | -2.26 | 0.50 | -0.48 |
| 2019 | 0.05 | 0.97 | -5.83 | 0.97 | -5.83 | 0.75 | -0.33 |
| 2020 | 0.21 | 0.65 | -2.01 | 0.65 | -2.01 | 1.24 | 0.77 |
| 2021 | 0.18 | 2.21 | -3.57 | 2.21 | -3.57 | 0.69 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.25

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.44% against 2.66%).
- Against the market: long side 1.10% a year (Sharpe 0.38), short side 1.55% (Sharpe 0.63; positive = its names lagged the market); long share 42%. Raw: long 8.99%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.72% | 1.29 | 0.49 |
| mid | 33% | 0.87% | 0.72 | 0.33 |
| high | 3% | 0.07% | 0.08 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.072% | 2.7% | 2517 |
| UNT@2004-01-02 | UNT | -0.066% | -2.5% | 1196 |
| XENT@2014-07-24 | XENT | 0.061% | 2.3% | 1580 |
| CPS@2013-10-17 | CPS | 0.058% | 2.2% | 559 |
| ESPR@2013-06-26 | ESPR | 0.052% | 1.9% | 1017 |
| BCRX@2004-01-02 | BCRX | 0.049% | 1.9% | 879 |
| SRNE@2013-10-25 | SRNE | -0.049% | -1.8% | 777 |
| NAV@2004-01-02 |  | 0.048% | 1.8% | 2161 |
| PENN@2004-01-02 | PENN | -0.048% | -1.8% | 1737 |
| DK@2006-05-04 | DK | -0.046% | -1.7% | 2321 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00179 | 193.5% | -0.3460% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00197 | 171.6% | -0.3377% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00216 | 151.2% | 0.3262% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00200 | 146.0% | 0.2918% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00203 | 130.4% | 0.2653% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00234 | 99.8% | 0.2338% | 0.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00248 | 92.6% | 0.2296% | 0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00191 | 109.7% | 0.2094% | 0.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00219 | 89.7% | 0.1962% | 0.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00226 | -86.4% | 0.1952% | 0.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.15 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **30,452**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
