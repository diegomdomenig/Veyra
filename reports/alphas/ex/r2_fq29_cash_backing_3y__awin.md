# r2_fq29_cash_backing_3y__awin

As the main score over the mean of assets now and 4, 8 and 12 quarters earlier (the window's assets).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 13% / 23% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.74% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.54 |
| residual Sharpe after momentum and reversal | 0.58 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.46 |
| rank IC x 100 | 0.04 | -0.08 |
| IC t-stat | 0.48 | -0.69 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.71 |
| Sharpe, gross, best-net half-life | 0.61 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.31 |
| best-net half-life | 0 | 0 |
| style R² | 0.35 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.58** | 0.15 | -0.04 | 0.14 |
| unsmoothed (h0) | 0.61 | 0.58 | 0.15 | -0.04 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.06 | 0.27 | -0.03 | -0.02 | 0.12 | 0.29 | 0.08 | 0.15 | -0.06 | -0.29 | -0.34 | -0.48 | -0.25 | 0.25 | 0.35 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.61 | 0.55% | 0.35% | 2.7% |
| 2 | 0.28 | 0.58 | 0.53% | 0.30% | 2.4% |
| 5 | 0.29 | 0.58 | 0.54% | 0.29% | 2.3% |
| 10 | 0.29 | 0.57 | 0.53% | 0.28% | 2.2% |
| 20 | 0.28 | 0.57 | 0.52% | 0.27% | 2.2% |
| 40 | 0.26 | 0.55 | 0.48% | 0.27% | 2.1% |
| 60 | 0.24 | 0.53 | 0.45% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.00 | 0.01 | 0.01 | 0.00 | 0.00 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.06 | 0.57 | 1.06 | 0.57 | 1.06 | 0.57 |
| 2013 | -0.07 | 0.35 | -0.12 | 0.35 | -0.12 | 0.35 | -0.12 |
| 2014 | 0.41 | 1.90 | 1.54 | 1.90 | 1.54 | 1.90 | 1.54 |
| 2015 | 0.19 | 1.41 | 1.09 | 1.41 | 1.09 | 1.41 | 1.09 |
| 2016 | -0.23 | -0.70 | -0.96 | -0.70 | -0.96 | -0.70 | -0.96 |
| 2017 | 0.10 | 0.69 | 0.35 | 0.69 | 0.35 | 0.69 | 0.35 |
| 2018 | 0.38 | 1.38 | 1.07 | 1.38 | 1.07 | 1.38 | 1.07 |
| 2019 | -0.26 | -0.44 | -0.77 | -0.44 | -0.77 | -0.44 | -0.77 |
| 2020 | -0.14 | 0.35 | 0.10 | 0.35 | 0.10 | 0.35 | 0.10 |
| 2021 | -0.09 | 0.98 | 0.64 | 0.98 | 0.64 | 0.98 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 70% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.06% against 1.14%).
- Against the market: long side 0.42% a year (Sharpe 0.23), short side 0.74% (Sharpe 0.51; positive = its names lagged the market); long share 36%. Raw: long 8.28%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.02% | -0.02 | 0.33 |
| mid | 55% | 0.63% | 0.63 | 0.33 |
| high | 47% | 0.54% | 0.71 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.065% | 5.7% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.061% | -5.3% | 1574 |
| TTD@2016-09-21 | TTD | -0.060% | -5.3% | 1070 |
| ADPT@2014-06-25 | ADPT | 0.049% | 4.3% | 442 |
| IMMU@2004-01-02 |  | 0.048% | 4.2% | 926 |
| W@2014-10-02 | W | 0.046% | 4.0% | 1574 |
| FTNT@2009-11-18 | FTNT | 0.046% | 4.0% | 2429 |
| BCEI@2011-12-15 |  | 0.045% | 4.0% | 1590 |
| PANW@2012-07-20 | PANW | 0.045% | 3.9% | 2120 |
| DXCM@2005-04-14 | DXCM | 0.044% | 3.8% | 2432 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00132 | 281.1% | 0.3706% | 3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00208 | 172.2% | -0.3587% | -3.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00152 | 199.7% | -0.3030% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00200 | 146.0% | -0.2925% | -2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00082 | 295.4% | 0.2427% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00143 | 168.1% | 0.2400% | 2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00135 | 170.8% | -0.2311% | -2.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00204 | -92.8% | 0.1894% | 1.7% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00148 | 121.7% | -0.1799% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00132 | 130.4% | -0.1722% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.13 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **51,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
