# r2_ps31_ats_signed_move__1530_perp_bot

__1530_perp within the less liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.60** |
| Sharpe, gross, unsmoothed | 1.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.51 / 1.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.60 / 1.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 12% / 12% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 6.44 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 7.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.00 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -2.57 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 10.7% |
| cost-model cost a year | 4.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.60 | 1.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.60 | 1.56 |
| residual Sharpe after momentum and reversal | 1.51 | 1.48 |
| Sharpe, gross, returns clipped at ±30% | 1.60 | 1.55 |
| rank IC x 100 | 0.29 | 0.28 |
| IC t-stat | 6.44 | 6.03 |
| P&L t-stat, gross, unsmoothed | 5.04 | 5.07 |
| Sharpe, gross, best-net half-life | 0.46 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.60 | **1.51** | -0.02 | 0.07 | 0.03 |
| unsmoothed (h0) | 1.60 | 1.51 | -0.02 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.13 | 0.11 | 0.02 | -0.04 | 0.22 | -0.15 | -0.20 | 0.01 | -0.04 | 0.01 | 0.07 | -0.04 | 0.04 | 0.07 | 0.12 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.00 | 1.60 | -8.43% | 10.87% | 86.3% |
| 2 | -2.33 | 1.43 | -4.01% | 6.22% | 49.4% |
| 5 | -1.40 | 1.22 | -2.42% | 4.29% | 34.1% |
| 10 | -0.93 | 1.04 | -1.59% | 3.13% | 24.9% |
| 20 | -0.66 | 0.81 | -1.12% | 2.25% | 17.8% |
| 40 | -0.54 | 0.56 | -0.91% | 1.62% | 12.8% |
| 60 | -0.47 | 0.46 | -0.80% | 1.34% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.06 | 0.06 | 0.10 | 0.05 | 0.03 | 0.04 | 0.03 | 0.01 | 0.00 | 0.01 | 0.06 | 0.02 | -0.02 | 0.01 | -0.05 | -0.02 | 0.08 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.59 | -6.72 | 1.59 | -6.72 | -0.97 | -2.07 |
| 2013 | 0.45 | 1.94 | -7.31 | 1.94 | -7.31 | 0.25 | -0.97 |
| 2014 | 0.34 | 1.13 | -6.52 | 1.13 | -6.52 | -0.09 | -1.00 |
| 2015 | 0.11 | 0.03 | -6.45 | 0.03 | -6.45 | -0.64 | -1.42 |
| 2016 | 0.16 | 1.59 | -4.74 | 1.59 | -4.74 | 1.92 | 0.87 |
| 2017 | 0.41 | 2.77 | -4.66 | 2.77 | -4.66 | -0.85 | -1.91 |
| 2018 | 0.57 | 5.21 | -2.05 | 5.21 | -2.05 | 0.80 | -0.29 |
| 2019 | 0.08 | -0.01 | -7.05 | -0.01 | -7.05 | 1.13 | -0.09 |
| 2020 | 0.02 | 0.60 | -3.65 | 0.60 | -3.65 | 1.14 | 0.50 |
| 2021 | 0.30 | 2.61 | -4.08 | 2.61 | -4.08 | 1.75 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.60

- Top 1% of name-days: 28% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.60 (return a year 2.49% against 2.69%).
- Against the market: long side 1.25% a year (Sharpe 0.64), short side 1.45% (Sharpe 0.75; positive = its names lagged the market); long share 46%. Raw: long 9.13%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 2.01% | 1.41 | 0.67 |
| mid | 26% | 0.69% | 0.73 | 0.33 |
| high | -0% | -0.00% | -0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.068% | 2.5% | 2496 |
| XENT@2014-07-24 | XENT | 0.055% | 2.1% | 1580 |
| HIBB@2004-01-02 | HIBB | 0.053% | 1.9% | 2425 |
| UNT@2004-01-02 | UNT | -0.049% | -1.8% | 1929 |
| RGNX@2015-09-17 | RGNX | 0.049% | 1.8% | 901 |
| GES@2004-01-02 | GES | 0.049% | 1.8% | 1742 |
| CPS@2013-10-17 | CPS | 0.046% | 1.7% | 1386 |
| GHL@2004-05-06 | GHL | 0.045% | 1.7% | 2229 |
| AMHC@2004-01-02 | TVTY | -0.045% | -1.7% | 2488 |
| DOOR@2013-09-09 | DOOR | 0.045% | 1.7% | 1811 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00264 | 146.0% | 0.3850% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00207 | 171.6% | -0.3558% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00166 | 193.5% | -0.3211% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00206 | 151.2% | 0.3114% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00196 | 130.4% | 0.2552% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00170 | 145.0% | 0.2461% | 0.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00256 | 85.2% | 0.2182% | 0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00232 | 92.6% | 0.2147% | 0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00256 | 83.0% | -0.2125% | -0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00194 | 109.7% | 0.2124% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.22 | -3.02 |

## Trials

Trials in this window, every evaluation counted: **29,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
