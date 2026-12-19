# r2_fc32_cash_confirmation__conf_hi

Doubt test: e alone, held 60 sessions from the 10-Q, on the confirmed third (conf above the upper tercile of the last 63 sessions' 10-Qs, fixed at the 10-Q); other names neutral.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 18% / -17% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 6.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.12 |
| residual Sharpe after momentum and reversal | 0.11 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.16 |
| rank IC x 100 | 0.42 | 0.44 |
| IC t-stat | 6.82 | 6.43 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.37 |
| Sharpe, gross, best-net half-life | 0.29 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **0.11** | 0.29 | -0.02 | 0.37 |
| unsmoothed (h0) | 0.25 | 0.07 | 0.35 | -0.02 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | -0.01 | 0.01 | -0.01 | -0.10 | 0.56 | -0.00 | 0.17 | 0.16 | -0.18 | -0.21 | 0.01 | -0.12 | 0.29 | 0.41 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.25 | -0.76% | 1.21% | 9.6% |
| 2 | -0.37 | 0.03 | -0.98% | 0.82% | 6.5% |
| 5 | -0.37 | -0.02 | -0.96% | 0.66% | 5.2% |
| 10 | -0.32 | -0.00 | -0.80% | 0.54% | 4.3% |
| 20 | -0.17 | 0.12 | -0.41% | 0.45% | 3.6% |
| 40 | -0.04 | 0.24 | -0.10% | 0.38% | 3.0% |
| 60 | 0.02 | 0.29 | 0.03% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.36 | 0.34 | 0.33 | 0.33 | 0.30 | 0.28 | 0.28 | 0.28 | 0.28 | 0.29 | 0.29 | 0.27 | 0.26 | 0.27 | 0.27 | 0.28 | 0.28 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.16 | 0.86 | 1.04 | 0.46 | 1.16 | 0.86 |
| 2013 | 0.31 | 0.17 | -0.19 | -1.85 | -2.60 | 0.17 | -0.19 |
| 2014 | 0.58 | 0.88 | 0.45 | 0.59 | -0.20 | 0.88 | 0.45 |
| 2015 | 0.88 | 1.12 | 0.85 | 1.24 | 0.64 | 1.12 | 0.85 |
| 2016 | 0.49 | -0.34 | -0.65 | 0.71 | 0.09 | -0.34 | -0.65 |
| 2017 | 0.80 | 0.67 | 0.40 | 1.31 | 0.73 | 0.67 | 0.40 |
| 2018 | 0.21 | 0.39 | 0.03 | 0.35 | -0.43 | 0.39 | 0.03 |
| 2019 | -0.12 | -2.65 | -3.00 | -1.38 | -2.04 | -2.65 | -3.00 |
| 2020 | -0.09 | -0.65 | -0.83 | -0.92 | -1.20 | -0.65 | -0.83 |
| 2021 | 0.72 | 2.50 | 2.23 | 2.37 | 1.80 | 2.50 | 2.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: -102% of the gross P&L (18% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.65% against 0.63%).
- Against the market: long side 0.48% a year (Sharpe 0.32), short side 0.16% (Sharpe 0.11; positive = its names lagged the market); long share 75%. Raw: long 8.34%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.10% | 0.09 | 0.28 |
| mid | 37% | 0.23% | 0.20 | 0.32 |
| high | 48% | 0.30% | 0.23 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.073% | 11.7% | 109 |
| AMZN@2004-01-02 | AMZN | -0.062% | -9.9% | 2517 |
| CRM@2004-06-23 | CRM | -0.059% | -9.5% | 2517 |
| STRP@2013-08-01 |  | -0.053% | -8.4% | 565 |
| GPS@2004-01-02 | GPS | -0.053% | -8.4% | 2517 |
| HPQ@2004-01-02 | HPQ | 0.052% | 8.3% | 2517 |
| W@2014-10-02 | W | -0.052% | -8.3% | 1294 |
| AAPL@2004-01-02 | AAPL | 0.051% | 8.0% | 2517 |
| CENX@2004-01-02 | CENX | -0.049% | -7.8% | 1631 |
| ESV@2004-01-02 |  | 0.048% | 7.6% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00298 | 171.6% | -0.5109% | -8.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00347 | 95.9% | 0.3333% | 5.3% |  |
| 2012-07-26 | PWN@2004-01-02 | CSH | 0.01389 | -18.7% | -0.2595% | -4.1% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00363 | -69.6% | 0.2524% | 4.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00289 | -84.5% | 0.2447% | 3.9% | yes |
| 2012-07-24 | DV@2004-01-02 | DV | -0.00979 | -24.5% | 0.2400% | 3.8% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | 0.00549 | -39.7% | -0.2177% | -3.5% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | 0.00478 | 45.5% | 0.2175% | 3.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00200 | 108.0% | -0.2165% | -3.5% |  |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | -0.00428 | 49.4% | -0.2113% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -222% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.78% against 0.69%).
- Against the market: long side 0.74% a year (Sharpe 0.39), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 107%. Raw: long 8.59%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.20% | 0.14 | 0.28 |
| mid | -12% | -0.09% | -0.06 | 0.32 |
| high | 84% | 0.58% | 0.35 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.121% | 17.4% | 106 |
| HPQ@2004-01-02 | HPQ | 0.109% | 15.8% | 825 |
| TSRO@2012-06-28 |  | -0.093% | -13.4% | 572 |
| GPS@2004-01-02 | GPS | -0.091% | -13.2% | 810 |
| DV@2004-01-02 | ATGE | 0.091% | 13.1% | 1065 |
| PTCT@2013-06-20 | PTCT | 0.083% | 12.0% | 527 |
| STRP@2013-08-01 |  | -0.082% | -11.9% | 322 |
| CDIS@2004-01-02 | HLX | -0.076% | -10.9% | 685 |
| FSLR@2006-11-17 | FSLR | 0.075% | 10.9% | 725 |
| APEI@2007-11-09 | APEI | -0.069% | -10.0% | 579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | HPQ@2004-01-02 | HPQ | -0.09781 | -6.5% | 0.6388% | 9.2% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | -0.04806 | 10.6% | -0.5115% | -7.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00317 | 151.2% | -0.4787% | -6.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00484 | 92.5% | 0.4478% | 6.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00357 | 112.2% | -0.4008% | -5.8% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.00885 | 44.0% | -0.3892% | -5.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00509 | -75.9% | 0.3861% | 5.6% |  |
| 2013-02-08 | NUAN@2004-01-02 | NUAN | 0.01925 | -18.5% | -0.3568% | -5.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00398 | 88.3% | 0.3520% | 5.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00322 | 108.0% | -0.3475% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.32 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **77,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
