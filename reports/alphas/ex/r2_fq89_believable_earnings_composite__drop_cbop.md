# r2_fq89_believable_earnings_composite__drop_cbop

Drop-one (variant b): the composite without CBOP / A_lag.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 136% / 11% / -84% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | -0.10 |
| residual Sharpe after momentum and reversal | 0.11 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.03 |
| rank IC x 100 | 0.17 | 0.46 |
| IC t-stat | 1.68 | 2.87 |
| P&L t-stat, gross, unsmoothed | -0.18 | -0.29 |
| Sharpe, gross, best-net half-life | -0.06 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.53 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.06 | **0.11** | -0.15 | -0.02 | 0.13 |
| unsmoothed (h0) | -0.06 | 0.11 | -0.15 | -0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.01 | -0.47 | -0.04 | 0.07 | -0.30 | -0.35 | 0.05 | -0.32 | 0.14 | 0.36 | 0.26 | 0.51 | 0.33 | -0.33 | 0.53 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.06 | -0.77% | 0.40% | 3.2% |
| 2 | -0.41 | -0.11 | -0.77% | 0.32% | 2.5% |
| 5 | -0.41 | -0.13 | -0.78% | 0.29% | 2.3% |
| 10 | -0.42 | -0.14 | -0.80% | 0.28% | 2.2% |
| 20 | -0.44 | -0.17 | -0.83% | 0.27% | 2.1% |
| 40 | -0.45 | -0.17 | -0.82% | 0.26% | 2.1% |
| 60 | -0.46 | -0.18 | -0.83% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.00 | -0.52 | -0.00 | -0.52 | -0.00 | -0.52 |
| 2013 | 0.32 | -0.25 | -0.77 | -0.25 | -0.77 | -0.25 | -0.77 |
| 2014 | 0.37 | -0.05 | -0.53 | -0.05 | -0.53 | -0.05 | -0.53 |
| 2015 | 0.31 | 0.30 | -0.10 | 0.30 | -0.10 | 0.30 | -0.10 |
| 2016 | 0.41 | 1.68 | 1.31 | 1.68 | 1.31 | 1.68 | 1.31 |
| 2017 | 0.04 | -0.74 | -1.11 | -0.74 | -1.11 | -0.74 | -1.11 |
| 2018 | 0.21 | 0.20 | -0.19 | 0.20 | -0.19 | 0.20 | -0.19 |
| 2019 | 0.02 | -0.18 | -0.61 | -0.18 | -0.61 | -0.18 | -0.61 |
| 2020 | -0.94 | -2.25 | -2.50 | -2.25 | -2.50 | -2.25 | -2.50 |
| 2021 | 0.76 | 1.58 | 1.33 | 1.58 | 1.33 | 1.58 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.06

- Top 1% of name-days: 136% of the gross P&L (11% of the absolute contributions); top 10 names: -84%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.07% against -0.11%).
- Against the market: long side 0.20% a year (Sharpe 0.17), short side -0.33% (Sharpe -0.26; positive = its names lagged the market); long share -146%. Raw: long 8.07%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -674% | 0.76% | 0.83 | 0.32 |
| mid | 139% | -0.16% | -0.18 | 0.33 |
| high | 635% | -0.72% | -0.78 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.072% | -63.9% | 565 |
| TSLA@2010-06-29 | TSLA | -0.061% | 53.7% | 2478 |
| DDS@2004-01-02 | DDS | 0.046% | -40.6% | 2517 |
| CDN@2004-01-02 | CDNS | -0.042% | 37.3% | 2517 |
| ASF@2004-01-02 | NSP | 0.041% | -36.2% | 2517 |
| CD@2004-01-02 | CAR | 0.040% | -35.7% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.040% | 35.7% | 989 |
| ALEX@2004-01-02 | MATX | 0.039% | -34.1% | 2517 |
| UBNT@2011-10-14 | UI | 0.038% | -33.9% | 2307 |
| EXAS@2004-01-02 | EXAS | -0.038% | 33.4% | 2469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00177 | 151.2% | 0.2675% | -23.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00089 | 172.2% | -0.1531% | 13.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00134 | 101.1% | -0.1352% | 12.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00089 | 146.0% | 0.1299% | -11.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00114 | 108.3% | 0.1240% | -11.0% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00167 | 62.4% | 0.1040% | -9.2% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00171 | 59.1% | 0.1009% | -8.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00059 | 170.8% | -0.0999% | 8.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00101 | 97.6% | -0.0983% | 8.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00101 | 96.0% | -0.0969% | 8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.21 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **88,755**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
