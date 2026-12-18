# r2_fq29_cash_backing_3y__ind

The main score minus its 2-digit-SIC median that session (capital intensity differs by industry).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.52 |
| residual Sharpe after momentum and reversal | 0.56 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.43 |
| rank IC x 100 | 0.07 | -0.06 |
| IC t-stat | 0.83 | -0.55 |
| P&L t-stat, gross, unsmoothed | 1.86 | 1.65 |
| Sharpe, gross, best-net half-life | 0.58 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.31 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.56** | 0.12 | -0.04 | 0.11 |
| unsmoothed (h0) | 0.58 | 0.56 | 0.12 | -0.04 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.04 | 0.26 | -0.02 | -0.02 | 0.13 | 0.25 | 0.07 | 0.10 | -0.05 | -0.27 | -0.31 | -0.45 | -0.21 | 0.21 | 0.31 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.58 | 0.44% | 0.35% | 2.8% |
| 2 | 0.23 | 0.54 | 0.41% | 0.30% | 2.4% |
| 5 | 0.22 | 0.53 | 0.40% | 0.28% | 2.3% |
| 10 | 0.22 | 0.52 | 0.39% | 0.28% | 2.2% |
| 20 | 0.22 | 0.52 | 0.38% | 0.27% | 2.1% |
| 40 | 0.21 | 0.50 | 0.36% | 0.27% | 2.1% |
| 60 | 0.19 | 0.49 | 0.34% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.04 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.76 | 0.27 | 0.76 | 0.27 | 0.76 | 0.27 |
| 2013 | -0.01 | 0.46 | -0.02 | 0.46 | -0.02 | 0.46 | -0.02 |
| 2014 | 0.52 | 1.70 | 1.30 | 1.70 | 1.30 | 1.70 | 1.30 |
| 2015 | 0.23 | 1.29 | 0.95 | 1.29 | 0.95 | 1.29 | 0.95 |
| 2016 | -0.23 | -0.66 | -0.94 | -0.66 | -0.94 | -0.66 | -0.94 |
| 2017 | 0.15 | 0.73 | 0.36 | 0.73 | 0.36 | 0.73 | 0.36 |
| 2018 | 0.35 | 1.35 | 1.02 | 1.35 | 1.02 | 1.35 | 1.02 |
| 2019 | -0.31 | -0.84 | -1.19 | -0.84 | -1.19 | -0.84 | -1.19 |
| 2020 | -0.21 | 0.20 | -0.06 | 0.20 | -0.06 | 0.20 | -0.06 |
| 2021 | 0.05 | 1.70 | 1.34 | 1.70 | 1.34 | 1.70 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.94% against 1.03%).
- Against the market: long side 0.63% a year (Sharpe 0.36), short side 0.42% (Sharpe 0.32; positive = its names lagged the market); long share 60%. Raw: long 8.48%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.06% | -0.06 | 0.32 |
| mid | 50% | 0.52% | 0.54 | 0.33 |
| high | 56% | 0.58% | 0.79 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.067% | 6.5% | 2517 |
| TTD@2016-09-21 | TTD | -0.052% | -5.0% | 1070 |
| ZGNX@2010-11-23 | ZGNX | -0.050% | -4.9% | 1574 |
| IMMU@2004-01-02 |  | 0.049% | 4.8% | 926 |
| CVNA@2017-04-28 | CVNA | -0.045% | -4.3% | 903 |
| ADPT@2014-06-25 | ADPT | 0.044% | 4.2% | 442 |
| EXAS@2004-01-02 | EXAS | -0.043% | -4.2% | 2430 |
| SPWRA@2008-09-30 | SPWR | 0.042% | 4.1% | 2331 |
| CRC@2014-12-01 | CRC | 0.041% | 4.0% | 943 |
| RUN@2015-08-05 | RUN | -0.040% | -3.9% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00120 | 281.1% | 0.3368% | 3.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00155 | 199.7% | -0.3099% | -3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00167 | 172.2% | -0.2872% | -2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00141 | 170.8% | -0.2400% | -2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00073 | 295.4% | 0.2155% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00122 | 168.1% | 0.2052% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00135 | 146.0% | -0.1968% | -1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00178 | -92.8% | 0.1655% | 1.6% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1644% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00123 | 130.4% | -0.1609% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.14 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **37,242**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
