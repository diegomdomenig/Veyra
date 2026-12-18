# r2_fq29_cash_backing_3y__ratio_x1y

Rank of __ratio less its fit on the rank of the one-year ratio, among firms with both: the multi-year part.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 12% / 17% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.08 | -0.04 |
| residual Sharpe after momentum and reversal | 0.54 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.22 |
| rank IC x 100 | -0.03 | 0.00 |
| IC t-stat | -0.38 | 0.01 |
| P&L t-stat, gross, unsmoothed | 0.24 | -0.13 |
| Sharpe, gross, best-net half-life | 0.50 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.54** | 0.03 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.08 | 0.10 | 0.04 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | -0.00 | 0.03 | 0.01 | -0.03 | 0.06 | 0.08 | 0.12 | 0.03 | -0.08 | -0.13 | -0.05 | -0.04 | 0.08 | 0.04 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.08 | -0.55% | 0.40% | 3.2% |
| 2 | -0.33 | 0.14 | -0.41% | 0.33% | 2.6% |
| 5 | -0.26 | 0.19 | -0.32% | 0.31% | 2.4% |
| 10 | -0.20 | 0.24 | -0.24% | 0.29% | 2.3% |
| 20 | -0.12 | 0.32 | -0.14% | 0.28% | 2.2% |
| 40 | -0.02 | 0.40 | -0.02% | 0.26% | 2.1% |
| 60 | 0.08 | 0.50 | 0.10% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | -0.00 | -0.00 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.12 | 0.64 | 0.97 | 0.36 | 1.12 | 0.64 |
| 2013 | -0.14 | 0.07 | -0.43 | -0.26 | -0.93 | 0.07 | -0.43 |
| 2014 | 0.48 | 1.03 | 0.58 | 0.61 | 0.03 | 1.03 | 0.58 |
| 2015 | 0.12 | 1.34 | 0.92 | 0.10 | -0.43 | 1.34 | 0.92 |
| 2016 | -0.01 | 0.47 | 0.08 | -0.52 | -1.01 | 0.47 | 0.08 |
| 2017 | 0.17 | 1.51 | 1.12 | 1.52 | 1.00 | 1.51 | 1.12 |
| 2018 | -0.46 | -0.27 | -0.74 | -0.92 | -1.49 | -0.27 | -0.74 |
| 2019 | -0.14 | -0.35 | -0.78 | -0.36 | -0.95 | -0.35 | -0.78 |
| 2020 | -0.32 | -0.29 | -0.65 | -0.33 | -0.74 | -0.29 | -0.65 |
| 2021 | -0.13 | 0.72 | 0.32 | 0.25 | -0.24 | 0.72 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 92% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.61% against 0.60%).
- Against the market: long side 0.15% a year (Sharpe 0.11), short side 0.45% (Sharpe 0.33; positive = its names lagged the market); long share 25%. Raw: long 8.02%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.04% | -0.04 | 0.31 |
| mid | 76% | 0.46% | 0.61 | 0.33 |
| high | 30% | 0.18% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.061% | 10.0% | 2325 |
| ABFS@2004-01-02 | ARCB | 0.048% | 8.0% | 1974 |
| TTD@2016-09-21 | TTD | -0.048% | -8.0% | 1070 |
| CDIS@2004-01-02 | HLX | 0.047% | 7.8% | 1086 |
| RUN@2015-08-05 | RUN | -0.046% | -7.6% | 1108 |
| ADPT@2014-06-25 | ADPT | 0.045% | 7.5% | 420 |
| TUP@2004-01-02 | TUP | -0.045% | -7.4% | 2128 |
| FTNT@2009-11-18 | FTNT | 0.043% | 7.1% | 2429 |
| NLS@2004-01-02 | NLS | -0.038% | -6.3% | 982 |
| CRC@2014-12-01 | CRC | 0.038% | 6.2% | 275 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00141 | 146.0% | -0.2053% | -3.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00175 | 108.3% | 0.1899% | 3.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00118 | 124.5% | 0.1470% | 2.4% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | -0.00211 | 62.1% | -0.1313% | -2.2% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00187 | -68.0% | 0.1272% | 2.1% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00184 | -64.1% | 0.1180% | 2.0% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.00202 | 55.2% | 0.1116% | 1.8% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00152 | 73.1% | -0.1112% | -1.8% |  |
| 2020-03-18 | CHEF@2011-07-28 | CHEF | 0.00201 | -53.1% | -0.1065% | -1.8% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00203 | 51.2% | 0.1041% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: 290% of the gross P&L (12% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.07% against 0.10%).
- Against the market: long side -0.17% a year (Sharpe -0.11), short side 0.26% (Sharpe 0.18; positive = its names lagged the market); long share -175%. Raw: long 7.71%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.03% | 0.04 | 0.31 |
| mid | 203% | 0.20% | 0.26 | 0.33 |
| high | -140% | -0.13% | -0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | -0.052% | -53.6% | 2008 |
| TTD@2016-09-21 | TTD | -0.051% | -52.7% | 1070 |
| CDIS@2004-01-02 | HLX | 0.046% | 47.6% | 909 |
| COKE@2004-01-02 | COKE | 0.044% | 45.8% | 2239 |
| CD@2004-01-02 | CAR | 0.044% | 45.4% | 2010 |
| ADPT@2014-06-25 | ADPT | 0.043% | 44.3% | 420 |
| RUN@2015-08-05 | RUN | -0.042% | -43.8% | 806 |
| FTNT@2009-11-18 | FTNT | 0.042% | 43.1% | 2353 |
| BOOT@2014-10-30 | BOOT | -0.041% | -42.0% | 1471 |
| ABFS@2004-01-02 | ARCB | 0.040% | 41.8% | 1974 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00188 | 124.5% | 0.2341% | 24.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00183 | 108.3% | 0.1983% | 20.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00130 | 146.0% | -0.1894% | -19.6% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00211 | -57.2% | 0.1204% | 12.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00140 | 85.2% | 0.1194% | 12.4% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | -0.00182 | 62.1% | -0.1132% | -11.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00179 | 62.9% | -0.1124% | -11.6% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00232 | 48.1% | -0.1117% | -11.6% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00152 | 73.1% | -0.1113% | -11.5% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00163 | -68.0% | 0.1105% | 11.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.02 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **52,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
