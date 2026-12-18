# r2_al62_tech_peer_momentum__ctrl_ind

AL62 control: industry momentum, the company's 2-digit SIC mean return summed over rows t-21 .. t-1, on AL62's E, market-neutralised (industry neutralisation would remove it).

Family AL, catalogue idea AL62; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.11 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 13% / 18% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.34 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / -0.88% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 34% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.95.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | -0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.29 |
| residual Sharpe after momentum and reversal | -0.09 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | -0.07 |
| rank IC x 100 | -0.28 | -0.37 |
| IC t-stat | -1.34 | -1.56 |
| P&L t-stat, gross, unsmoothed | -0.90 | -0.98 |
| Sharpe, gross, best-net half-life | 0.15 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.09** | 0.45 | -0.09 | 0.38 |
| unsmoothed (h0) | -0.28 | -0.06 | 0.06 | -0.33 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | 0.13 | 0.07 | -0.05 | -0.05 | 0.51 | 0.11 | 0.23 | 0.14 | -0.29 | -0.27 | -0.28 | -0.21 | 0.20 | 0.35 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | -0.28 | -5.53% | 4.17% | 33.1% |
| 2 | -0.92 | -0.38 | -3.69% | 1.93% | 15.3% |
| 5 | -0.86 | -0.45 | -3.46% | 1.39% | 11.1% |
| 10 | -0.75 | -0.41 | -3.00% | 1.12% | 8.9% |
| 20 | -0.50 | -0.22 | -2.02% | 0.89% | 7.1% |
| 40 | -0.21 | 0.02 | -0.88% | 0.69% | 5.5% |
| 60 | -0.06 | 0.15 | -0.24% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.30 | -0.35 | -0.39 | -0.44 | -0.35 | -0.27 | -0.34 | -0.45 | -0.48 | -0.44 | -0.37 | -0.29 | -0.28 | -0.26 | -0.17 | -0.01 | 0.06 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.45 | 0.22 | 1.08 | -0.26 | 0.45 | 0.22 |
| 2013 | -0.17 | 1.24 | 0.90 | 0.42 | -1.58 | 1.24 | 0.90 |
| 2014 | -0.12 | 0.41 | 0.12 | 0.43 | -0.72 | 0.41 | 0.12 |
| 2015 | -0.13 | 0.71 | 0.53 | -0.06 | -1.08 | 0.71 | 0.53 |
| 2016 | -0.89 | -0.51 | -0.76 | -1.00 | -1.98 | -0.51 | -0.76 |
| 2017 | -0.28 | -1.19 | -1.44 | -0.79 | -2.03 | -1.19 | -1.44 |
| 2018 | -0.31 | 1.01 | 0.80 | -0.20 | -1.49 | 1.01 | 0.80 |
| 2019 | -0.71 | -0.75 | -0.97 | -1.06 | -2.06 | -0.75 | -0.97 |
| 2020 | 0.00 | 0.53 | 0.39 | -0.10 | -0.89 | 0.53 | 0.39 |
| 2021 | -0.62 | -0.28 | -0.46 | -0.76 | -1.92 | -0.28 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -100% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.45% against 0.61%).
- Against the market: long side 1.49% a year (Sharpe 0.43), short side -0.88% (Sharpe -0.37; positive = its names lagged the market); long share 243%. Raw: long 9.35%, short -8.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72% | -0.44% | -0.28 | 0.25 |
| mid | 99% | 0.61% | 0.33 | 0.29 |
| high | 73% | 0.44% | 0.19 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | -0.090% | -14.7% | 1342 |
| NBR@2004-01-02 | NBR | -0.089% | -14.6% | 674 |
| PDC@2004-01-05 | PES | 0.085% | 14.0% | 817 |
| ROKU@2017-09-28 | ROKU | -0.076% | -12.5% | 819 |
| SIG@2004-11-16 | SIG | 0.073% | 11.9% | 603 |
| SEDG@2015-03-26 | SEDG | 0.072% | 11.8% | 1449 |
| MODI@2004-01-02 | MOD | 0.072% | 11.8% | 2025 |
| ENPH@2012-03-30 | ENPH | 0.071% | 11.6% | 989 |
| ARWR@2004-09-03 | ARWR | -0.071% | -11.5% | 1387 |
| TSLA@2010-06-29 | TSLA | 0.065% | 10.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00654 | 68.6% | 0.4484% | 7.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00462 | 86.9% | 0.4009% | 6.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00423 | 76.3% | 0.3227% | 5.3% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | 0.00701 | 45.2% | 0.3170% | 5.2% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00521 | 59.9% | -0.3121% | -5.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00135 | 230.9% | 0.3113% | 5.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00346 | 87.3% | -0.3019% | -4.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00264 | 112.2% | 0.2966% | 4.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00236 | 120.1% | -0.2830% | -4.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00277 | 101.1% | -0.2799% | -4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: -1% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.15% against -1.12%).
- Against the market: long side 0.60% a year (Sharpe 0.20), short side -1.74% (Sharpe -0.64; positive = its names lagged the market); long share -53%. Raw: long 8.48%, short -9.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.33% | -0.22 | 0.24 |
| mid | 5% | -0.06% | -0.03 | 0.28 |
| high | 65% | -0.72% | -0.35 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.086% | 7.7% | 1742 |
| WATT@2014-03-28 | WATT | -0.067% | 6.0% | 669 |
| ITCI@2014-01-31 | ITCI | 0.062% | -5.5% | 1595 |
| MNTA@2004-06-22 |  | -0.061% | 5.5% | 2211 |
| IDCC@2004-01-02 | IDCC | 0.057% | -5.1% | 2517 |
| AVII@2004-01-02 | SRPT | 0.056% | -5.0% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.056% | 5.0% | 1911 |
| PSXw@2012-04-12 | PSX | 0.055% | -4.9% | 2206 |
| HAL@2004-01-02 | HAL | 0.053% | -4.7% | 2517 |
| ACMR@2017-11-03 | ACMR | -0.052% | 4.7% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00196 | 295.4% | -0.5781% | 5.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00197 | 193.5% | 0.3804% | -3.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00455 | 68.6% | 0.3121% | -2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00232 | 120.1% | -0.2782% | 2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00157 | 170.8% | 0.2685% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00138 | 168.1% | -0.2318% | 2.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00245 | 83.4% | -0.2047% | 1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00170 | 119.6% | 0.2036% | -1.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00224 | 87.7% | 0.1966% | -1.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00254 | 76.2% | -0.1934% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.18 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **54,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
