# r2_nw7_large_move_no_news_reversal__z3

As main with |z[k]| >= 3 (variant c).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.34** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.07 / -0.71 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.41 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 20% / -22% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.20 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 0.84% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.35 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.40 | -0.43 |
| residual Sharpe after momentum and reversal | 0.07 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.40 |
| rank IC x 100 | 0.12 | 0.15 |
| IC t-stat | 2.10 | 2.08 |
| P&L t-stat, gross, unsmoothed | -1.20 | -1.34 |
| Sharpe, gross, best-net half-life | 0.34 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.10 |
| best-net half-life | 40 | 60 |
| style R² | 0.26 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.34 | **0.07** | -0.05 | 0.24 | 0.17 |
| unsmoothed (h0) | -0.40 | -0.71 | 0.06 | 0.61 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.16 | -0.03 | -0.09 | 0.04 | 0.16 | -0.11 | -0.40 | 0.07 | -0.11 | 0.03 | 0.12 | 0.17 | 0.13 | 0.08 | 0.26 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | -0.40 | -9.33% | 6.30% | 50.0% |
| 2 | -0.75 | -0.11 | -4.22% | 3.35% | 26.6% |
| 5 | -0.49 | 0.06 | -2.12% | 2.13% | 16.9% |
| 10 | -0.28 | 0.19 | -1.01% | 1.43% | 11.4% |
| 20 | -0.18 | 0.22 | -0.51% | 0.91% | 7.2% |
| 40 | -0.04 | 0.34 | -0.09% | 0.59% | 4.7% |
| 60 | -0.05 | 0.31 | -0.10% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.10 | 0.11 | 0.08 | 0.11 | 0.10 | 0.14 | 0.07 | 0.10 | 0.12 | 0.13 | 0.05 | 0.03 | 0.05 | 0.02 | 0.02 | 0.06 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.91 | -1.40 | -0.05 | -1.35 | -0.91 | -1.40 |
| 2013 | -0.07 | -1.17 | -1.70 | -1.79 | -3.23 | -1.17 | -1.70 |
| 2014 | -0.02 | -0.60 | -1.03 | -1.11 | -1.98 | -0.60 | -1.03 |
| 2015 | 0.11 | 1.36 | 0.98 | 0.56 | -0.44 | 1.36 | 0.98 |
| 2016 | 0.17 | 0.04 | -0.43 | -0.14 | -1.30 | 0.04 | -0.43 |
| 2017 | 0.16 | 0.66 | 0.22 | -0.89 | -2.06 | 0.66 | 0.22 |
| 2018 | 0.15 | -0.23 | -0.72 | 0.56 | -0.56 | -0.23 | -0.72 |
| 2019 | 0.23 | 0.89 | 0.47 | -1.16 | -1.91 | 0.89 | 0.47 |
| 2020 | 0.23 | 0.65 | 0.43 | -0.27 | -0.88 | 0.65 | 0.43 |
| 2021 | 0.27 | 1.63 | 1.27 | 0.16 | -0.55 | 1.63 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.34

- Top 1% of name-days: 8% of the gross P&L (20% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.88% against 0.75%).
- Against the market: long side -0.09% a year (Sharpe -0.06), short side 0.84% (Sharpe 0.59; positive = its names lagged the market); long share -13%. Raw: long 7.77%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | -0.34% | -0.25 | 0.40 |
| mid | 86% | 0.65% | 0.54 | 0.34 |
| high | 59% | 0.45% | 0.51 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | -0.071% | -9.4% | 1929 |
| CLVS@2011-11-16 | CLVS | -0.068% | -9.1% | 1863 |
| CRBP@2015-04-16 | CRBP | -0.059% | -7.9% | 732 |
| BTE@2006-03-27 | BTE | -0.057% | -7.6% | 943 |
| AVM@2004-01-02 |  | -0.054% | -7.2% | 2244 |
| HGO@2006-07-26 | HUSA | 0.053% | 7.0% | 79 |
| TMSTw@2014-06-19 | TMST | 0.049% | 6.5% | 1174 |
| UBNT@2011-10-14 | UI | 0.046% | 6.1% | 2223 |
| PBYI@2012-10-19 | PBYI | -0.045% | -6.0% | 1607 |
| TWOU@2014-03-28 | TWOU | 0.045% | 6.0% | 1381 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00975 | 51.3% | -0.5001% | -6.7% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.00611 | -63.6% | -0.3888% | -5.2% |  |
| 2021-08-05 | ANVS@2020-01-29 | ANVS | 0.02384 | 15.9% | 0.3798% | 5.1% |  |
| 2016-11-07 | CRBP@2015-04-16 | CRBP | -0.02673 | 13.5% | -0.3619% | -4.8% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00554 | -63.6% | 0.3524% | 4.7% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00845 | 41.2% | -0.3479% | -4.6% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00812 | -41.2% | 0.3347% | 4.5% |  |
| 2021-08-03 | ANVS@2020-01-29 | ANVS | 0.03292 | -9.2% | -0.3028% | -4.0% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00429 | -69.3% | -0.2977% | -4.0% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.00790 | -35.8% | 0.2831% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 201% of the gross P&L (16% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -1.64% against -2.79%).
- Against the market: long side -3.12% a year (Sharpe -0.59), short side 0.35% (Sharpe 0.07; positive = its names lagged the market); long share 113%. Raw: long 4.08%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | -2.42% | -0.48 | 0.42 |
| mid | -27% | 0.75% | 0.19 | 0.32 |
| high | 40% | -1.13% | -0.38 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.504% | 18.0% | 103 |
| AVN@2004-01-02 | AVNR | -0.415% | 14.9% | 10 |
| SGMO@2004-01-02 | SGMO | 0.314% | -11.2% | 94 |
| PCRX@2011-02-03 | PCRX | -0.298% | 10.7% | 124 |
| UCTT@2004-03-25 | UCTT | -0.284% | 10.2% | 67 |
| WVE@2015-11-11 | WVE | -0.280% | 10.0% | 114 |
| LGND@2004-01-02 | LGND | -0.273% | 9.8% | 152 |
| ZOES@2014-04-11 | ZOES | -0.220% | 7.9% | 35 |
| SGMS@2004-01-02 | SGMS | -0.220% | 7.9% | 150 |
| RAIL@2005-04-06 | RAIL | 0.215% | -7.7% | 51 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.10939 | -46.8% | -5.1221% | 18.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.05349 | 85.3% | -4.5631% | 16.4% |  |
| 2018-05-25 | ZOES@2014-04-11 | ZOES | 0.05435 | -40.2% | -2.1859% | 7.8% |  |
| 2019-12-05 | CLVS@2011-11-16 | CLVS | 0.08028 | -26.9% | -2.1594% | 7.7% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03141 | -63.6% | -1.9973% | 7.2% |  |
| 2020-07-15 | BE@2018-07-25 | BE | 0.05333 | 34.8% | 1.8579% | -6.7% |  |
| 2019-02-12 | ELLI@2011-04-15 | ELLI | -0.08073 | 20.8% | -1.6782% | 6.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.01902 | -87.3% | -1.6609% | 6.0% | yes |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.02427 | 68.1% | -1.6516% | 5.9% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.03112 | 52.4% | -1.6297% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.24 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **52,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
