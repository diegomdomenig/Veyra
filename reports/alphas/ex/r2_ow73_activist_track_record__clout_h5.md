# r2_ow73_activist_track_record__clout_h5

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; clout, HOLD 5 (c).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.08 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.05 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -680% / 54% / 890% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -1.88% |
| daily turnover | 11.8% |
| cost-model cost a year | 12.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.03 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.12 | -0.12 |
| residual Sharpe after momentum and reversal | -0.08 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | -0.06 |
| rank IC x 100 | -0.01 | 0.07 |
| IC t-stat | -0.01 | 0.28 |
| P&L t-stat, gross, unsmoothed | -0.36 | -0.39 |
| Sharpe, gross, best-net half-life | -0.03 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.17 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.03 | **-0.08** | -0.03 | 0.16 | 0.01 |
| unsmoothed (h0) | -0.12 | -0.21 | -0.02 | 0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.03 | -0.04 | 0.05 | 0.03 | -0.03 | -0.08 | -0.00 | 0.02 | -0.00 | 0.00 | 0.07 | -0.01 | -0.00 | 0.02 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.12 | -2.98% | 2.12% | 16.8% |
| 2 | -0.38 | -0.12 | -2.87% | 1.84% | 14.6% |
| 5 | -0.25 | -0.03 | -1.88% | 1.49% | 11.8% |
| 10 | -0.55 | -0.38 | -4.15% | 1.05% | 8.4% |
| 20 | -0.85 | -0.69 | -4.96% | 0.69% | 5.4% |
| 40 | -0.53 | -0.35 | -2.17% | 0.49% | 3.9% |
| 60 | -0.52 | -0.33 | -1.95% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.05 | 0.19 | 0.09 | 0.02 | -0.06 | 0.23 | 0.08 | -0.12 | 0.40 | 0.59 | 0.30 | 0.25 | 0.46 | 0.16 | 0.10 | -0.10 | -0.17 | -0.43 | -0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.12 | -1.38 | -1.59 | -1.27 | -1.59 | -1.38 | -1.59 |
| 2013 | 0.78 | -0.62 | -1.01 | 0.87 | 0.41 | -0.62 | -1.01 |
| 2014 | -1.31 | -1.96 | -2.25 | -1.02 | -1.58 | -1.96 | -2.25 |
| 2015 | 1.06 | 0.52 | 0.19 | 0.32 | -0.15 | 0.52 | 0.19 |
| 2016 | -0.62 | 1.26 | 1.11 | 1.23 | 0.93 | 1.26 | 1.11 |
| 2017 | -0.08 | 1.97 | 1.68 | 1.01 | 0.67 | 1.97 | 1.68 |
| 2018 | -0.42 | 0.59 | 0.30 | -0.06 | -0.51 | 0.59 | 0.30 |
| 2019 | -1.77 | -0.46 | -0.68 | -0.73 | -1.07 | -0.46 | -0.68 |
| 2020 | -0.37 | -1.49 | -1.61 | -1.05 | -1.21 | -1.49 | -1.61 |
| 2021 | 2.15 | 1.76 | 1.55 | 0.37 | 0.03 | 1.76 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.03

- Top 1% of name-days: -680% of the gross P&L (54% of the absolute contributions); top 10 names: 890%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.40% against -0.20%).
- Against the market: long side 0.10% a year (Sharpe 0.02), short side -0.33% (Sharpe -0.07; positive = its names lagged the market); long share -43%. Raw: long 7.22%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 649% | -1.31% | -0.29 | 0.21 |
| mid | -301% | 0.61% | 0.11 | 0.26 |
| high | -248% | 0.50% | 0.14 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SWIR@2004-01-02 | SWIR | -0.804% | 399.6% | 1388 |
| PDX@2004-01-02 | MD | -0.801% | 398.1% | 1875 |
| IDTI@2004-01-02 | IDTI | -0.608% | 302.6% | 1451 |
| FMI@2013-09-25 | FMI | -0.543% | 270.1% | 661 |
| CSTR@2004-01-02 |  | 0.514% | -255.8% | 942 |
| PRSP@2018-06-01 |  | -0.502% | 249.7% | 323 |
| NSI@2004-05-11 |  | 0.500% | -248.9% | 1451 |
| AMHC@2004-01-02 | TVTY | 0.450% | -223.7% | 1875 |
| CZR@2012-02-08 | CZR | 0.435% | -216.4% | 1421 |
| HAWK@2013-04-19 |  | -0.432% | 214.7% | 838 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.26093 | 24.4% | 6.3570% | -316.5% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | -0.25980 | 19.9% | -5.1785% | 257.8% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | -0.20103 | 22.6% | -4.5499% | 226.5% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | -0.24419 | -15.7% | 3.8358% | -191.0% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.19598 | 17.3% | 3.3865% | -168.6% |  |
| 2012-05-01 | IDTI@2004-01-02 | IDTI | 0.33812 | -9.5% | -3.2190% | 160.3% |  |
| 2019-05-23 | CRZO@2004-01-02 | CRZO | -0.32226 | -9.7% | 3.1414% | -156.4% |  |
| 2019-05-08 | CRZO@2004-01-02 | CRZO | -0.32087 | 8.5% | -2.7387% | 136.4% |  |
| 2014-09-25 | HAWK@2013-04-19 | HAWK | -0.30921 | 8.5% | -2.6424% | 131.6% |  |
| 2021-12-06 | COUP@2014-03-07 | QUOT | 0.30173 | 8.6% | 2.6019% | -129.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 33% of the gross P&L (55% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.92% against -0.77%).
- Against the market: long side -1.93% a year (Sharpe -0.32), short side 1.11% (Sharpe 0.25; positive = its names lagged the market); long share 235%. Raw: long -0.13%, short -0.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | -0.03% | -0.01 | 0.10 |
| mid | 233% | -1.80% | -0.37 | 0.12 |
| high | -138% | 1.06% | 0.30 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.106% | 143.7% | 885 |
| BWLD@2004-01-02 |  | 0.460% | -59.9% | 571 |
| MGLN@2004-01-06 | MGLN | -0.433% | 56.4% | 885 |
| FMI@2013-09-25 | FMI | -0.381% | 49.5% | 301 |
| GDI@2004-01-02 |  | 0.368% | -47.8% | 138 |
| LPSN@2004-01-02 | LPSN | 0.352% | -45.8% | 885 |
| DK@2006-05-04 | DK | 0.335% | -43.6% | 885 |
| SWIR@2004-01-02 | SWIR | -0.333% | 43.3% | 651 |
| ACHC@2011-11-01 | ACHC | -0.332% | 43.1% | 801 |
| CZR@2012-02-08 | CZR | 0.327% | -42.5% | 680 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 97.1% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32374 | 17.3% | 5.5942% | -72.8% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | -0.25980 | 19.9% | -5.1785% | 67.4% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | -0.24503 | -15.7% | 3.8490% | -50.1% |  |
| 2012-07-16 | GDI@2004-01-02 | GDI | -0.44481 | -8.6% | 3.8430% | -50.0% |  |
| 2017-02-07 | FMI@2013-09-25 | FMI | -0.30903 | 12.3% | -3.8035% | 49.5% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | -48.4% |  |
| 2020-03-23 | DK@2006-05-04 | DK | -0.30304 | -11.9% | 3.6172% | -47.1% |  |
| 2017-03-01 | TRCO@2014-12-05 | TRCO | 0.40349 | 8.3% | 3.3429% | -43.5% |  |
| 2018-02-08 | TOH@2007-10-08 | REN | -0.31625 | -9.4% | 2.9785% | -38.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.06 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **64,584**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
