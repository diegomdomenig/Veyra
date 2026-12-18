# r2_fq46_intangible_adj_bp__irank

The main ratio ranked within its 2-digit SIC (1-digit if fewer than 8 names) instead of minus the industry median.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 12% / -35% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -2.80 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0032 / -2.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.36 |
| residual Sharpe after momentum and reversal | 0.78 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.32 |
| rank IC x 100 | -0.32 | -0.51 |
| IC t-stat | -2.80 | -3.10 |
| P&L t-stat, gross, unsmoothed | 1.01 | 1.09 |
| Sharpe, gross, best-net half-life | 0.27 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.13 |
| best-net half-life | 2 | 0 |
| style R² | 0.65 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.78** | -0.30 | 0.03 | 0.47 |
| unsmoothed (h0) | 0.35 | 0.78 | -0.30 | 0.03 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.17 | -0.17 | -0.02 | 0.09 | -0.07 | -0.64 | -0.00 | -0.45 | -0.10 | 0.35 | 0.55 | 0.28 | 0.20 | -0.31 | 0.65 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.35 | -0.03% | 0.49% | 3.9% |
| 2 | -0.01 | 0.27 | -0.03% | 0.31% | 2.5% |
| 5 | -0.05 | 0.21 | -0.10% | 0.27% | 2.2% |
| 10 | -0.08 | 0.17 | -0.16% | 0.26% | 2.0% |
| 20 | -0.11 | 0.14 | -0.23% | 0.25% | 2.0% |
| 40 | -0.13 | 0.12 | -0.26% | 0.24% | 1.9% |
| 60 | -0.14 | 0.11 | -0.27% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.32 | -0.33 | -0.34 | -0.35 | -0.35 | -0.35 | -0.35 | -0.35 | -0.35 | -0.35 | -0.35 | -0.37 | -0.37 | -0.36 | -0.37 | -0.38 | -0.38 | -0.38 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.60 | 0.19 | 0.60 | 0.19 | 0.57 | 0.26 |
| 2013 | -0.22 | 0.36 | -0.14 | 0.36 | -0.14 | 0.33 | -0.05 |
| 2014 | -0.06 | 0.28 | -0.18 | 0.28 | -0.18 | 0.33 | -0.02 |
| 2015 | -1.06 | -0.83 | -1.15 | -0.83 | -1.15 | -0.91 | -1.16 |
| 2016 | 0.47 | 1.88 | 1.47 | 1.88 | 1.47 | 1.85 | 1.55 |
| 2017 | -0.68 | -1.40 | -1.92 | -1.40 | -1.92 | -1.48 | -1.88 |
| 2018 | -0.33 | 0.06 | -0.38 | 0.06 | -0.38 | -0.08 | -0.41 |
| 2019 | -0.75 | -0.20 | -0.55 | -0.20 | -0.55 | -0.23 | -0.50 |
| 2020 | -0.56 | 0.37 | 0.08 | 0.37 | 0.08 | 0.07 | -0.15 |
| 2021 | 0.19 | 2.02 | 1.68 | 2.02 | 1.68 | 1.94 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 113% of the gross P&L (12% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.71% against 0.71%).
- Against the market: long side 0.76% a year (Sharpe 0.56), short side -0.05% (Sharpe -0.05; positive = its names lagged the market); long share 108%. Raw: long 8.65%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 171% | 1.22% | 1.14 | 0.34 |
| mid | -76% | -0.54% | -0.42 | 0.33 |
| high | 5% | 0.03% | 0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.067% | -9.4% | 2517 |
| MU@2004-01-02 | MU | 0.040% | 5.7% | 2517 |
| LNG@2004-01-02 | LNG | -0.040% | -5.6% | 2517 |
| IMMU@2004-01-02 |  | -0.038% | -5.4% | 921 |
| UBNT@2011-10-14 | UI | -0.038% | -5.3% | 2307 |
| NAV@2004-01-02 |  | -0.037% | -5.2% | 2391 |
| BAC@2004-01-02 | BAC | 0.037% | 5.2% | 2517 |
| STRP@2013-08-01 |  | -0.036% | -5.1% | 565 |
| MOH@2004-01-02 | MOH | -0.036% | -5.1% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.035% | -5.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00100 | 281.1% | -0.2808% | -4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1762% | 2.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00125 | 140.1% | -0.1751% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00080 | 193.5% | 0.1542% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1511% | -2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00104 | 145.0% | -0.1508% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1503% | -2.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00171 | -87.3% | 0.1492% | 2.1% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00130 | 114.4% | -0.1491% | -2.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00114 | 108.0% | -0.1231% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.25 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **48,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
