# r2_fq46_intangible_adj_bp__xgpa

Rank of the main score less its fit on the rank of gross profit / assets: intangible-adjusted value at equal profitability (ex-financials, which lack gross profit).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 12% / -54% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -2.70 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0035 / -2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / -0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.29 |
| residual Sharpe after momentum and reversal | 0.76 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.23 |
| rank IC x 100 | -0.35 | -0.63 |
| IC t-stat | -2.70 | -3.24 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.87 |
| Sharpe, gross, best-net half-life | 0.33 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.56 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.76** | -0.33 | -0.02 | 0.39 |
| unsmoothed (h0) | 0.33 | 0.76 | -0.33 | -0.02 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.11 | -0.18 | -0.03 | 0.12 | -0.12 | -0.59 | 0.04 | -0.43 | -0.06 | 0.34 | 0.45 | 0.28 | 0.14 | -0.32 | 0.56 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.33 | 0.09% | 0.44% | 3.5% |
| 2 | 0.04 | 0.27 | 0.09% | 0.30% | 2.4% |
| 5 | 0.01 | 0.23 | 0.02% | 0.28% | 2.2% |
| 10 | -0.02 | 0.20 | -0.05% | 0.26% | 2.1% |
| 20 | -0.04 | 0.18 | -0.09% | 0.26% | 2.1% |
| 40 | -0.05 | 0.17 | -0.12% | 0.26% | 2.0% |
| 60 | -0.06 | 0.16 | -0.14% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.36 | -0.37 | -0.38 | -0.38 | -0.38 | -0.38 | -0.38 | -0.38 | -0.38 | -0.38 | -0.38 | -0.40 | -0.41 | -0.41 | -0.41 | -0.43 | -0.43 | -0.44 | -0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | 0.19 | -0.16 | 0.19 | -0.16 | 0.19 | -0.16 |
| 2013 | -0.25 | 0.22 | -0.17 | 0.22 | -0.17 | 0.22 | -0.17 |
| 2014 | -0.13 | 0.49 | 0.10 | 0.49 | 0.10 | 0.49 | 0.10 |
| 2015 | -1.11 | -0.86 | -1.14 | -0.86 | -1.14 | -0.86 | -1.14 |
| 2016 | 0.47 | 2.01 | 1.70 | 2.01 | 1.70 | 2.01 | 1.70 |
| 2017 | -0.71 | -1.82 | -2.21 | -1.82 | -2.21 | -1.82 | -2.21 |
| 2018 | -0.28 | 0.33 | -0.01 | 0.33 | -0.01 | 0.33 | -0.01 |
| 2019 | -0.71 | -0.08 | -0.36 | -0.08 | -0.36 | -0.08 | -0.36 |
| 2020 | -0.60 | 0.19 | -0.02 | 0.19 | -0.02 | 0.19 | -0.02 |
| 2021 | 0.15 | 2.10 | 1.84 | 2.10 | 1.84 | 2.10 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: 108% of the gross P&L (12% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.72% against 0.78%).
- Against the market: long side 1.27% a year (Sharpe 0.76), short side -0.49% (Sharpe -0.30; positive = its names lagged the market); long share 163%. Raw: long 9.16%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 166% | 1.30% | 0.95 | 0.33 |
| mid | -52% | -0.41% | -0.26 | 0.34 |
| high | -15% | -0.11% | -0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.105% | -13.4% | 2358 |
| BOOT@2014-10-30 | BOOT | -0.079% | -10.1% | 1471 |
| MU@2004-01-02 | MU | 0.075% | 9.5% | 2517 |
| STRP@2013-08-01 |  | -0.067% | -8.5% | 565 |
| NAV@2004-01-02 |  | -0.063% | -8.1% | 2391 |
| RH@2012-11-02 | RH | -0.063% | -8.0% | 2055 |
| UBNT@2011-10-14 | UI | -0.061% | -7.8% | 2307 |
| IMMU@2004-01-02 |  | -0.059% | -7.5% | 921 |
| MSFT@2004-01-02 | MSFT | 0.055% | 7.1% | 2517 |
| GNRC@2010-02-11 | GNRC | -0.055% | -7.0% | 2469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00170 | 151.2% | -0.2573% | -3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00214 | 114.4% | -0.2447% | -3.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00251 | 76.6% | -0.1921% | -2.5% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00296 | 58.6% | -0.1735% | -2.2% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00255 | -67.2% | 0.1711% | 2.2% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | -0.00318 | 49.4% | -0.1571% | -2.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00262 | -59.5% | 0.1559% | 2.0% |  |
| 2020-02-06 | UIS@2004-01-02 | UIS | -0.00317 | 45.9% | -0.1456% | -1.9% |  |
| 2014-12-02 | NTLS@2006-02-09 | NTLS | -0.00302 | -45.1% | 0.1363% | 1.7% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | -0.00293 | -46.3% | 0.1360% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.27 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **48,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
