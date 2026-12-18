# r2_fq46_intangible_adj_bp__xmg

Rank of the main score less its fit on the ranks of 12-1 momentum and gross profit / assets.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 12% / -32% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / -0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.35 |
| residual Sharpe after momentum and reversal | 0.63 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.29 |
| rank IC x 100 | -0.21 | -0.48 |
| IC t-stat | -1.99 | -2.94 |
| P&L t-stat, gross, unsmoothed | 1.18 | 1.04 |
| Sharpe, gross, best-net half-life | 0.38 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.11 |
| best-net half-life | 2 | 2 |
| style R² | 0.37 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.63** | -0.14 | -0.02 | 0.11 |
| unsmoothed (h0) | 0.45 | 0.63 | -0.14 | -0.02 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.04 | -0.16 | -0.03 | 0.13 | -0.16 | -0.32 | 0.08 | -0.39 | 0.00 | 0.27 | 0.40 | 0.23 | 0.08 | -0.28 | 0.37 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.45 | 0.08% | 0.54% | 4.3% |
| 2 | 0.08 | 0.38 | 0.15% | 0.33% | 2.6% |
| 5 | 0.04 | 0.32 | 0.07% | 0.29% | 2.3% |
| 10 | -0.01 | 0.26 | -0.03% | 0.27% | 2.1% |
| 20 | -0.05 | 0.21 | -0.10% | 0.26% | 2.1% |
| 40 | -0.06 | 0.20 | -0.12% | 0.25% | 2.0% |
| 60 | -0.07 | 0.19 | -0.13% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.23 | -0.23 | -0.24 | -0.24 | -0.24 | -0.25 | -0.25 | -0.25 | -0.25 | -0.25 | -0.26 | -0.27 | -0.29 | -0.29 | -0.30 | -0.31 | -0.31 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.57 | 0.04 | 0.57 | 0.04 | 0.51 | 0.13 |
| 2013 | -0.20 | 0.33 | -0.16 | 0.33 | -0.16 | 0.29 | -0.07 |
| 2014 | 0.02 | 0.73 | 0.22 | 0.73 | 0.22 | 0.79 | 0.42 |
| 2015 | -0.59 | -0.42 | -0.92 | -0.42 | -0.92 | -0.43 | -0.79 |
| 2016 | 0.46 | 1.96 | 1.52 | 1.96 | 1.52 | 1.92 | 1.60 |
| 2017 | -0.61 | -1.93 | -2.41 | -1.93 | -2.41 | -1.92 | -2.28 |
| 2018 | -0.14 | 0.53 | 0.11 | 0.53 | 0.11 | 0.35 | 0.04 |
| 2019 | -0.74 | -0.78 | -1.23 | -0.78 | -1.23 | -0.76 | -1.09 |
| 2020 | -0.40 | 0.21 | -0.11 | 0.21 | -0.11 | -0.08 | -0.32 |
| 2021 | 0.22 | 2.35 | 2.06 | 2.35 | 2.06 | 2.30 | 2.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.83% against 0.87%).
- Against the market: long side 1.15% a year (Sharpe 0.77), short side -0.28% (Sharpe -0.18; positive = its names lagged the market); long share 132%. Raw: long 9.04%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | 1.16% | 0.88 | 0.34 |
| mid | -38% | -0.34% | -0.24 | 0.34 |
| high | 5% | 0.05% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.099% | -11.4% | 2358 |
| MU@2004-01-02 | MU | 0.082% | 9.4% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.076% | -8.7% | 1471 |
| STRP@2013-08-01 |  | -0.066% | -7.5% | 565 |
| UBNT@2011-10-14 | UI | -0.061% | -6.9% | 2307 |
| NAV@2004-01-02 |  | -0.056% | -6.5% | 2391 |
| RH@2012-11-02 | RH | -0.055% | -6.3% | 2055 |
| MSFT@2004-01-02 | MSFT | 0.055% | 6.3% | 2517 |
| FB@2012-05-18 | FB | 0.050% | 5.7% | 2162 |
| AMHC@2004-01-02 | TVTY | -0.050% | -5.7% | 2215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00184 | 151.2% | -0.2788% | -3.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00193 | 114.4% | -0.2204% | -2.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00260 | 76.6% | -0.1993% | -2.3% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00301 | 58.6% | -0.1764% | -2.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00263 | -59.5% | 0.1567% | 1.8% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | -0.00308 | 49.4% | -0.1520% | -1.7% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00224 | -67.2% | 0.1508% | 1.7% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00243 | 61.9% | -0.1507% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00084 | 172.2% | 0.1454% | 1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00115 | 124.5% | 0.1426% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.10 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **48,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
