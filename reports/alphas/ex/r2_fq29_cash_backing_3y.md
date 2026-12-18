# r2_fq29_cash_backing_3y

Cash backing over 12 quarters: (sum of free cash flow - sum of net income) / average assets, annualised (at least 6 of the 12 quarters); ex-financials.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.75% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.58 |
| residual Sharpe after momentum and reversal | 0.65 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.49 |
| rank IC x 100 | 0.03 | -0.08 |
| IC t-stat | 0.39 | -0.79 |
| P&L t-stat, gross, unsmoothed | 2.11 | 1.85 |
| Sharpe, gross, best-net half-life | 0.66 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.35 |
| best-net half-life | 0 | 0 |
| style R² | 0.31 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.65** | 0.13 | -0.05 | 0.12 |
| unsmoothed (h0) | 0.66 | 0.65 | 0.13 | -0.05 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.05 | 0.25 | -0.03 | -0.01 | 0.11 | 0.26 | 0.09 | 0.10 | -0.05 | -0.26 | -0.32 | -0.46 | -0.22 | 0.21 | 0.31 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.66 | 0.59% | 0.34% | 2.7% |
| 2 | 0.32 | 0.62 | 0.58% | 0.30% | 2.4% |
| 5 | 0.32 | 0.62 | 0.58% | 0.29% | 2.3% |
| 10 | 0.32 | 0.62 | 0.58% | 0.28% | 2.2% |
| 20 | 0.33 | 0.62 | 0.58% | 0.27% | 2.2% |
| 40 | 0.30 | 0.59 | 0.53% | 0.27% | 2.1% |
| 60 | 0.28 | 0.57 | 0.49% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | -0.01 | -0.00 | -0.00 | -0.01 | -0.01 | -0.00 | -0.00 | -0.00 | 0.00 | 0.00 | 0.00 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.07 | 0.58 | 1.07 | 0.58 | 1.07 | 0.58 |
| 2013 | -0.07 | 0.37 | -0.10 | 0.37 | -0.10 | 0.37 | -0.10 |
| 2014 | 0.42 | 1.92 | 1.55 | 1.92 | 1.55 | 1.92 | 1.55 |
| 2015 | 0.18 | 1.38 | 1.05 | 1.38 | 1.05 | 1.38 | 1.05 |
| 2016 | -0.21 | -0.58 | -0.85 | -0.58 | -0.85 | -0.58 | -0.85 |
| 2017 | 0.07 | 0.66 | 0.31 | 0.66 | 0.31 | 0.66 | 0.31 |
| 2018 | 0.36 | 1.42 | 1.10 | 1.42 | 1.10 | 1.42 | 1.10 |
| 2019 | -0.27 | -0.44 | -0.78 | -0.44 | -0.78 | -0.44 | -0.78 |
| 2020 | -0.25 | 0.23 | -0.03 | 0.23 | -0.03 | 0.23 | -0.03 |
| 2021 | -0.04 | 1.39 | 1.04 | 1.39 | 1.04 | 1.39 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 71% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.08% against 1.19%).
- Against the market: long side 0.45% a year (Sharpe 0.27), short side 0.75% (Sharpe 0.52; positive = its names lagged the market); long share 38%. Raw: long 8.31%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.33 |
| mid | 52% | 0.61% | 0.63 | 0.33 |
| high | 48% | 0.56% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.067% | 5.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.060% | -5.0% | 1574 |
| TTD@2016-09-21 | TTD | -0.058% | -4.9% | 1070 |
| ADPT@2014-06-25 | ADPT | 0.048% | 4.1% | 442 |
| IMMU@2004-01-02 |  | 0.047% | 4.0% | 926 |
| SPWRA@2008-09-30 | SPWR | 0.045% | 3.8% | 2331 |
| W@2014-10-02 | W | 0.045% | 3.8% | 1574 |
| PANW@2012-07-20 | PANW | 0.044% | 3.7% | 2120 |
| BCEI@2011-12-15 |  | 0.044% | 3.7% | 1590 |
| FTNT@2009-11-18 | FTNT | 0.044% | 3.7% | 2429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00132 | 281.1% | 0.3704% | 3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00205 | 172.2% | -0.3536% | -3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00152 | 199.7% | -0.3028% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00198 | 146.0% | -0.2890% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00145 | 168.1% | 0.2430% | 2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00142 | 170.8% | -0.2420% | -2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00076 | 295.4% | 0.2240% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00204 | -92.8% | 0.1896% | 1.6% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00137 | 130.4% | -0.1783% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00139 | 121.7% | -0.1686% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.12 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **51,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
