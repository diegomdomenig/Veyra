# r2_in25_sell_abnormal_breadth__hist

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); the silent leg: b / sqrt(b + 1) where NS = 0 (habitual sellers of this season silent now), else 0; W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 121% / 10% / 6% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -1.86 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 65% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.66 |
| residual Sharpe after momentum and reversal | 1.00 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.70 |
| rank IC x 100 | -0.13 | -0.11 |
| IC t-stat | -1.86 | -1.75 |
| P&L t-stat, gross, unsmoothed | 1.89 | 2.20 |
| Sharpe, gross, best-net half-life | 0.45 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.39 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **1.00** | -0.16 | 0.01 | 0.38 |
| unsmoothed (h0) | 0.58 | 1.00 | -0.16 | 0.01 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.04 | -0.22 | 0.06 | 0.01 | 0.01 | -0.59 | -0.01 | -0.22 | -0.06 | 0.24 | 0.26 | 0.29 | 0.23 | -0.22 | 0.39 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.58 | -0.30% | 0.71% | 5.7% |
| 2 | -0.22 | 0.45 | -0.27% | 0.55% | 4.3% |
| 5 | -0.23 | 0.37 | -0.28% | 0.49% | 3.9% |
| 10 | -0.27 | 0.27 | -0.35% | 0.45% | 3.5% |
| 20 | -0.34 | 0.14 | -0.46% | 0.41% | 3.2% |
| 40 | -0.35 | 0.07 | -0.51% | 0.36% | 2.8% |
| 60 | -0.33 | 0.06 | -0.49% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.15 | -0.18 | -0.20 | -0.17 | -0.19 | -0.18 | -0.20 | -0.19 | -0.17 | -0.17 | -0.15 | -0.14 | -0.15 | -0.14 | -0.15 | -0.16 | -0.17 | -0.19 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.37 | -0.67 | 0.37 | -0.67 | 0.27 | -0.57 |
| 2013 | -0.04 | 0.45 | -0.68 | 0.45 | -0.68 | 0.20 | -0.69 |
| 2014 | 0.09 | 0.20 | -0.91 | 0.20 | -0.91 | -0.03 | -0.91 |
| 2015 | -0.38 | -0.76 | -1.54 | -0.76 | -1.54 | -0.89 | -1.52 |
| 2016 | 0.06 | 3.19 | 2.34 | 3.19 | 2.34 | 2.86 | 2.17 |
| 2017 | -0.22 | 0.08 | -0.77 | 0.08 | -0.77 | -0.14 | -0.82 |
| 2018 | -0.47 | 0.66 | -0.27 | 0.66 | -0.27 | 0.49 | -0.27 |
| 2019 | -0.07 | 0.88 | -0.03 | 0.88 | -0.03 | 0.69 | -0.05 |
| 2020 | -0.18 | 0.03 | -0.53 | 0.03 | -0.53 | 0.07 | -0.39 |
| 2021 | -0.44 | 1.23 | 0.38 | 1.23 | 0.38 | 1.31 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 121% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.70% against 0.66%).
- Against the market: long side 0.77% a year (Sharpe 0.76), short side -0.10% (Sharpe -0.17; positive = its names lagged the market); long share 115%. Raw: long 8.63%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.34% | 0.49 | 0.33 |
| mid | 52% | 0.35% | 0.52 | 0.32 |
| high | -3% | -0.02% | -0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.045% | -6.7% | 2328 |
| CLR@2007-05-15 | CLR | 0.038% | 5.8% | 2517 |
| MED@2004-01-02 | MED | 0.035% | 5.3% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.033% | -5.0% | 2517 |
| GME@2004-01-02 | GME | -0.027% | -4.1% | 2285 |
| NVTA@2015-02-12 | NVTA | -0.024% | -3.6% | 819 |
| IMAX@2004-01-02 | IMAX | 0.024% | 3.6% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.024% | 3.6% | 2517 |
| STRP@2013-08-01 |  | 0.023% | 3.4% | 565 |
| EYE@2017-10-26 | EYE | 0.023% | 3.4% | 486 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00093 | 151.2% | 0.1400% | 2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00045 | 295.4% | -0.1325% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1255% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00133 | 87.7% | 0.1168% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00084 | 134.8% | -0.1130% | -1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00089 | 120.1% | 0.1071% | 1.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00161 | 65.2% | 0.1048% | 1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00089 | 114.4% | 0.1022% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00053 | 193.5% | 0.1018% | 1.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00108 | 92.8% | 0.1005% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.16 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **52,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
