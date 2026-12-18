# r2_nw2_news_day_continuation__h3

As main, H = 3 (variant e).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 23% / 175% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.20 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / 0.52% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.03 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | -0.31 | -0.11 |
| residual Sharpe after momentum and reversal | 0.12 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.03 |
| rank IC x 100 | -0.05 | 0.05 |
| IC t-stat | -1.20 | 1.21 |
| P&L t-stat, gross, unsmoothed | -0.99 | -0.36 |
| Sharpe, gross, best-net half-life | 0.15 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.12** | 0.17 | -0.07 | 0.12 |
| unsmoothed (h0) | -0.31 | -0.12 | -0.01 | -0.60 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | -0.04 | 0.08 | -0.06 | -0.04 | 0.31 | 0.11 | 0.10 | 0.15 | -0.09 | -0.11 | -0.04 | -0.04 | 0.09 | 0.15 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | -0.31 | -17.33% | 14.15% | 112.3% |
| 2 | -1.09 | -0.06 | -6.41% | 5.78% | 45.9% |
| 5 | -0.81 | 0.00 | -3.29% | 3.05% | 24.2% |
| 10 | -0.65 | -0.00 | -2.07% | 1.81% | 14.4% |
| 20 | -0.49 | 0.02 | -1.30% | 1.11% | 8.8% |
| 40 | -0.29 | 0.13 | -0.70% | 0.76% | 6.1% |
| 60 | -0.24 | 0.15 | -0.57% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.00 | -0.01 | -0.01 | 0.07 | -0.02 | -0.06 | 0.01 | 0.01 | -0.01 | -0.05 | -0.00 | 0.05 | -0.02 | 0.03 | 0.01 | 0.01 | -0.04 | -0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.25 | -0.23 | -0.57 | -2.21 | 0.25 | -0.23 |
| 2013 | -0.26 | 0.50 | -0.01 | -0.01 | -2.44 | 0.50 | -0.01 |
| 2014 | -0.04 | -0.69 | -1.13 | -0.90 | -3.18 | -0.69 | -1.13 |
| 2015 | 0.01 | -0.49 | -0.92 | -1.40 | -3.17 | -0.49 | -0.92 |
| 2016 | 0.06 | 0.04 | -0.32 | -0.65 | -2.19 | 0.04 | -0.32 |
| 2017 | -0.15 | 1.99 | 1.61 | 0.99 | -0.60 | 1.99 | 1.61 |
| 2018 | -0.10 | 0.43 | 0.03 | -1.33 | -2.98 | 0.43 | 0.03 |
| 2019 | -0.10 | 0.28 | -0.08 | -0.35 | -1.84 | 0.28 | -0.08 |
| 2020 | 0.07 | -0.61 | -0.94 | 0.55 | -0.42 | -0.61 | -0.94 |
| 2021 | 0.09 | 0.13 | -0.23 | -0.21 | -1.37 | 0.13 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: 12% of the gross P&L (23% of the absolute contributions); top 10 names: 175%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.36% against 0.34%).
- Against the market: long side -0.17% a year (Sharpe -0.07), short side 0.52% (Sharpe 0.22; positive = its names lagged the market); long share -49%. Raw: long 7.68%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 184% | 0.63% | 0.46 | 0.27 |
| mid | 47% | 0.16% | 0.11 | 0.33 |
| high | -131% | -0.45% | -0.37 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVAX@2004-02-19 | DVAX | 0.301% | 87.4% | 915 |
| PBYI@2012-10-19 | PBYI | -0.137% | -39.9% | 1847 |
| VRX@2004-01-02 | BHC | 0.134% | 39.1% | 2517 |
| MNK@2013-07-01 | MNK | 0.125% | 36.3% | 1257 |
| ERII@2008-07-02 | ERII | 0.123% | 35.7% | 1300 |
| ITCI@2014-01-31 | ITCI | -0.112% | -32.6% | 1584 |
| HRTX@2014-01-23 | HRTX | -0.092% | -26.6% | 1582 |
| CPRX@2006-11-08 | CPRX | 0.090% | 26.3% | 35 |
| NTLA@2016-05-06 | NTLA | 0.086% | 25.0% | 1046 |
| ADPT@2014-06-25 | ADPT | 0.083% | 24.1% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.08111 | -22.6% | 1.8293% | 53.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00318 | 295.4% | -0.9387% | -27.3% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.02642 | -30.0% | -0.7922% | -23.1% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.04688 | -16.8% | 0.7861% | 22.9% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.05515 | 11.2% | 0.6164% | 17.9% |  |
| 2020-08-07 | DVAX@2004-02-19 | DVAX | -0.04745 | -11.8% | 0.5595% | 16.3% |  |
| 2020-04-06 | MX@2011-03-11 | MX | 0.07798 | 6.8% | 0.5280% | 15.4% |  |
| 2020-12-02 | VTIQ@2018-06-11 | NKLA | -0.09234 | 5.5% | -0.5050% | -14.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00479 | 103.9% | 0.4975% | 14.5% |  |
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | -0.02365 | 20.6% | -0.4873% | -14.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 200% of the gross P&L (16% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -2.32% against -2.94%).
- Against the market: long side -2.13% a year (Sharpe -0.31), short side -0.80% (Sharpe -0.11; positive = its names lagged the market); long share 73%. Raw: long 5.72%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | 1.27% | 0.23 | 0.23 |
| mid | -21% | 0.61% | 0.10 | 0.30 |
| high | 164% | -4.82% | -0.92 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.829% | -28.2% | 36 |
| AVII@2004-01-02 | SRPT | -0.600% | 20.4% | 232 |
| VVUS@2004-01-02 | VVUS | -0.600% | 20.4% | 88 |
| INSY@2013-05-02 | INSY | 0.580% | -19.7% | 142 |
| TSLA@2010-06-29 | TSLA | 0.498% | -16.9% | 553 |
| BIIB@2004-01-02 | BIIB | -0.482% | 16.4% | 274 |
| RDUS@2014-06-06 | RDUS | 0.426% | -14.5% | 86 |
| CCXI@2012-02-08 | CCXI | 0.404% | -13.8% | 21 |
| ZFGN@2014-06-19 | ZFGN | -0.391% | 13.3% | 15 |
| FLR@2004-01-02 | FLR | -0.385% | 13.1% | 129 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.07163 | 77.5% | -5.5536% | 18.9% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.10679 | 44.0% | -4.6959% | 16.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.07117 | -61.9% | 4.4091% | -15.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.05930 | 73.9% | -4.3797% | 14.9% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.06580 | -50.7% | -3.3369% | 11.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05795 | 57.0% | 3.3030% | -11.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.03930 | 83.4% | 3.2775% | -11.2% |  |
| 2019-08-02 | FLR@2004-01-02 | FLR | 0.11538 | -26.7% | -3.0758% | 10.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.04506 | 68.1% | 3.0670% | -10.4% |  |
| 2021-08-04 | ARCT@2017-11-16 | ARCT | 0.12416 | -23.2% | -2.8753% | 9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.02 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **23,788**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
