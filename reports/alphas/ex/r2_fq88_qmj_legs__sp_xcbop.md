# r2_fq88_qmj_legs__sp_xcbop

Doubt test: rank of SAFE + PAY less its daily fit on the rank of CBOP / A_lag (FQ2a) (variant f).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 143% / 11% / -376% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | -0.12 |
| residual Sharpe after momentum and reversal | 0.36 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.05 |
| rank IC x 100 | 0.14 | 0.40 |
| IC t-stat | 1.51 | 2.88 |
| P&L t-stat, gross, unsmoothed | 0.14 | -0.33 |
| Sharpe, gross, best-net half-life | 0.03 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.30 |
| best-net half-life | 10 | 5 |
| style R² | 0.55 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.36** | -0.21 | -0.04 | 0.27 |
| unsmoothed (h0) | 0.05 | 0.36 | -0.21 | -0.04 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.04 | -0.27 | -0.03 | 0.07 | -0.28 | -0.47 | 0.15 | -0.34 | 0.03 | 0.42 | 0.29 | 0.38 | -0.01 | -0.40 | 0.55 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.05 | -0.55% | 0.39% | 3.1% |
| 2 | -0.28 | 0.03 | -0.50% | 0.31% | 2.4% |
| 5 | -0.27 | 0.03 | -0.49% | 0.29% | 2.3% |
| 10 | -0.26 | 0.03 | -0.46% | 0.27% | 2.2% |
| 20 | -0.28 | 0.01 | -0.50% | 0.26% | 2.1% |
| 40 | -0.30 | -0.02 | -0.53% | 0.25% | 2.0% |
| 60 | -0.32 | -0.03 | -0.56% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | -1.08 | -1.63 | -1.08 | -1.63 | -1.09 | -1.55 |
| 2013 | -0.18 | -2.44 | -3.01 | -2.44 | -3.01 | -2.82 | -3.27 |
| 2014 | 0.32 | 1.23 | 0.73 | 1.23 | 0.73 | 1.16 | 0.75 |
| 2015 | 0.10 | 0.31 | -0.07 | 0.31 | -0.07 | 0.30 | -0.00 |
| 2016 | 0.61 | 1.93 | 1.61 | 1.93 | 1.61 | 1.81 | 1.55 |
| 2017 | -0.10 | -0.86 | -1.27 | -0.86 | -1.27 | -0.89 | -1.22 |
| 2018 | 0.29 | 0.82 | 0.38 | 0.82 | 0.38 | 0.83 | 0.47 |
| 2019 | -0.14 | -0.20 | -0.61 | -0.20 | -0.61 | -0.11 | -0.44 |
| 2020 | -0.38 | -0.89 | -1.12 | -0.89 | -1.12 | -0.81 | -0.99 |
| 2021 | 0.59 | 1.25 | 0.90 | 1.25 | 0.90 | 1.31 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: 143% of the gross P&L (11% of the absolute contributions); top 10 names: -376%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.09%).
- Against the market: long side 0.45% a year (Sharpe 0.41), short side -0.36% (Sharpe -0.26; positive = its names lagged the market); long share 514%. Raw: long 8.33%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 876% | 0.76% | 0.79 | 0.33 |
| mid | -493% | -0.43% | -0.40 | 0.32 |
| high | -282% | -0.25% | -0.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.077% | -88.3% | 2456 |
| DXCM@2005-04-14 | DXCM | -0.062% | -71.5% | 2479 |
| DPZ@2004-07-13 | DPZ | -0.056% | -64.1% | 2477 |
| HEES@2006-01-31 | HEES | 0.049% | 56.3% | 2223 |
| ENPH@2012-03-30 | ENPH | -0.048% | -54.7% | 705 |
| AMD@2004-01-02 | AMD | -0.047% | -54.5% | 1472 |
| REGN@2004-01-02 | REGN | -0.045% | -51.1% | 2516 |
| AMBA@2012-10-10 | AMBA | 0.042% | 48.6% | 2078 |
| UBNT@2011-10-14 | UI | -0.042% | -48.2% | 2300 |
| PODD@2007-05-15 | PODD | -0.042% | -48.2% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00125 | 146.0% | -0.1821% | -20.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00088 | 199.7% | -0.1756% | -20.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1642% | -18.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00157 | 86.9% | 0.1363% | 15.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00176 | 75.0% | 0.1316% | 15.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00170 | 71.9% | 0.1221% | 14.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00100 | 120.1% | 0.1205% | 13.8% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00301 | 38.4% | 0.1158% | 13.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00172 | 66.2% | 0.1137% | 13.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00099 | 114.4% | -0.1130% | -13.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.10 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **85,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
