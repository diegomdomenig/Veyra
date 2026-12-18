# r2_ps55_rev_gate_illiq_shock__gate

The gate term alone: -Z_3 * I (the thesis's test).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 3.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.40 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -2.10 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 12.2% |
| cost-model cost a year | 4.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.12 | 1.01 |
| residual Sharpe after momentum and reversal | 1.20 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.99 |
| rank IC x 100 | 0.18 | 0.17 |
| IC t-stat | 3.95 | 3.36 |
| P&L t-stat, gross, unsmoothed | 3.68 | 3.32 |
| Sharpe, gross, best-net half-life | 0.62 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.12 | **1.20** | -0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | 1.12 | 1.20 | -0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.12 | 0.14 | -0.04 | -0.00 | -0.03 | 0.33 | 0.14 | 0.04 | 0.17 | -0.11 | -0.12 | -0.10 | -0.10 | 0.06 | 0.18 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.40 | 1.12 | -10.06% | 11.00% | 87.3% |
| 2 | -5.06 | 0.81 | -5.87% | 6.56% | 52.0% |
| 5 | -3.31 | 0.63 | -4.00% | 4.51% | 35.8% |
| 10 | -2.26 | 0.55 | -2.86% | 3.31% | 26.2% |
| 20 | -1.40 | 0.54 | -1.92% | 2.42% | 19.2% |
| 40 | -0.73 | 0.60 | -1.12% | 1.79% | 14.2% |
| 60 | -0.45 | 0.62 | -0.75% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.07 | 0.07 | 0.00 | -0.01 | 0.01 | -0.02 | -0.04 | -0.09 | -0.02 | -0.05 | -0.01 | -0.07 | -0.04 | 0.05 | 0.05 | 0.02 | 0.04 | 0.02 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.48 | -10.54 | 1.48 | -10.54 | 0.84 | -0.01 |
| 2013 | 0.33 | 1.91 | -11.29 | 1.91 | -11.29 | 0.24 | -1.31 |
| 2014 | 0.21 | 0.51 | -12.16 | 0.51 | -12.16 | 1.29 | 0.42 |
| 2015 | -0.07 | -0.40 | -12.03 | -0.40 | -12.03 | -0.55 | -1.82 |
| 2016 | 0.37 | 1.22 | -9.20 | 1.22 | -9.20 | 2.18 | 0.87 |
| 2017 | 0.12 | 1.91 | -11.25 | 1.91 | -11.25 | 0.24 | -1.15 |
| 2018 | 0.16 | 2.10 | -9.85 | 2.10 | -9.85 | 1.86 | 0.58 |
| 2019 | 0.21 | 1.95 | -9.97 | 1.95 | -9.97 | -0.80 | -2.03 |
| 2020 | 0.08 | 1.01 | -5.96 | 1.01 | -5.96 | 0.27 | -0.61 |
| 2021 | 0.03 | 0.34 | -8.04 | 0.34 | -8.04 | 0.61 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.12

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.13% against 1.19%).
- Against the market: long side 0.72% a year (Sharpe 1.10), short side 0.47% (Sharpe 0.75; positive = its names lagged the market); long share 61%. Raw: long 8.61%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.36% | 0.52 | 0.34 |
| mid | 41% | 0.49% | 0.71 | 0.33 |
| high | 29% | 0.35% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.043% | -3.6% | 1595 |
| AVII@2004-01-02 | SRPT | 0.037% | 3.1% | 2323 |
| MAXR@2017-10-10 | MAXR | 0.030% | 2.5% | 756 |
| AVAN@2008-04-07 | CLDX | 0.029% | 2.5% | 921 |
| SGMS@2004-01-02 | SGMS | 0.029% | 2.4% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.029% | 2.4% | 1319 |
| OLG@2004-01-02 | BRS | -0.027% | -2.3% | 1742 |
| ICPT@2012-10-11 | ICPT | 0.027% | 2.2% | 2009 |
| SIG@2004-11-16 | SIG | -0.027% | -2.2% | 2517 |
| BCEI@2011-12-15 |  | 0.025% | 2.1% | 1572 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00092 | 281.1% | 0.2576% | 2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00077 | 295.4% | -0.2263% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1897% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00094 | 199.7% | 0.1877% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00100 | 168.1% | 0.1685% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1515% | 1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00093 | 140.1% | -0.1309% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1300% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1298% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00106 | 99.8% | -0.1054% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.16 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **56,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
