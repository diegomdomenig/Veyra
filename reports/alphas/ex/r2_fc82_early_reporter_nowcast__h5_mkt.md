# r2_fc82_early_reporter_nowcast__h5_mkt

N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; held for the first 5 sessions of the waiting episode only (at most until the release); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.80 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.87 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 20% / 11% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 2.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0142 / 3.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.60% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 27% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.92.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.59 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.59 |
| residual Sharpe after momentum and reversal | 0.80 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.59 |
| rank IC x 100 | 0.35 | 0.38 |
| IC t-stat | 2.68 | 2.82 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.83 |
| Sharpe, gross, best-net half-life | 0.58 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.87 | **0.80** | 0.13 | -0.02 | 0.08 |
| unsmoothed (h0) | 0.65 | 0.62 | 0.11 | -0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.16 | 0.02 | -0.04 | 0.14 | 0.43 | -0.02 | 0.48 | -0.02 | -0.42 | -0.42 | -0.27 | -0.31 | 0.37 | 0.47 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.65 | -0.81% | 2.94% | 23.3% |
| 2 | 0.04 | 0.70 | 0.10% | 1.69% | 13.4% |
| 5 | 0.27 | 0.87 | 0.71% | 1.44% | 11.4% |
| 10 | 0.21 | 0.76 | 0.60% | 1.40% | 11.1% |
| 20 | 0.29 | 0.76 | 0.89% | 1.22% | 9.7% |
| 40 | 0.41 | 0.58 | 1.39% | 0.35% | 2.8% |
| 60 | 0.42 | 0.58 | 1.44% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.26 | 0.21 | 0.22 | 0.18 | 0.17 | 0.36 | 0.42 | 0.35 | 0.34 | 0.27 | 0.23 | 0.30 | 0.34 | 0.33 | 0.35 | 0.18 | 0.19 | 0.16 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.22 | -0.53 | 0.22 | -0.76 | 0.84 | 0.58 |
| 2013 | 0.38 | 1.31 | 0.14 | 1.72 | 0.52 | 1.87 | 1.53 |
| 2014 | 0.16 | -0.31 | -1.14 | 0.27 | -1.11 | 0.06 | -0.22 |
| 2015 | 0.35 | 1.37 | 0.84 | 1.62 | 0.72 | 0.48 | 0.31 |
| 2016 | -0.06 | -0.54 | -1.04 | -0.19 | -0.88 | -1.79 | -1.93 |
| 2017 | 0.67 | 2.30 | 1.59 | 1.06 | -0.04 | 1.85 | 1.68 |
| 2018 | 0.64 | 1.13 | 0.48 | 1.65 | 0.70 | 2.46 | 2.31 |
| 2019 | 0.45 | 3.61 | 2.92 | 0.70 | -0.44 | 0.25 | 0.09 |
| 2020 | 0.97 | 1.84 | 1.39 | 0.34 | -0.32 | 1.70 | 1.56 |
| 2021 | -0.11 | -1.14 | -1.65 | 0.14 | -0.71 | -0.93 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.87

- Top 1% of name-days: 44% of the gross P&L (20% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.21% against 2.26%).
- Against the market: long side 1.41% a year (Sharpe 0.80), short side 0.85% (Sharpe 0.52; positive = its names lagged the market); long share 62%. Raw: long 3.83%, short -1.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.43% | 0.38 | 0.13 |
| mid | 38% | 0.85% | 0.70 | 0.15 |
| high | 43% | 0.98% | 0.68 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAYN@2007-03-20 | HAYN | 0.119% | 5.3% | 870 |
| ATI@2004-01-02 | ATI | 0.105% | 4.6% | 679 |
| OSTK@2004-01-02 | OSTK | 0.092% | 4.1% | 395 |
| EEFT@2004-01-02 | EEFT | -0.091% | -4.0% | 881 |
| SVU@2004-01-02 | SVU | 0.082% | 3.6% | 53 |
| LAD@2004-01-02 | LAD | 0.081% | 3.6% | 604 |
| HNI@2004-01-02 | HNI | -0.073% | -3.2% | 462 |
| SANM@2004-01-02 | SANM | -0.072% | -3.2% | 559 |
| TDW@2004-01-02 | TDW | 0.069% | 3.0% | 399 |
| ATKR@2016-06-10 | ATKR | -0.066% | -2.9% | 456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00792 | 83.0% | 0.6574% | 2.9% |  |
| 2021-01-26 | OSTK@2004-01-02 | OSTK | 0.02227 | 28.2% | 0.6290% | 2.8% |  |
| 2016-01-13 | SVU@2004-01-02 | SVU | -0.04043 | -15.5% | 0.6256% | 2.8% |  |
| 2019-01-22 | AA@2004-01-02 | ARNC | -0.03913 | -16.0% | 0.6253% | 2.8% |  |
| 2014-01-16 | MELI@2007-08-10 | MELI | 0.04652 | 9.9% | 0.4620% | 2.0% |  |
| 2016-01-13 | MHP@2004-01-02 | MHFI | 0.08944 | -4.9% | -0.4385% | -1.9% |  |
| 2020-04-21 | EEFT@2004-01-02 | EEFT | 0.08016 | -5.2% | -0.4148% | -1.8% |  |
| 2018-01-22 | SANM@2004-01-02 | SANM | 0.01758 | -23.6% | -0.4141% | -1.8% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.00922 | 41.7% | 0.3846% | 1.7% |  |
| 2016-01-13 | ANDE@2004-01-02 | ANDE | -0.06633 | -5.3% | 0.3523% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 35% of the gross P&L (22% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.22% against 2.19%).
- Against the market: long side 0.44% a year (Sharpe 0.16), short side 1.76% (Sharpe 0.72; positive = its names lagged the market); long share 20%. Raw: long 2.58%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.50% | 0.25 | 0.09 |
| mid | 31% | 0.67% | 0.38 | 0.09 |
| high | 47% | 1.02% | 0.60 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDW@2004-01-02 | TDW | 0.142% | 6.5% | 106 |
| AMC@2013-12-18 | AMC | 0.138% | 6.3% | 102 |
| ININ@2004-01-02 | ININ | 0.134% | 6.1% | 63 |
| TRHC@2016-09-29 | TRHC | -0.130% | -5.9% | 63 |
| IMPV@2011-11-09 | IMPV | -0.121% | -5.5% | 87 |
| HOME@2016-08-04 | HOME | -0.118% | -5.4% | 41 |
| HTZ@2006-11-16 | HTZ | -0.116% | -5.3% | 90 |
| HAYN@2007-03-20 | HAYN | 0.111% | 5.0% | 154 |
| WPXw@2011-12-12 | WPX | 0.107% | 4.9% | 115 |
| ENDP@2004-01-02 | ENDP | -0.105% | -4.8% | 143 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-06 | IMPV@2011-11-09 | IMPV | 0.05204 | -25.7% | -1.3367% | -6.1% |  |
| 2017-08-09 | FOSL@2004-01-02 | FOSL | -0.04558 | -25.1% | 1.1433% | 5.2% |  |
| 2020-02-27 | HOME@2016-08-04 | HOME | 0.08739 | -12.7% | -1.1136% | -5.1% |  |
| 2020-11-09 | OXM@2004-01-02 | OXM | -0.04377 | 24.7% | -1.0821% | -4.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.01537 | -69.4% | -1.0665% | -4.9% |  |
| 2017-02-24 | RH@2012-11-02 | RH | -0.04072 | 24.4% | -0.9943% | -4.5% |  |
| 2016-11-08 | ACAD@2004-05-27 | ACAD | -0.05769 | 16.7% | -0.9662% | -4.4% |  |
| 2021-02-26 | MGNX@2013-10-10 | MGNX | -0.06673 | 14.3% | -0.9547% | -4.4% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | 0.02390 | -39.2% | -0.9365% | -4.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01055 | 87.7% | -0.9258% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.27 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **90,673**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
