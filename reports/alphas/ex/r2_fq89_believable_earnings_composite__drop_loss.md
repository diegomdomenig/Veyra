# r2_fq89_believable_earnings_composite__drop_loss

Drop-one (variant b): the composite without the loss frequency.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 11% / 31% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.13 |
| residual Sharpe after momentum and reversal | 0.52 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.21 |
| rank IC x 100 | 0.27 | 0.46 |
| IC t-stat | 3.58 | 3.87 |
| P&L t-stat, gross, unsmoothed | 1.32 | 0.36 |
| Sharpe, gross, best-net half-life | 0.47 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.13 |
| best-net half-life | 0 | 0 |
| style R² | 0.24 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.52** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.52 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | -0.34 | -0.02 | 0.06 | -0.22 | -0.05 | 0.07 | -0.12 | 0.17 | 0.15 | 0.01 | 0.35 | 0.12 | -0.11 | 0.24 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.47 | 0.01% | 0.38% | 3.0% |
| 2 | -0.04 | 0.38 | -0.05% | 0.31% | 2.5% |
| 5 | -0.06 | 0.34 | -0.08% | 0.29% | 2.3% |
| 10 | -0.08 | 0.31 | -0.11% | 0.28% | 2.2% |
| 20 | -0.10 | 0.28 | -0.14% | 0.27% | 2.1% |
| 40 | -0.07 | 0.31 | -0.10% | 0.26% | 2.0% |
| 60 | -0.05 | 0.33 | -0.07% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 | 0.21 | 0.21 | 0.22 | 0.22 | 0.22 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.34 | -0.90 | -0.34 | -0.90 | -0.34 | -0.90 |
| 2013 | 0.19 | -0.09 | -0.66 | -0.09 | -0.66 | -0.09 | -0.66 |
| 2014 | 0.64 | 1.11 | 0.53 | 1.11 | 0.53 | 1.11 | 0.53 |
| 2015 | 0.46 | 1.21 | 0.67 | 1.21 | 0.67 | 1.21 | 0.67 |
| 2016 | 0.06 | 0.61 | 0.12 | 0.61 | 0.12 | 0.61 | 0.12 |
| 2017 | 0.35 | 0.49 | -0.02 | 0.49 | -0.02 | 0.49 | -0.02 |
| 2018 | 0.59 | 2.13 | 1.65 | 2.13 | 1.65 | 2.13 | 1.65 |
| 2019 | -0.27 | -1.72 | -2.26 | -1.72 | -2.26 | -1.72 | -2.26 |
| 2020 | -0.42 | -1.62 | -2.02 | -1.62 | -2.02 | -1.62 | -2.02 |
| 2021 | 0.96 | 2.62 | 2.31 | 2.62 | 2.31 | 2.62 | 2.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -14% of the gross P&L (11% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.69% against 0.64%).
- Against the market: long side 0.58% a year (Sharpe 0.56), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 94%. Raw: long 8.45%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 0.63% | 0.81 | 0.31 |
| mid | 46% | 0.29% | 0.38 | 0.33 |
| high | -46% | -0.29% | -0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.064% | 10.0% | 2505 |
| STRP@2013-08-01 |  | 0.054% | 8.4% | 565 |
| UBNT@2011-10-14 | UI | 0.047% | 7.4% | 2307 |
| EXAS@2004-01-02 | EXAS | -0.044% | -6.9% | 2469 |
| DDS@2004-01-02 | DDS | 0.044% | 6.9% | 2460 |
| TSLA@2010-06-29 | TSLA | -0.041% | -6.4% | 2456 |
| CDN@2004-01-02 | CDNS | -0.040% | -6.3% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.040% | 6.3% | 2358 |
| ARRY@2004-01-02 |  | 0.038% | 6.0% | 1023 |
| MED@2004-01-02 | MED | 0.038% | 5.9% | 2465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00149 | 146.0% | 0.2176% | 3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00139 | 151.2% | 0.2095% | 3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00103 | 172.2% | -0.1771% | -2.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00137 | 108.3% | 0.1483% | 2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00079 | 170.8% | -0.1357% | -2.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00124 | 99.8% | 0.1237% | 1.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00122 | 101.1% | -0.1229% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00123 | 97.6% | -0.1201% | -1.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00111 | 96.0% | -0.1069% | -1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00083 | 120.1% | -0.0994% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.36 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **88,951**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
