# r2_ps42_extreme_day_info_split__1530_news

Validation, not a bar alpha: __1530 with info = the Benzinga news flag (a non-LIST article known by 15:30 for day t, in the close-to-close window for full days): the upper bound of the bar classifier.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.28 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.75 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 15% / -26% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.75 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.22 | 0.12 |
| residual Sharpe after momentum and reversal | 0.28 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.83 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 1.56 | 1.53 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.41 |
| Sharpe, gross, best-net half-life | 0.64 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.66 | **0.28** | 0.17 | 0.17 | 0.28 |
| unsmoothed (h0) | 0.22 | 0.05 | 0.18 | 0.29 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.00 | 0.08 | -0.03 | 0.02 | 0.04 | 0.42 | -0.34 | 0.21 | 0.06 | -0.16 | -0.08 | 0.00 | -0.06 | 0.19 | 0.32 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.22 | -8.88% | 10.12% | 80.3% |
| 2 | -0.89 | 0.29 | -3.72% | 4.67% | 37.1% |
| 5 | -0.67 | 0.29 | -1.99% | 2.60% | 20.6% |
| 10 | -0.27 | 0.52 | -0.61% | 1.56% | 12.4% |
| 20 | 0.02 | 0.63 | 0.04% | 0.97% | 7.7% |
| 40 | 0.18 | 0.66 | 0.34% | 0.67% | 5.3% |
| 60 | 0.21 | 0.64 | 0.42% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.14 | 0.17 | 0.23 | 0.21 | 0.17 | 0.12 | 0.12 | 0.13 | 0.09 | 0.13 | 0.13 | 0.07 | 0.06 | 0.05 | 0.05 | 0.01 | -0.03 | -0.09 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.04 | -0.62 | 0.15 | -1.85 | 0.22 | -0.35 |
| 2013 | 0.27 | 1.18 | 0.42 | 2.75 | 0.35 | 0.89 | 0.24 |
| 2014 | -0.06 | -0.10 | -0.73 | -0.56 | -2.42 | -0.23 | -0.79 |
| 2015 | 0.12 | 1.24 | 0.59 | -0.28 | -1.93 | 1.31 | 0.73 |
| 2016 | -0.09 | 0.22 | -0.41 | -0.06 | -1.51 | -0.14 | -0.68 |
| 2017 | 0.19 | 1.80 | 1.20 | 0.94 | -0.68 | 1.93 | 1.43 |
| 2018 | 0.00 | 0.67 | 0.06 | -0.41 | -2.45 | 0.66 | 0.15 |
| 2019 | 0.11 | -0.09 | -0.62 | 0.45 | -1.32 | -0.10 | -0.57 |
| 2020 | -0.19 | 0.39 | 0.13 | -0.48 | -1.45 | 0.47 | 0.22 |
| 2021 | 0.50 | 1.84 | 1.44 | 0.66 | -0.57 | 1.72 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.66

- Top 1% of name-days: -26% of the gross P&L (15% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.38% against 1.26%).
- Against the market: long side 0.98% a year (Sharpe 0.73), short side 0.30% (Sharpe 0.25; positive = its names lagged the market); long share 77%. Raw: long 8.84%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.56% | 0.50 | 0.33 |
| mid | 35% | 0.45% | 0.45 | 0.34 |
| high | 20% | 0.25% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.077% | -6.1% | 2326 |
| PBYI@2012-10-19 | PBYI | -0.076% | -6.0% | 1886 |
| NTLA@2016-05-06 | NTLA | 0.064% | 5.1% | 1048 |
| CCw@2015-06-19 | CC | -0.061% | -4.9% | 1383 |
| IPOC@2020-06-12 | CLOV | -0.059% | -4.7% | 124 |
| MSTR@2004-01-02 | MSTR | -0.051% | -4.0% | 2517 |
| SOLR@2008-07-24 |  | 0.043% | 3.5% | 472 |
| BE@2018-07-25 | BE | -0.037% | -3.0% | 539 |
| VSTO@2015-02-10 | VSTO | -0.037% | -2.9% | 1357 |
| DTIL@2019-03-28 | DTIL | -0.036% | -2.9% | 440 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00632 | 85.8% | -0.5425% | -4.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00179 | 295.4% | -0.5288% | -4.2% |  |
| 2017-11-02 | NTLA@2016-05-06 | NTLA | -0.02747 | -17.6% | 0.4821% | 3.8% |  |
| 2021-08-05 | ANVS@2020-01-29 | ANVS | 0.02684 | 15.9% | 0.4275% | 3.4% |  |
| 2021-08-03 | ANVS@2020-01-29 | ANVS | 0.04559 | -9.2% | -0.4194% | -3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00190 | 172.2% | -0.3269% | -2.6% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.02496 | -11.1% | 0.2780% | 2.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01276 | -21.1% | 0.2687% | 2.1% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01299 | -19.1% | 0.2487% | 2.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00310 | 74.6% | -0.2310% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -50% of the gross P&L (17% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.65% against 1.49%).
- Against the market: long side -2.68% a year (Sharpe -0.51), short side 4.17% (Sharpe 0.81; positive = its names lagged the market); long share -180%. Raw: long 4.67%, short -3.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -60% | -0.89% | -0.22 | 0.33 |
| mid | 0% | 0.01% | 0.00 | 0.33 |
| high | 159% | 2.37% | 0.76 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.303% | 20.3% | 59 |
| WVE@2015-11-11 | WVE | -0.254% | -17.1% | 74 |
| CYRX@2015-07-24 | CYRX | 0.253% | 17.0% | 50 |
| BBIO@2019-06-27 | BBIO | -0.250% | -16.8% | 15 |
| IPOC@2020-06-12 | CLOV | -0.244% | -16.4% | 7 |
| AVN@2004-01-02 | AVNR | -0.237% | -15.9% | 15 |
| SAGE@2014-07-18 | SAGE | -0.222% | -14.9% | 133 |
| ICPT@2012-10-11 | ICPT | 0.210% | 14.1% | 177 |
| AKN@2004-11-24 | AKRX | -0.210% | -14.1% | 160 |
| CCJ@2004-01-02 | CCJ | -0.201% | -13.5% | 216 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03695 | 73.9% | 2.7290% | 18.3% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.06525 | -38.4% | -2.5048% | -16.8% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.07522 | 27.9% | 2.1020% | 14.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.02403 | 85.8% | -2.0625% | -13.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02710 | 74.1% | 2.0092% | 13.5% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.05692 | 33.2% | 1.8902% | 12.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.02149 | 85.3% | -1.8335% | -12.3% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.10424 | 14.8% | -1.5448% | -10.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01448 | 99.8% | -1.4454% | -9.7% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.01889 | 72.0% | 1.3603% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.13 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **36,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
