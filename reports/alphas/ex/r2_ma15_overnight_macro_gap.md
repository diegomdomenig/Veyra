# r2_ma15_overnight_macro_gap

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: IMPon orthogonal to the stock's overnight residual e_on (the catalogue's main).

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.11 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 109% / 13% / 4% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -2.24 |
| annual return, net of 5 bps | -1.84% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.41% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | -0.01 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | -0.01 |
| residual Sharpe after momentum and reversal | -0.09 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | -0.03 |
| rank IC x 100 | -0.05 | -0.08 |
| IC t-stat | -0.48 | -0.60 |
| P&L t-stat, gross, unsmoothed | 0.03 | -0.05 |
| Sharpe, gross, best-net half-life | 0.10 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **-0.09** | 0.22 | -0.00 | 0.24 |
| unsmoothed (h0) | 0.01 | 0.02 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | 0.12 | -0.00 | 0.06 | 0.01 | 0.42 | -0.00 | 0.33 | -0.00 | -0.29 | -0.34 | -0.27 | -0.27 | 0.29 | 0.33 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.72 | 0.01 | -16.00% | 15.76% | 125.1% |
| 2 | -5.36 | -0.25 | -10.81% | 10.07% | 79.9% |
| 5 | -3.58 | -0.14 | -7.25% | 6.73% | 53.4% |
| 10 | -2.52 | -0.05 | -5.09% | 4.73% | 37.6% |
| 20 | -1.83 | -0.07 | -3.65% | 3.26% | 25.9% |
| 40 | -1.23 | 0.00 | -2.45% | 2.21% | 17.5% |
| 60 | -0.91 | 0.10 | -1.84% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | 0.02 | 0.02 | -0.01 | 0.01 | 0.17 | -0.00 | 0.11 | -0.00 | -0.06 | -0.05 | 0.06 | -0.07 | 0.06 | 0.13 | -0.10 | -0.02 | -0.12 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.29 | -1.57 | 1.64 | -12.93 | 0.29 | -1.57 |
| 2013 | -0.04 | 0.81 | -0.88 | 0.35 | -16.83 | 0.81 | -0.88 |
| 2014 | -0.08 | 1.32 | -0.46 | -0.29 | -16.71 | 1.32 | -0.46 |
| 2015 | -0.26 | 1.67 | 0.98 | -0.38 | -6.56 | 1.67 | 0.98 |
| 2016 | -0.14 | -1.06 | -1.76 | -0.04 | -5.91 | -1.06 | -1.76 |
| 2017 | -0.44 | -2.56 | -4.38 | -0.83 | -11.87 | -2.56 | -4.38 |
| 2018 | -0.27 | 0.40 | -1.18 | -1.89 | -12.31 | 0.40 | -1.18 |
| 2019 | 0.10 | 0.05 | -0.90 | -0.23 | -8.24 | 0.05 | -0.90 |
| 2020 | 0.41 | 1.12 | 0.72 | 0.77 | -3.89 | 1.12 | 0.72 |
| 2021 | -0.07 | -1.06 | -2.43 | 0.46 | -5.70 | -1.06 | -2.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: 109% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.23% against 0.20%).
- Against the market: long side 0.60% a year (Sharpe 0.52), short side -0.41% (Sharpe -0.29; positive = its names lagged the market); long share 320%. Raw: long 8.47%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -239% | -0.48% | -0.55 | 0.31 |
| mid | 178% | 0.36% | 0.38 | 0.33 |
| high | 160% | 0.32% | 0.29 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.041% | -20.3% | 1782 |
| TLRY@2018-07-19 | TLRY | 0.040% | 19.9% | 291 |
| ZAGG@2009-11-10 | ZAGG | -0.036% | -17.8% | 1003 |
| AR@2013-10-10 | AR | 0.035% | 17.3% | 1150 |
| TSRO@2012-06-28 |  | 0.033% | 16.6% | 1089 |
| TROX@2012-06-18 | TROX | 0.033% | 16.5% | 1340 |
| EXEL@2004-01-02 | EXEL | -0.029% | -14.7% | 1659 |
| HA@2004-01-02 | HA | 0.028% | 14.2% | 2370 |
| TSE@2014-06-12 | TSE | -0.027% | -13.7% | 1152 |
| SCH@2004-01-02 | SCHW | -0.027% | -13.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.01863 | 20.1% | -0.3737% | -18.6% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01202 | 21.9% | 0.2626% | 13.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00582 | -41.2% | 0.2397% | 12.0% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.01069 | 20.0% | -0.2138% | -10.7% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00529 | 37.8% | 0.2000% | 10.0% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00645 | 30.3% | 0.1956% | 9.8% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.00746 | 22.5% | 0.1682% | 8.4% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00211 | -73.9% | -0.1561% | -7.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00231 | -62.9% | -0.1453% | -7.2% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | -0.00773 | 18.4% | -0.1423% | -7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 2073% of the gross P&L (11% of the absolute contributions); top 10 names: 877%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against 0.02%).
- Against the market: long side 0.70% a year (Sharpe 0.53), short side -0.68% (Sharpe -0.51; positive = its names lagged the market); long share 3178%. Raw: long 8.58%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3038% | -0.48% | -0.55 | 0.30 |
| mid | 606% | 0.09% | 0.10 | 0.33 |
| high | 2532% | 0.40% | 0.38 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.039% | 250.6% | 2517 |
| LCC@2005-09-27 | AAL | 0.037% | 239.7% | 2516 |
| NVAX@2004-01-02 | NVAX | 0.034% | 218.5% | 985 |
| SM@2004-01-02 | SM | -0.033% | -212.2% | 2307 |
| CCw@2015-06-19 | CC | 0.031% | 196.6% | 1068 |
| CRS@2004-01-02 | CRS | -0.030% | -190.3% | 2517 |
| ROG@2004-01-02 | ROG | 0.029% | 188.1% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.029% | 182.9% | 2496 |
| GT@2004-01-02 | GT | 0.028% | 179.9% | 2517 |
| CYBX@2004-01-02 | LIVN | -0.028% | -176.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1599% | 102.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00186 | -84.5% | 0.1571% | 100.6% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1462% | -93.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00149 | 95.2% | 0.1424% | 91.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00090 | 130.0% | 0.1168% | 74.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00113 | 99.8% | 0.1127% | 72.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00119 | -86.4% | 0.1024% | 65.5% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00092 | 108.0% | -0.0990% | -63.4% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00156 | -61.3% | -0.0954% | -61.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00113 | 84.2% | 0.0954% | 61.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.04 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **23,242**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
