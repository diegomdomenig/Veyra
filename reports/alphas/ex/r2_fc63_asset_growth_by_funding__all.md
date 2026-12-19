# r2_fc63_asset_growth_by_funding__all

ret - ext for every name, no growth gate; state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1448% / 12% / 86% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 4.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 4.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | -0.14 |
| residual Sharpe after momentum and reversal | 0.05 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.01 |
| rank IC x 100 | 0.43 | 0.60 |
| IC t-stat | 4.42 | 4.31 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.40 |
| Sharpe, gross, best-net half-life | -0.05 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.33 |
| best-net half-life | 0 | 0 |
| style R² | 0.53 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **0.05** | -0.05 | -0.04 | 0.02 |
| unsmoothed (h0) | -0.05 | 0.05 | -0.05 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | -0.47 | 0.07 | 0.02 | -0.30 | -0.15 | 0.06 | -0.21 | 0.23 | 0.17 | 0.19 | 0.63 | 0.20 | -0.23 | 0.53 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.05 | -0.77% | 0.41% | 3.3% |
| 2 | -0.43 | -0.13 | -0.85% | 0.35% | 2.7% |
| 5 | -0.47 | -0.18 | -0.94% | 0.33% | 2.6% |
| 10 | -0.51 | -0.23 | -1.03% | 0.31% | 2.5% |
| 20 | -0.52 | -0.25 | -1.05% | 0.30% | 2.4% |
| 40 | -0.48 | -0.21 | -0.97% | 0.29% | 2.3% |
| 60 | -0.43 | -0.18 | -0.90% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.40 | 0.38 | 0.37 | 0.37 | 0.36 | 0.35 | 0.35 | 0.34 | 0.34 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.32 | 0.32 | 0.30 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | -0.89 | -1.45 | -0.89 | -1.45 | -0.89 | -1.45 |
| 2013 | 0.22 | -1.13 | -1.65 | -1.13 | -1.65 | -1.13 | -1.65 |
| 2014 | 0.42 | -0.10 | -0.49 | -0.10 | -0.49 | -0.10 | -0.49 |
| 2015 | 0.52 | 1.15 | 0.76 | 1.15 | 0.76 | 1.15 | 0.76 |
| 2016 | 0.68 | 1.48 | 1.12 | 1.48 | 1.12 | 1.48 | 1.12 |
| 2017 | 0.60 | -1.02 | -1.39 | -1.02 | -1.39 | -1.02 | -1.39 |
| 2018 | 0.24 | -0.45 | -0.81 | -0.45 | -0.81 | -0.45 | -0.81 |
| 2019 | -0.21 | -2.17 | -2.56 | -2.17 | -2.56 | -2.17 | -2.56 |
| 2020 | -0.07 | -0.90 | -1.15 | -0.90 | -1.15 | -0.90 | -1.15 |
| 2021 | 1.41 | 1.95 | 1.72 | 1.95 | 1.72 | 1.95 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: 1448% of the gross P&L (12% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.20% against -0.11%).
- Against the market: long side 0.24% a year (Sharpe 0.22), short side -0.36% (Sharpe -0.22; positive = its names lagged the market); long share -192%. Raw: long 8.11%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -369% | 0.40% | 0.39 | 0.31 |
| mid | 97% | -0.10% | -0.10 | 0.34 |
| high | 372% | -0.40% | -0.53 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.059% | 55.1% | 2420 |
| STMP@2004-01-02 |  | 0.045% | -42.3% | 2360 |
| TTD@2016-09-21 | TTD | 0.045% | -41.8% | 1039 |
| AMD@2004-01-02 | AMD | 0.044% | -41.5% | 1532 |
| ALNY@2004-05-28 | ALNY | -0.044% | 41.4% | 2517 |
| AVII@2004-01-02 | SRPT | -0.044% | 41.1% | 2328 |
| ADPT@2014-06-25 | ADPT | -0.041% | 37.8% | 420 |
| FOSL@2004-01-02 | FOSL | -0.039% | 35.9% | 1949 |
| NKTR@2004-01-02 | NKTR | -0.038% | 35.2% | 2476 |
| ALGN@2004-01-02 | ALGN | 0.037% | -34.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2672% | 25.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00122 | 168.1% | -0.2051% | 19.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1822% | 17.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00136 | 124.5% | -0.1695% | 15.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00076 | 199.7% | -0.1523% | 14.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1521% | 14.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00167 | 87.0% | 0.1456% | -13.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00124 | 114.4% | -0.1420% | 13.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00204 | 66.2% | 0.1352% | -12.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00138 | 91.1% | 0.1259% | -11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.40 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **88,027**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
