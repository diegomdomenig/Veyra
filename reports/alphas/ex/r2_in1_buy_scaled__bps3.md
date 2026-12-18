# r2_in1_buy_scaled__bps3

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 3 bp of market cap; size LB, decayed over 40 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 389% / 27% / 88% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0036 / -0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.38 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.38 |
| residual Sharpe after momentum and reversal | 0.55 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.43 |
| rank IC x 100 | 0.66 | 0.18 |
| IC t-stat | 2.54 | 1.16 |
| P&L t-stat, gross, unsmoothed | 1.41 | 1.18 |
| Sharpe, gross, best-net half-life | 0.45 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.22 |
| best-net half-life | 60 | 40 |
| style R² | 0.10 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.55** | -0.13 | 0.01 | 0.05 |
| unsmoothed (h0) | 0.45 | 0.51 | -0.12 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.12 | 0.01 | -0.13 | 0.03 | 0.05 | -0.21 | -0.04 | -0.11 | -0.07 | 0.15 | 0.15 | 0.04 | 0.17 | -0.06 | 0.10 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.00 | 0.45 | -0.01% | 1.14% | 9.0% |
| 2 | -0.02 | 0.33 | -0.06% | 0.84% | 6.7% |
| 5 | -0.04 | 0.26 | -0.14% | 0.73% | 5.8% |
| 10 | 0.03 | 0.30 | 0.10% | 0.61% | 4.8% |
| 20 | -0.06 | 0.18 | -0.18% | 0.48% | 3.8% |
| 40 | 0.21 | 0.45 | 0.57% | 0.40% | 3.1% |
| 60 | 0.22 | 0.45 | 0.58% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.77 | 0.74 | 0.74 | 0.78 | 0.81 | 0.69 | 0.75 | 0.66 | 0.71 | 0.70 | 0.79 | 0.80 | 0.77 | 0.65 | 0.75 | 0.75 | 0.78 | 0.79 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 0.95 | 0.77 | 0.67 | 0.22 | 0.95 | 0.77 |
| 2013 | 0.44 | 0.48 | 0.25 | 0.17 | -0.34 | 0.48 | 0.25 |
| 2014 | 1.55 | -0.27 | -0.53 | 0.07 | -0.29 | -0.27 | -0.53 |
| 2015 | 0.88 | -0.53 | -0.75 | -1.10 | -1.50 | -0.53 | -0.75 |
| 2016 | -0.45 | 2.53 | 2.24 | 0.64 | 0.21 | 2.53 | 2.24 |
| 2017 | 0.44 | -0.36 | -0.61 | 1.15 | 0.68 | -0.36 | -0.61 |
| 2018 | 0.65 | -1.05 | -1.29 | -0.40 | -0.88 | -1.05 | -1.29 |
| 2019 | 0.56 | 2.39 | 2.18 | 1.76 | 1.20 | 2.39 | 2.18 |
| 2020 | 0.94 | 0.46 | 0.21 | 0.59 | 0.11 | 0.46 | 0.21 |
| 2021 | 2.41 | -0.15 | -0.41 | 1.07 | 0.67 | -0.15 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: 389% of the gross P&L (27% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.12% against 1.19%).
- Against the market: long side 1.00% a year (Sharpe 0.30), short side 0.17% (Sharpe 0.09; positive = its names lagged the market); long share 85%. Raw: long 8.88%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.49% | 0.22 | 0.47 |
| mid | 18% | 0.21% | 0.11 | 0.32 |
| high | 41% | 0.49% | 0.49 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.284% | 23.8% | 2328 |
| BLNK@2018-02-14 | BLNK | 0.198% | 16.7% | 336 |
| CD@2004-01-02 | CAR | 0.191% | 16.1% | 2517 |
| MDCO@2004-01-02 |  | 0.146% | 12.3% | 2034 |
| CAS@2004-01-02 | CAS | -0.145% | -12.2% | 794 |
| ITCI@2014-01-31 | ITCI | 0.132% | 11.1% | 1595 |
| UPWK@2018-10-03 | UPWK | 0.127% | 10.7% | 568 |
| ETM@2004-01-02 | ETM | -0.112% | -9.4% | 439 |
| CWH@2016-10-07 | CWH | 0.111% | 9.4% | 1070 |
| TDG@2006-03-15 | TDG | 0.111% | 9.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01323 | 199.7% | 2.6415% | 22.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00540 | 193.5% | 1.0446% | 8.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01129 | -81.2% | -0.9165% | -7.7% | yes |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00649 | 108.3% | 0.7030% | 5.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00724 | 87.7% | 0.6353% | 5.3% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01170 | -49.8% | -0.5822% | -4.9% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.01105 | 45.9% | 0.5071% | 4.3% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.01287 | -36.0% | -0.4632% | -3.9% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.01223 | -37.4% | -0.4574% | -3.8% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01259 | -36.0% | -0.4531% | -3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 396% of the gross P&L (40% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.57% against 1.31%).
- Against the market: long side 1.13% a year (Sharpe 0.30), short side 0.17% (Sharpe 0.08; positive = its names lagged the market); long share 87%. Raw: long 7.13%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 1.45% | 0.65 | 0.33 |
| mid | -55% | -0.72% | -0.37 | 0.23 |
| high | 44% | 0.58% | 0.52 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.175% | 13.4% | 1693 |
| REXX@2007-07-25 | REXX | -0.170% | -13.0% | 526 |
| MDCA@2004-01-02 | MDCA | 0.161% | 12.3% | 615 |
| CLN@2004-01-02 | CLSN | -0.159% | -12.1% | 20 |
| AXK@2004-01-02 | AXDX | 0.154% | 11.8% | 1063 |
| USCR@2011-02-01 |  | -0.139% | -10.6% | 1177 |
| MDCO@2004-01-02 |  | 0.135% | 10.3% | 1566 |
| ASPS@2009-08-10 | ASPS | 0.130% | 10.0% | 1735 |
| AVEO@2010-03-12 | AVEO | -0.125% | -9.6% | 283 |
| CLR@2007-05-15 | CLR | 0.123% | 9.4% | 1844 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01173 | 199.7% | 2.3430% | 17.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.02024 | -81.2% | -1.6427% | -12.6% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.01917 | -49.6% | -0.9512% | -7.3% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01737 | -49.8% | -0.8646% | -6.6% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.02200 | -37.9% | -0.8342% | -6.4% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01765 | -36.0% | -0.6354% | -4.9% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | 0.01749 | -35.7% | -0.6239% | -4.8% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01188 | -51.4% | -0.6102% | -4.7% |  |
| 2013-04-30 | AVEO@2010-03-12 | AVEO | 0.01818 | -31.3% | -0.5694% | -4.4% |  |
| 2012-08-07 | DCO@2004-01-02 | DCO | 0.01984 | 28.4% | 0.5644% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.50 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **13,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
