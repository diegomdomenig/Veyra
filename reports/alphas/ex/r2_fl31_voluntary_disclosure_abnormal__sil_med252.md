# r2_fl31_voluntary_disclosure_abnormal__sil_med252

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 252 sessions to that filing, 5), for firms with 6+ voluntary 8-Ks on rows t-504 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.97 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 16% / 6% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 1.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.62 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.05 |
| residual Sharpe after momentum and reversal | 0.97 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.54 |
| rank IC x 100 | 0.04 | 0.02 |
| IC t-stat | 0.86 | 0.37 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.16 |
| Sharpe, gross, best-net half-life | 0.86 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.86 | **0.97** | 0.02 | -0.07 | 0.02 |
| unsmoothed (h0) | 0.24 | 0.32 | 0.02 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | -0.05 | -0.02 | 0.07 | -0.26 | 0.03 | 0.12 | -0.01 | 0.09 | 0.02 | -0.04 | 0.01 | -0.10 | -0.05 | 0.09 | 0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | 0.24 | -1.44% | 1.55% | 12.3% |
| 2 | -0.45 | 0.39 | -0.69% | 1.03% | 8.1% |
| 5 | -0.22 | 0.48 | -0.33% | 0.81% | 6.4% |
| 10 | -0.01 | 0.58 | -0.02% | 0.66% | 5.2% |
| 20 | 0.21 | 0.70 | 0.34% | 0.52% | 4.1% |
| 40 | 0.39 | 0.80 | 0.65% | 0.42% | 3.3% |
| 60 | 0.49 | 0.86 | 0.83% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.07 | 0.09 | 0.10 | 0.10 | 0.08 | 0.09 | 0.07 | 0.11 | 0.11 | 0.14 | 0.11 | 0.11 | 0.09 | 0.11 | 0.10 | 0.11 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.40 | 0.02 | -0.29 | -1.67 | 0.40 | 0.02 |
| 2013 | 0.15 | 0.22 | -0.27 | -0.13 | -1.61 | 0.22 | -0.27 |
| 2014 | -0.15 | 1.28 | 0.89 | -1.14 | -2.60 | 1.28 | 0.89 |
| 2015 | -0.04 | -0.65 | -1.06 | 0.07 | -1.15 | -0.65 | -1.06 |
| 2016 | 0.03 | 1.98 | 1.61 | 1.29 | 0.11 | 1.98 | 1.61 |
| 2017 | -0.07 | 0.02 | -0.38 | -0.98 | -2.31 | 0.02 | -0.38 |
| 2018 | 0.27 | 2.41 | 2.02 | 1.70 | 0.59 | 2.41 | 2.02 |
| 2019 | -0.12 | 0.58 | 0.18 | -0.06 | -1.11 | 0.58 | 0.18 |
| 2020 | -0.08 | 1.16 | 0.86 | 0.58 | -0.36 | 1.16 | 0.86 |
| 2021 | 0.29 | 0.88 | 0.55 | 0.70 | -0.24 | 0.88 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.86

- Top 1% of name-days: 61% of the gross P&L (16% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.20% against 1.46%).
- Against the market: long side 0.30% a year (Sharpe 0.22), short side 1.15% (Sharpe 0.75; positive = its names lagged the market); long share 21%. Raw: long 8.17%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.23% | 1.14 | 0.29 |
| mid | 2% | 0.03% | 0.03 | 0.32 |
| high | 13% | 0.19% | 0.19 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.098% | 6.7% | 464 |
| ESPR@2013-06-26 | ESPR | 0.086% | 5.9% | 1609 |
| STRP@2013-08-01 |  | 0.085% | 5.8% | 565 |
| CVNA@2017-04-28 | CVNA | -0.082% | -5.6% | 670 |
| PBYI@2012-10-19 | PBYI | 0.081% | 5.6% | 1951 |
| MARA@2014-07-28 | MARA | 0.068% | 4.7% | 251 |
| SEDG@2015-03-26 | SEDG | -0.067% | -4.6% | 755 |
| LCC@2005-09-27 | AAL | -0.065% | -4.4% | 2516 |
| PETS@2004-01-23 | PETS | -0.062% | -4.3% | 2517 |
| WMS@2014-07-25 | WMS | -0.062% | -4.3% | 1365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00319 | 295.4% | 0.9420% | 6.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00453 | 199.7% | 0.9057% | 6.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00253 | 230.9% | -0.5840% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00266 | 193.5% | -0.5142% | -3.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00407 | 92.5% | -0.3765% | -2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00189 | 140.1% | 0.2645% | 1.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00304 | 86.9% | 0.2643% | 1.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00241 | 106.0% | 0.2556% | 1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00259 | 95.9% | -0.2488% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00203 | 121.7% | 0.2469% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 78% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.31% against 0.37%).
- Against the market: long side -0.63% a year (Sharpe -0.45), short side 0.99% (Sharpe 0.66; positive = its names lagged the market); long share -176%. Raw: long 7.23%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 210% | 0.77% | 0.76 | 0.28 |
| mid | -55% | -0.20% | -0.19 | 0.32 |
| high | -55% | -0.20% | -0.22 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.091% | 24.9% | 1599 |
| MGNX@2013-10-10 | MGNX | 0.086% | 23.3% | 713 |
| NLNK@2011-11-11 | NLNK | -0.075% | -20.4% | 1049 |
| ITCI@2014-01-31 | ITCI | -0.071% | -19.4% | 1595 |
| ZONA@2004-01-02 | RPRX | 0.066% | 18.0% | 674 |
| CVNA@2017-04-28 | CVNA | -0.064% | -17.3% | 670 |
| SM@2004-01-02 | SM | 0.062% | 17.0% | 2307 |
| MTDR@2012-02-02 | MTDR | 0.060% | 16.3% | 1924 |
| ATI@2004-01-02 | ATI | -0.056% | -15.2% | 2290 |
| AQUA@2017-11-02 | AQUA | -0.056% | -15.1% | 523 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00311 | 230.9% | 0.7184% | 19.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00296 | 193.5% | -0.5735% | -15.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00245 | 199.7% | 0.4893% | 13.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00270 | 96.0% | 0.2588% | 7.1% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00329 | 71.9% | 0.2366% | 6.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00264 | -85.4% | -0.2256% | -6.1% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00223 | 99.8% | 0.2229% | 6.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00376 | -57.8% | 0.2171% | 5.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00278 | 77.5% | -0.2158% | -5.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00214 | 95.9% | -0.2049% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.00 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **32,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
