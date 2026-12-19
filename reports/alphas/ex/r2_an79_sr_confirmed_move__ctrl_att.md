# r2_an79_sr_confirmed_move__ctrl_att

Control: as main with the brokers with any item (attention) in place of the net confirming brokers: x = s min(nbk, 5) / 2 where nbk >= 2.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.17 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.42 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -92% / 17% / 10% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.47 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.13 |
| residual Sharpe after momentum and reversal | 0.17 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.52 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 3.46 | 3.33 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.44 |
| Sharpe, gross, best-net half-life | 0.39 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.12 |
| best-net half-life | 40 | 60 |
| style R² | 0.20 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.39 | **0.17** | 0.16 | 0.04 | 0.18 |
| unsmoothed (h0) | 0.18 | -0.08 | 0.16 | 0.16 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | 0.06 | -0.01 | -0.02 | 0.02 | 0.40 | -0.10 | 0.19 | 0.08 | -0.17 | -0.15 | -0.05 | -0.08 | 0.18 | 0.20 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.18 | -2.79% | 3.06% | 24.3% |
| 2 | -0.72 | 0.12 | -1.88% | 1.95% | 15.5% |
| 5 | -0.57 | 0.15 | -1.32% | 1.42% | 11.3% |
| 10 | -0.38 | 0.25 | -0.78% | 1.03% | 8.2% |
| 20 | -0.17 | 0.38 | -0.30% | 0.73% | 5.8% |
| 40 | -0.07 | 0.39 | -0.13% | 0.54% | 4.3% |
| 60 | -0.09 | 0.33 | -0.15% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.16 | 0.14 | 0.14 | 0.11 | 0.10 | 0.12 | 0.11 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.12 | 0.11 | 0.10 | 0.08 | 0.06 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.01 | -0.46 | -0.20 | -1.54 | 0.01 | -0.46 |
| 2013 | 0.07 | 1.26 | 0.66 | -0.04 | -1.62 | 1.26 | 0.66 |
| 2014 | 0.12 | 0.88 | 0.37 | -0.04 | -1.49 | 0.88 | 0.37 |
| 2015 | -0.10 | 0.72 | 0.22 | -0.46 | -1.79 | 0.72 | 0.22 |
| 2016 | 0.31 | -1.05 | -1.51 | 0.62 | -0.46 | -1.05 | -1.51 |
| 2017 | 0.09 | 1.00 | 0.45 | 0.54 | -0.80 | 1.00 | 0.45 |
| 2018 | 0.10 | 1.31 | 0.78 | -0.86 | -2.29 | 1.31 | 0.78 |
| 2019 | 0.24 | -1.36 | -1.77 | 0.33 | -0.89 | -1.36 | -1.77 |
| 2020 | 0.10 | 0.60 | 0.20 | -0.01 | -0.75 | 0.60 | 0.20 |
| 2021 | 0.62 | 1.07 | 0.71 | 1.61 | 0.51 | 1.07 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.39

- Top 1% of name-days: -92% of the gross P&L (17% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.69% against 0.66%).
- Against the market: long side 0.66% a year (Sharpe 0.38), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 97%. Raw: long 8.51%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.14 |
| mid | 38% | 0.25% | 0.26 | 0.32 |
| high | 60% | 0.40% | 0.32 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.098% | 14.9% | 438 |
| TSLA@2010-06-29 | TSLA | 0.070% | 10.6% | 2517 |
| SFIX@2017-11-17 | SFIX | -0.068% | -10.3% | 767 |
| AVII@2004-01-02 | SRPT | -0.065% | -9.9% | 2323 |
| SQ@2015-11-19 | SQ | 0.060% | 9.1% | 1272 |
| LTD@2004-01-02 |  | 0.060% | 9.0% | 2433 |
| NVDA@2004-01-02 | NVDA | 0.048% | 7.2% | 2517 |
| BE@2018-07-25 | BE | -0.047% | -7.2% | 536 |
| CWEI@2004-01-02 |  | -0.047% | -7.2% | 1340 |
| ARWR@2004-09-03 | ARWR | -0.045% | -6.8% | 1399 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00494 | -92.8% | 0.4580% | 6.9% | yes |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00535 | -55.0% | 0.2945% | 4.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00385 | 74.1% | -0.2857% | -4.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00510 | -51.9% | 0.2645% | 4.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00500 | 51.2% | -0.2565% | -3.9% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00460 | 52.5% | -0.2413% | -3.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00302 | 74.6% | -0.2253% | -3.4% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00434 | 50.0% | -0.2172% | -3.3% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | -0.00248 | 82.0% | -0.2032% | -3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00165 | 120.1% | -0.1981% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -253% of the gross P&L (14% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.60% against 0.51%).
- Against the market: long side 0.84% a year (Sharpe 0.32), short side -0.31% (Sharpe -0.12; positive = its names lagged the market); long share 157%. Raw: long 8.70%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.13% | -0.10 | 0.13 |
| mid | 43% | 0.22% | 0.13 | 0.32 |
| high | 82% | 0.42% | 0.21 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| P@2011-06-15 |  | -0.156% | -30.3% | 572 |
| SOLR@2008-07-24 |  | 0.124% | 24.1% | 160 |
| FD@2004-01-02 | M | -0.124% | -24.1% | 852 |
| MRVL@2004-01-02 | MRVL | -0.115% | -22.3% | 926 |
| SPLK@2012-04-19 | SPLK | -0.114% | -22.2% | 801 |
| AVII@2004-01-02 | SRPT | -0.113% | -21.9% | 798 |
| W@2014-10-02 | W | 0.106% | 20.6% | 526 |
| ORCL@2004-01-02 | ORCL | -0.101% | -19.6% | 829 |
| EAT@2004-01-02 | EAT | 0.092% | 17.9% | 881 |
| SPWRA@2008-09-30 | SPWR | 0.084% | 16.4% | 1069 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-01 | GEB@2004-01-02 | INO | 0.02691 | -26.8% | -0.7208% | -14.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00679 | -92.8% | 0.6294% | 12.2% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00720 | 87.0% | -0.6263% | -12.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00833 | 74.6% | -0.6215% | -12.1% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.01452 | 35.7% | -0.5186% | -10.1% |  |
| 2017-05-01 | OCN@2004-01-02 | OCN | -0.01450 | 35.4% | -0.5128% | -10.0% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01102 | 45.6% | -0.5029% | -9.8% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01198 | -40.7% | 0.4873% | 9.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00785 | -61.9% | -0.4862% | -9.5% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00933 | -51.5% | 0.4804% | 9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.19 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **94,635**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
