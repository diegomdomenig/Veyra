# r2_an14_rc_valuation_vs_fundamental__v

Cell V only (rating change against its target direction), sign a, DECAY 42: the doubt-test cell.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.36 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.18 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 35% / -69% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.14 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0054 / -1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.71 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 5.7% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.85% / 2.18% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.21 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.23 | -0.14 |
| residual Sharpe after momentum and reversal | 0.36 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.13 |
| rank IC x 100 | -0.10 | -0.08 |
| IC t-stat | -2.14 | -1.58 |
| P&L t-stat, gross, unsmoothed | -0.71 | -0.43 |
| Sharpe, gross, best-net half-life | 0.27 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.09 |
| best-net half-life | 20 | 40 |
| style R² | 0.15 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.27 | **0.36** | -0.38 | 0.10 | 0.11 |
| unsmoothed (h0) | -0.23 | -0.19 | -0.29 | 0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.20 | 0.02 | -0.05 | 0.01 | 0.04 | -0.30 | -0.07 | -0.14 | -0.14 | 0.18 | 0.17 | 0.14 | 0.10 | -0.08 | 0.15 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.23 | -4.31% | 2.41% | 19.1% |
| 2 | -0.52 | -0.26 | -3.55% | 1.56% | 12.4% |
| 5 | -0.40 | -0.18 | -2.55% | 1.19% | 9.4% |
| 10 | -0.16 | 0.03 | -0.96% | 0.92% | 7.3% |
| 20 | 0.09 | 0.27 | 0.47% | 0.71% | 5.7% |
| 40 | 0.04 | 0.21 | 0.21% | 0.56% | 4.4% |
| 60 | -0.02 | 0.15 | -0.08% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.13 | -0.10 | -0.09 | -0.08 | -0.08 | -0.11 | -0.09 | -0.09 | -0.11 | -0.10 | -0.07 | -0.08 | -0.04 | -0.06 | -0.04 | -0.02 | -0.01 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 0.31 | 0.12 | 0.47 | 0.04 | 0.31 | 0.12 |
| 2013 | 0.04 | 0.17 | -0.08 | -1.49 | -1.98 | 0.17 | -0.08 |
| 2014 | -0.30 | 0.49 | 0.30 | -1.67 | -2.10 | 0.49 | 0.30 |
| 2015 | -0.05 | 0.81 | 0.58 | 0.91 | 0.49 | 0.81 | 0.58 |
| 2016 | 0.02 | -0.43 | -0.64 | -0.99 | -1.38 | -0.43 | -0.64 |
| 2017 | 0.05 | 0.04 | -0.09 | -0.53 | -0.74 | 0.04 | -0.09 |
| 2018 | -0.05 | 0.09 | -0.02 | 0.30 | 0.06 | 0.09 | -0.02 |
| 2019 | -0.19 | 1.01 | 0.85 | -0.03 | -0.38 | 1.01 | 0.85 |
| 2020 | -0.13 | -0.95 | -1.13 | -0.07 | -0.44 | -0.95 | -1.13 |
| 2021 | -0.27 | 0.97 | 0.80 | 0.57 | 0.23 | 0.97 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.27

- Top 1% of name-days: 123% of the gross P&L (35% of the absolute contributions); top 10 names: -69%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.93% against 1.41%).
- Against the market: long side -0.85% a year (Sharpe -0.20), short side 2.18% (Sharpe 0.53; positive = its names lagged the market); long share -63%. Raw: long 5.76%, short -4.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.31% | 0.12 | 0.12 |
| mid | 48% | 0.67% | 0.23 | 0.27 |
| high | 30% | 0.43% | 0.11 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.673% | 47.7% | 293 |
| REGN@2004-01-02 | REGN | -0.403% | -28.5% | 1330 |
| MRTX@2013-07-15 | MRTX | -0.368% | -26.1% | 699 |
| BAS@2005-12-09 | BAS | -0.358% | -25.4% | 404 |
| FET@2012-04-12 | FET | -0.309% | -21.9% | 608 |
| FPTB@2004-01-02 | BANC | 0.264% | 18.7% | 489 |
| KOG@2006-06-21 |  | 0.244% | 17.3% | 105 |
| UNFI@2004-01-02 | UNFI | -0.239% | -16.9% | 1170 |
| AXTA@2014-11-12 | AXTA | -0.236% | -16.7% | 483 |
| NCMI@2007-02-08 | NCMI | -0.235% | -16.7% | 853 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.09184 | -23.7% | -2.1719% | -15.4% |  |
| 2018-07-27 | TWTR@2013-11-07 | TWTR | -0.10028 | -20.5% | 2.0597% | 14.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.01874 | 103.9% | 1.9481% | 13.8% |  |
| 2016-06-06 | MRTX@2013-07-15 | MRTX | 0.03341 | -44.4% | -1.4838% | -10.5% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | -0.10792 | 13.7% | -1.4767% | -10.5% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | 0.05614 | -26.1% | -1.4634% | -10.4% |  |
| 2020-11-09 | VIR@2019-10-11 | VIR | 0.06093 | -21.4% | -1.3017% | -9.2% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.04997 | -25.9% | -1.2928% | -9.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.01382 | 92.5% | 1.2776% | 9.1% |  |
| 2014-11-05 | ENPH@2012-03-30 | ENPH | -0.05533 | -22.8% | 1.2591% | 8.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 48% of the gross P&L (14% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -1.77% against -1.68%).
- Against the market: long side -2.88% a year (Sharpe -0.50), short side 1.03% (Sharpe 0.19; positive = its names lagged the market); long share 156%. Raw: long 3.60%, short -5.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | -1.46% | -0.42 | 0.11 |
| mid | -18% | 0.30% | 0.07 | 0.26 |
| high | 31% | -0.52% | -0.10 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | -0.504% | 30.0% | 213 |
| NCMI@2007-02-08 | NCMI | -0.453% | 27.0% | 108 |
| MRTX@2013-07-15 | MRTX | -0.439% | 26.1% | 168 |
| LSPD@2020-09-11 | LSPD | -0.439% | 26.1% | 38 |
| SPWRA@2008-09-30 | SPWR | 0.438% | -26.1% | 84 |
| GME@2004-01-02 | GME | 0.428% | -25.5% | 81 |
| TWTR@2013-11-07 | TWTR | 0.406% | -24.2% | 243 |
| ENPH@2012-03-30 | ENPH | 0.322% | -19.2% | 168 |
| TBPH@2014-06-03 | TBPH | 0.278% | -16.6% | 42 |
| APA@2004-01-02 | APA | -0.275% | 16.4% | 265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-06 | MRTX@2013-07-15 | MRTX | 0.07614 | -44.4% | -3.3818% | 20.2% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | 0.12009 | -26.1% | -3.1302% | 18.7% |  |
| 2018-07-27 | TWTR@2013-11-07 | TWTR | -0.14148 | -20.5% | 2.9060% | -17.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.02752 | 103.9% | 2.8601% | -17.1% |  |
| 2017-05-05 | SWIR@2004-01-02 | SWIR | -0.15990 | 14.7% | -2.3533% | 14.0% |  |
| 2021-03-25 | ICPT@2012-10-11 | ICPT | 0.09857 | 22.0% | 2.1647% | -12.9% |  |
| 2020-10-07 | RRC@2004-01-02 | RRC | -0.16209 | 12.1% | -1.9598% | 11.7% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.03634 | 52.7% | -1.9149% | 11.4% |  |
| 2012-07-26 | HB@2004-01-02 | HRC | 0.10510 | -18.1% | -1.9073% | 11.4% |  |
| 2020-02-03 | TSLA@2010-06-29 | TSLA | -0.09382 | 19.9% | -1.8666% | 11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.05 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **89,441**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
