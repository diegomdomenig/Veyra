# r2_ma63_subindustry_etf_momentum__mom61_ctrl

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: control: 6-1 stock momentum, log returns summed over rows t-126 .. t-22 over the 252-session sd through t-1.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.08 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 14% / 21% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.93 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 3.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.14 |
| residual Sharpe after momentum and reversal | 0.08 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.23 |
| rank IC x 100 | 0.74 | 0.91 |
| IC t-stat | 3.93 | 3.87 |
| P&L t-stat, gross, unsmoothed | 1.03 | 0.44 |
| Sharpe, gross, best-net half-life | 0.38 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.90 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.08** | 0.97 | -0.01 | 0.95 |
| unsmoothed (h0) | 0.32 | 0.05 | 0.77 | -0.06 | 0.81 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.19 | 0.01 | -0.05 | 0.00 | 0.92 | -0.01 | 0.36 | 0.20 | -0.36 | -0.37 | -0.29 | -0.29 | 0.29 | 0.90 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.32 | -0.70% | 1.68% | 13.3% |
| 2 | 0.07 | 0.34 | 0.27% | 0.79% | 6.3% |
| 5 | 0.13 | 0.34 | 0.51% | 0.57% | 4.5% |
| 10 | 0.16 | 0.34 | 0.63% | 0.47% | 3.7% |
| 20 | 0.18 | 0.34 | 0.76% | 0.41% | 3.2% |
| 40 | 0.22 | 0.36 | 0.95% | 0.37% | 2.9% |
| 60 | 0.25 | 0.38 | 1.11% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.73 | 0.75 | 0.74 | 0.74 | 0.72 | 0.72 | 0.74 | 0.74 | 0.72 | 0.72 | 0.69 | 0.68 | 0.67 | 0.67 | 0.68 | 0.67 | 0.69 | 0.69 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.28 | 0.09 | -0.36 | -1.07 | 0.28 | 0.09 |
| 2013 | 0.67 | 0.61 | 0.39 | 0.54 | -0.30 | 0.61 | 0.39 |
| 2014 | 0.49 | 0.02 | -0.21 | 0.31 | -0.47 | 0.02 | -0.21 |
| 2015 | 1.75 | 1.35 | 1.22 | 1.39 | 0.93 | 1.35 | 1.22 |
| 2016 | 0.20 | -1.26 | -1.41 | -0.76 | -1.45 | -1.26 | -1.41 |
| 2017 | 0.81 | 0.90 | 0.73 | 0.77 | 0.16 | 0.90 | 0.73 |
| 2018 | 1.12 | 0.77 | 0.61 | 1.20 | 0.62 | 0.77 | 0.61 |
| 2019 | 0.24 | -0.18 | -0.31 | -0.48 | -1.01 | -0.18 | -0.31 |
| 2020 | 1.06 | 0.46 | 0.38 | 0.38 | 0.09 | 0.46 | 0.38 |
| 2021 | 0.76 | 0.92 | 0.78 | 0.22 | -0.29 | 0.92 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: -42% of the gross P&L (14% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.60% against 1.71%).
- Against the market: long side 1.21% a year (Sharpe 0.45), short side 0.53% (Sharpe 0.25; positive = its names lagged the market); long share 70%. Raw: long 9.06%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.14% | 0.10 | 0.33 |
| mid | 65% | 1.11% | 0.58 | 0.35 |
| high | 27% | 0.46% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.054% | 3.1% | 695 |
| GPAC@2015-10-29 | PRPL | 0.048% | 2.8% | 442 |
| IMMU@2004-01-02 |  | 0.047% | 2.7% | 926 |
| PCYC@2004-01-02 |  | 0.044% | 2.6% | 857 |
| CCw@2015-06-19 | CC | 0.042% | 2.5% | 1385 |
| BVSN@2004-01-02 | BVSN | -0.042% | -2.4% | 231 |
| ENPH@2012-03-30 | ENPH | 0.041% | 2.4% | 989 |
| AVII@2004-01-02 | SRPT | 0.040% | 2.3% | 2328 |
| AEGR@2010-10-22 | AEGR | 0.040% | 2.3% | 817 |
| INHX@2004-06-04 |  | 0.040% | 2.3% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00268 | 140.1% | 0.3756% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00150 | 199.7% | 0.2987% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00201 | 145.0% | 0.2915% | 1.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00285 | -81.2% | -0.2312% | -1.3% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2087% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1762% | -1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00257 | 68.6% | 0.1761% | 1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00169 | 103.9% | 0.1758% | 1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00156 | 98.0% | 0.1532% | 0.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00159 | 95.9% | 0.1529% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -62% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.17% against 1.23%).
- Against the market: long side 0.93% a year (Sharpe 0.42), short side 0.32% (Sharpe 0.18; positive = its names lagged the market); long share 74%. Raw: long 8.78%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.17% | 0.14 | 0.33 |
| mid | 53% | 0.65% | 0.41 | 0.34 |
| high | 33% | 0.41% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.039% | 3.1% | 2285 |
| IMMU@2004-01-02 |  | 0.035% | 2.8% | 926 |
| AEGR@2010-10-22 | AEGR | 0.034% | 2.7% | 817 |
| PCYC@2004-01-02 |  | 0.033% | 2.7% | 857 |
| GPAC@2015-10-29 | PRPL | 0.031% | 2.5% | 442 |
| ITCI@2014-01-31 | ITCI | -0.031% | -2.5% | 1595 |
| AVAN@2008-04-07 | CLDX | 0.030% | 2.4% | 921 |
| BLUE@2013-06-19 | BLUE | 0.030% | 2.4% | 1868 |
| MAXR@2017-10-10 | MAXR | 0.029% | 2.3% | 756 |
| PBYI@2012-10-19 | PBYI | -0.028% | -2.3% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00126 | 199.7% | 0.2526% | 2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00176 | 140.1% | 0.2461% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00174 | 130.0% | -0.2259% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00126 | 171.6% | -0.2157% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00067 | 295.4% | -0.1993% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1699% | 1.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00199 | -81.2% | -0.1614% | -1.3% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1305% | -1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00179 | 68.6% | 0.1230% | 1.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00151 | 77.5% | 0.1171% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.68 | 0.99 |

## Trials

Trials in this window, every evaluation counted: **84,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
