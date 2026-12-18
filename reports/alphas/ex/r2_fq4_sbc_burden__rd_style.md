# r2_fq4_sbc_burden__rd_style

__style with R&D intensity, gross profit / assets and CFO / assets added to the regressors (stock pay net of the intangible investment it comes with).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.68** |
| Sharpe, gross, unsmoothed | -0.74 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.58 / -0.63 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.74 / -0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 12% / -5% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.56 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -2.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.99 |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -1.66% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -1.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.68 | -0.50 |
| best-gross half-life | 10 | 40 |
| Sharpe, gross, unsmoothed | -0.74 | -0.64 |
| residual Sharpe after momentum and reversal | -0.58 | -0.38 |
| Sharpe, gross, returns clipped at ±30% | -0.74 | -0.48 |
| rank IC x 100 | -0.23 | -0.00 |
| IC t-stat | -2.56 | -0.04 |
| P&L t-stat, gross, unsmoothed | -2.30 | -1.98 |
| Sharpe, gross, best-net half-life | -0.68 | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.72 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.68 | **-0.58** | -0.09 | -0.01 | 0.06 |
| unsmoothed (h0) | -0.74 | -0.63 | -0.09 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.00 | -0.18 | -0.05 | -0.05 | -0.13 | -0.20 | 0.02 | -0.15 | 0.03 | 0.29 | 0.23 | 0.24 | 0.31 | -0.15 | 0.21 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | -0.74 | -1.92% | 0.44% | 3.5% |
| 2 | -1.09 | -0.75 | -1.82% | 0.31% | 2.5% |
| 5 | -1.04 | -0.72 | -1.74% | 0.29% | 2.3% |
| 10 | -0.99 | -0.68 | -1.67% | 0.27% | 2.2% |
| 20 | -1.00 | -0.69 | -1.68% | 0.26% | 2.1% |
| 40 | -0.98 | -0.68 | -1.66% | 0.26% | 2.0% |
| 60 | -1.00 | -0.70 | -1.68% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.23 | -0.23 | -0.23 | -0.23 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.21 | -0.21 | -0.21 | -0.22 | -0.20 | -0.21 | -0.21 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.10 | -0.47 | -0.20 | -0.71 | -0.22 | -0.58 |
| 2013 | -0.20 | -0.75 | -1.14 | -0.90 | -1.43 | -0.70 | -1.08 |
| 2014 | -0.66 | -1.72 | -2.11 | -2.01 | -2.54 | -1.73 | -2.10 |
| 2015 | -0.41 | -1.19 | -1.50 | -1.27 | -1.68 | -1.26 | -1.57 |
| 2016 | 0.00 | 0.59 | 0.28 | 0.75 | 0.35 | 0.57 | 0.27 |
| 2017 | -0.19 | 0.13 | -0.19 | 0.18 | -0.25 | 0.06 | -0.27 |
| 2018 | -0.58 | -2.22 | -2.53 | -2.23 | -2.65 | -2.15 | -2.46 |
| 2019 | -0.17 | -1.35 | -1.66 | -1.34 | -1.75 | -1.34 | -1.65 |
| 2020 | -0.19 | -0.44 | -0.68 | -0.53 | -0.83 | -0.49 | -0.71 |
| 2021 | 0.08 | -0.27 | -0.59 | -0.41 | -0.81 | -0.10 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.68

- Top 1% of name-days: -22% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.74 (return a year -1.21% against -1.15%).
- Against the market: long side 0.28% a year (Sharpe 0.20), short side -1.43% (Sharpe -1.10; positive = its names lagged the market); long share -25%. Raw: long 8.15%, short -9.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | 0.11% | 0.11 | 0.35 |
| mid | 32% | -0.37% | -0.41 | 0.33 |
| high | 78% | -0.89% | -0.96 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.092% | -8.0% | 2378 |
| UBNT@2011-10-14 | UI | 0.089% | -7.7% | 2307 |
| STRP@2013-08-01 |  | 0.085% | -7.4% | 565 |
| TSLA@2010-06-29 | TSLA | -0.081% | 7.1% | 2478 |
| AMZN@2004-01-02 | AMZN | -0.079% | 6.9% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.070% | -6.1% | 336 |
| GME@2004-01-02 | GME | 0.067% | -5.9% | 2285 |
| WMS@2014-07-25 | WMS | -0.064% | 5.6% | 1450 |
| W@2014-10-02 | W | -0.062% | 5.4% | 1574 |
| COST@2004-01-02 | COST | -0.059% | 5.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00248 | 151.2% | 0.3751% | -3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00171 | 134.8% | 0.2312% | -2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00182 | 114.4% | 0.2081% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00140 | 146.0% | 0.2048% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00171 | 112.4% | 0.1925% | -1.7% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00290 | 58.6% | 0.1700% | -1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00159 | 103.9% | 0.1656% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00172 | 92.7% | 0.1595% | -1.4% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00329 | 48.3% | 0.1590% | -1.4% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00215 | -72.3% | -0.1556% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.74

- Top 1% of name-days: -14% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -0.79 (return a year -1.29% against -1.24%).
- Against the market: long side 0.23% a year (Sharpe 0.16), short side -1.47% (Sharpe -1.12; positive = its names lagged the market); long share -18%. Raw: long 8.11%, short -9.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | 0.08% | 0.07 | 0.35 |
| mid | 33% | -0.40% | -0.45 | 0.33 |
| high | 74% | -0.91% | -0.97 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.095% | -7.7% | 565 |
| UBNT@2011-10-14 | UI | 0.088% | -7.1% | 2307 |
| SGMS@2004-01-02 | SGMS | 0.084% | -6.8% | 2358 |
| TSLA@2010-06-29 | TSLA | -0.084% | 6.8% | 2478 |
| AMZN@2004-01-02 | AMZN | -0.079% | 6.4% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.061% | -5.0% | 333 |
| WMS@2014-07-25 | WMS | -0.061% | 4.9% | 1450 |
| W@2014-10-02 | W | -0.061% | 4.9% | 1574 |
| COST@2004-01-02 | COST | -0.059% | 4.7% | 2517 |
| HEES@2006-01-31 | HEES | 0.058% | -4.7% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00242 | 151.2% | 0.3663% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00165 | 146.0% | 0.2404% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00177 | 134.8% | 0.2390% | -1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00185 | 114.4% | 0.2110% | -1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00167 | 112.4% | 0.1873% | -1.5% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00282 | 58.6% | 0.1650% | -1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00175 | 92.7% | 0.1626% | -1.3% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00209 | -72.3% | -0.1511% | 1.2% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00312 | 48.3% | 0.1505% | -1.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00151 | 98.0% | -0.1481% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.03 | -0.49 |

## Trials

Trials in this window, every evaluation counted: **20,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
