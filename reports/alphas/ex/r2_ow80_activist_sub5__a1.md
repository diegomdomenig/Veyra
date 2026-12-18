# r2_ow80_activist_sub5__a1

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A(t): at least 1 subject, any 13D intent.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.20 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.04 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2402% / 18% / -394% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -3.00 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0056 / -3.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.08 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.37 | -0.20 |
| residual Sharpe after momentum and reversal | -0.20 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.11 |
| rank IC x 100 | -0.35 | -0.18 |
| IC t-stat | -3.00 | -1.49 |
| P&L t-stat, gross, unsmoothed | -1.14 | -0.62 |
| Sharpe, gross, best-net half-life | -0.07 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.06 | **-0.20** | -0.01 | 0.09 | 0.04 |
| unsmoothed (h0) | -0.37 | -0.46 | 0.00 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | 0.03 | 0.05 | -0.09 | 0.29 | -0.08 | -0.23 | 0.03 | 0.01 | -0.14 | 0.05 | -0.04 | 0.16 | 0.11 | 0.21 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.37 | -1.30% | 0.44% | 3.5% |
| 2 | -0.76 | -0.38 | -1.27% | 0.39% | 3.1% |
| 5 | -0.72 | -0.35 | -1.20% | 0.36% | 2.9% |
| 10 | -0.63 | -0.28 | -1.06% | 0.34% | 2.7% |
| 20 | -0.49 | -0.15 | -0.82% | 0.32% | 2.5% |
| 40 | -0.39 | -0.06 | -0.65% | 0.29% | 2.3% |
| 60 | -0.39 | -0.07 | -0.65% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.36 | -0.37 | -0.37 | -0.37 | -0.38 | -0.36 | -0.38 | -0.39 | -0.37 | -0.37 | -0.36 | -0.37 | -0.38 | -0.37 | -0.35 | -0.35 | -0.36 | -0.36 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.28 | 0.88 | 1.29 | 0.80 | 1.33 | 0.93 |
| 2013 | -0.27 | 1.14 | 0.74 | 0.89 | 0.40 | 1.07 | 0.67 |
| 2014 | -0.64 | 0.27 | -0.12 | -0.82 | -1.30 | 0.39 | -0.01 |
| 2015 | -0.52 | -1.72 | -2.06 | -2.05 | -2.47 | -1.78 | -2.12 |
| 2016 | 0.14 | -0.83 | -1.17 | -1.70 | -2.11 | -0.99 | -1.32 |
| 2017 | -0.52 | 0.28 | -0.09 | -0.21 | -0.66 | 0.45 | 0.09 |
| 2018 | -0.81 | 0.39 | 0.02 | -0.28 | -0.75 | 0.46 | 0.10 |
| 2019 | -0.27 | 0.88 | 0.52 | 0.26 | -0.16 | 0.86 | 0.51 |
| 2020 | -0.58 | -0.01 | -0.25 | 0.09 | -0.22 | -0.05 | -0.28 |
| 2021 | -0.02 | -1.40 | -1.70 | -0.95 | -1.33 | -1.38 | -1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.06

- Top 1% of name-days: -2402% of the gross P&L (18% of the absolute contributions); top 10 names: -394%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.06% against -0.10%).
- Against the market: long side 0.33% a year (Sharpe 0.19), short side -0.40% (Sharpe -0.49; positive = its names lagged the market); long share -438%. Raw: long 8.17%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 856% | -0.88% | -0.65 | 0.25 |
| mid | -672% | 0.69% | 0.65 | 0.33 |
| high | -84% | 0.09% | 0.07 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | 0.096% | -93.6% | 691 |
| HZNP@2011-07-28 | HZNP | 0.083% | -81.0% | 2016 |
| BLDR@2005-06-22 | BLDR | 0.065% | -63.4% | 1595 |
| PBYI@2012-10-19 | PBYI | -0.059% | 57.4% | 1951 |
| TWLO@2016-06-23 | TWLO | 0.056% | -54.3% | 1133 |
| MYOK@2015-10-29 |  | 0.056% | -54.2% | 797 |
| EXPE@2005-08-09 | EXPE | 0.056% | -54.1% | 2517 |
| WFR@2004-01-02 | SUNE | -0.055% | 53.0% | 671 |
| ALLY@2014-04-10 | ALLY | 0.054% | -52.9% | 1701 |
| PMTC@2004-01-02 | PTC | 0.052% | -50.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00329 | 170.8% | 0.5621% | -54.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00334 | 110.5% | 0.3687% | -35.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00345 | 82.2% | 0.2833% | -27.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00185 | 146.0% | 0.2706% | -26.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00292 | 87.7% | 0.2561% | -24.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00352 | -72.0% | -0.2533% | 24.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00270 | 92.8% | 0.2501% | -24.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00247 | 86.9% | 0.2150% | -20.9% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00316 | -65.9% | -0.2078% | 20.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00246 | 81.6% | 0.2003% | -19.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: -402% of the gross P&L (20% of the absolute contributions); top 10 names: -89%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -0.54% against -0.62%).
- Against the market: long side -0.10% a year (Sharpe -0.06), short side -0.49% (Sharpe -0.55; positive = its names lagged the market); long share 17%. Raw: long 7.74%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 160% | -0.99% | -0.69 | 0.24 |
| mid | -72% | 0.44% | 0.37 | 0.33 |
| high | 12% | -0.07% | -0.07 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HZNP@2011-07-28 | HZNP | 0.097% | -15.8% | 2016 |
| THC@2004-01-02 | THC | 0.085% | -13.8% | 2472 |
| ITMN@2004-01-02 |  | 0.084% | -13.6% | 691 |
| PBYI@2012-10-19 | PBYI | -0.080% | 12.9% | 1951 |
| BLDR@2005-06-22 | BLDR | 0.075% | -12.2% | 1595 |
| RUBI@2014-04-02 | MGNI | 0.072% | -11.8% | 944 |
| MYOK@2015-10-29 |  | 0.055% | -8.9% | 797 |
| FOLD@2007-05-31 | FOLD | 0.055% | -8.9% | 1783 |
| TWLO@2016-06-23 | TWLO | 0.053% | -8.5% | 1133 |
| EXPE@2005-08-09 | EXPE | 0.052% | -8.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00304 | 170.8% | 0.5191% | -8.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00311 | 110.5% | 0.3440% | -5.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00276 | 103.9% | 0.2869% | -4.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00307 | 87.7% | 0.2695% | -4.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00319 | 82.2% | 0.2621% | -4.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00301 | -86.4% | -0.2599% | 4.2% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00253 | 98.0% | 0.2478% | -4.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00315 | 76.6% | 0.2409% | -3.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00253 | 92.8% | 0.2351% | -3.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00303 | -73.5% | -0.2226% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.17 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **70,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
