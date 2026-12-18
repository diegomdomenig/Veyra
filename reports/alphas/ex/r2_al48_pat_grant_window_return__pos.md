# r2_al48_pat_grant_window_return__pos

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; positive parts only, sum max(r_g, 0) / sqrt(weeks) over 26 weeks (the KPSS shape, variant b).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.70 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.75 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 24% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.88% / -0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | 0.19 |
| residual Sharpe after momentum and reversal | 0.70 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.43 |
| rank IC x 100 | 0.17 | 0.59 |
| IC t-stat | 1.97 | 3.66 |
| P&L t-stat, gross, unsmoothed | 1.70 | 0.59 |
| Sharpe, gross, best-net half-life | 0.74 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **0.70** | 0.13 | -0.03 | 0.09 |
| unsmoothed (h0) | 0.55 | 0.58 | 0.09 | -0.06 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.06 | 0.01 | 0.02 | -0.01 | 0.26 | 0.07 | -0.02 | 0.11 | -0.13 | -0.10 | -0.14 | -0.08 | 0.01 | 0.12 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.55 | 0.15% | 0.66% | 5.2% |
| 2 | 0.18 | 0.55 | 0.34% | 0.48% | 3.8% |
| 5 | 0.21 | 0.55 | 0.41% | 0.40% | 3.2% |
| 10 | 0.26 | 0.58 | 0.51% | 0.36% | 2.9% |
| 20 | 0.32 | 0.62 | 0.62% | 0.33% | 2.6% |
| 40 | 0.40 | 0.68 | 0.76% | 0.30% | 2.4% |
| 60 | 0.46 | 0.74 | 0.89% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.17 | 0.16 | 0.16 | 0.16 | 0.15 | 0.16 | 0.17 | 0.16 | 0.17 | 0.16 | 0.17 | 0.18 | 0.19 | 0.19 | 0.21 | 0.22 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.13 | 0.82 | 0.26 | -0.30 | 1.13 | 0.82 |
| 2013 | 0.44 | 1.79 | 1.49 | 1.99 | 1.42 | 1.79 | 1.49 |
| 2014 | 0.36 | -0.22 | -0.50 | 0.70 | 0.16 | -0.22 | -0.50 |
| 2015 | -0.24 | 0.04 | -0.25 | 0.36 | -0.13 | 0.04 | -0.25 |
| 2016 | -0.16 | 0.41 | 0.10 | -0.87 | -1.37 | 0.41 | 0.10 |
| 2017 | 0.17 | -0.07 | -0.35 | -0.38 | -0.83 | -0.07 | -0.35 |
| 2018 | 0.72 | 2.27 | 2.00 | 1.96 | 1.51 | 2.27 | 2.00 |
| 2019 | 0.29 | 0.29 | 0.01 | 0.23 | -0.24 | 0.29 | 0.01 |
| 2020 | 0.02 | 0.87 | 0.62 | 1.00 | 0.62 | 0.87 | 0.62 |
| 2021 | -0.09 | 0.90 | 0.61 | 0.28 | -0.17 | 0.90 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.37% against 1.43%).
- Against the market: long side 1.88% a year (Sharpe 0.72), short side -0.42% (Sharpe -0.20; positive = its names lagged the market); long share 129%. Raw: long 9.73%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.33% | 0.30 | 0.25 |
| mid | -4% | -0.06% | -0.05 | 0.31 |
| high | 81% | 1.15% | 1.00 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.112% | 7.9% | 1279 |
| MNK@2013-07-01 | MNK | -0.108% | -7.6% | 1302 |
| ISIS@2004-01-02 | IONS | 0.091% | 6.4% | 2517 |
| SNPS@2004-01-02 | SNPS | 0.083% | 5.8% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.080% | 5.6% | 1595 |
| SPWRA@2008-09-30 | SPWR | 0.080% | 5.6% | 2331 |
| CDN@2004-01-02 | CDNS | 0.078% | 5.5% | 2517 |
| TEX@2004-01-02 | TEX | -0.070% | -4.9% | 2517 |
| BAC@2004-01-02 | BAC | 0.070% | 4.9% | 2517 |
| PCLN@2004-01-02 | BKNG | -0.070% | -4.9% | 2135 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00196 | 295.4% | -0.5804% | -4.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00275 | 193.5% | 0.5330% | 3.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00596 | 76.3% | 0.4553% | 3.2% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00526 | 72.7% | 0.3823% | 2.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00135 | 281.1% | -0.3796% | -2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00260 | 145.0% | -0.3773% | -2.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00294 | 112.2% | -0.3296% | -2.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00405 | 68.6% | 0.2779% | 1.9% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00502 | 54.5% | 0.2733% | 1.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00279 | 92.4% | 0.2580% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 78% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.95% against 1.06%).
- Against the market: long side 1.82% a year (Sharpe 0.70), short side -0.75% (Sharpe -0.34; positive = its names lagged the market); long share 170%. Raw: long 9.68%, short -8.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.05% | -0.04 | 0.25 |
| mid | 8% | 0.08% | 0.07 | 0.31 |
| high | 97% | 1.02% | 0.92 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.119% | -11.3% | 1302 |
| PRTA@2012-12-21 | PRTA | 0.098% | 9.2% | 1330 |
| SQ@2015-11-19 | SQ | 0.083% | 7.8% | 1279 |
| ISIS@2004-01-02 | IONS | 0.076% | 7.2% | 2517 |
| AOS@2004-01-02 | AOS | -0.072% | -6.8% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.071% | 6.7% | 1861 |
| AME@2004-01-02 | AME | -0.064% | -6.0% | 1930 |
| SNPS@2004-01-02 | SNPS | 0.063% | 6.0% | 2517 |
| CDN@2004-01-02 | CDNS | 0.063% | 6.0% | 2517 |
| IRBT@2005-11-09 | IRBT | 0.063% | 6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00376 | 130.4% | 0.4910% | 4.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00506 | 76.3% | 0.3864% | 3.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00455 | 84.2% | 0.3833% | 3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00128 | 281.1% | -0.3608% | -3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00120 | 295.4% | -0.3544% | -3.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00516 | 68.6% | 0.3540% | 3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00161 | 193.5% | 0.3108% | 2.9% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00425 | 72.7% | 0.3086% | 2.9% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00496 | 59.0% | 0.2923% | 2.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00255 | 112.2% | -0.2857% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.06 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **42,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
