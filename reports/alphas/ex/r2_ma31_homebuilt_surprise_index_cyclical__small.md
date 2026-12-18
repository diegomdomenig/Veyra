# r2_ma31_homebuilt_surprise_index_cyclical__small

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: the main in half S only (ranks 1,001-2,000 by liquidity).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.58 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 6.7% |
| cost-model cost a year | 3.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.38.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.32 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.46 | 0.29 |
| residual Sharpe after momentum and reversal | 0.45 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.30 |
| rank IC x 100 | 0.09 | 0.07 |
| IC t-stat | 1.28 | 0.69 |
| P&L t-stat, gross, unsmoothed | 1.53 | 0.92 |
| Sharpe, gross, best-net half-life | 0.08 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.29 |
| best-net half-life | 20 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.45** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.46 | 0.45 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.02 | 0.01 | -0.04 | 0.01 | 0.00 | -0.05 | -0.02 | 0.01 | 0.00 | 0.03 | -0.03 | 0.03 | -0.05 | 0.01 | 0.01 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.46 | -1.18% | 1.89% | 15.0% |
| 2 | -0.50 | 0.46 | -1.04% | 1.74% | 13.8% |
| 5 | -0.54 | 0.28 | -1.10% | 1.42% | 11.3% |
| 10 | -0.68 | 0.03 | -1.36% | 1.16% | 9.2% |
| 20 | -0.47 | 0.08 | -0.94% | 0.84% | 6.7% |
| 40 | -0.54 | -0.08 | -1.07% | 0.66% | 5.2% |
| 60 | -0.54 | -0.13 | -1.08% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.07 | 0.04 | 0.01 | 0.05 | -0.01 | 0.00 | -0.02 | -0.05 | -0.03 | 0.02 | 0.02 | -0.03 | -0.01 | 0.00 | 0.04 | -0.01 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.30 | 1.03 | 2.30 | 1.03 | 1.49 | 0.73 |
| 2013 | 0.05 | 0.19 | -1.24 | 0.19 | -1.24 | 0.36 | -0.49 |
| 2014 | 0.19 | 1.09 | -0.66 | 1.09 | -0.66 | 1.86 | 0.89 |
| 2015 | -0.26 | -0.49 | -1.33 | -0.49 | -1.33 | -0.13 | -0.67 |
| 2016 | 0.31 | 0.66 | -0.15 | 0.66 | -0.15 | -0.67 | -1.10 |
| 2017 | 0.08 | 0.17 | -0.78 | 0.17 | -0.78 | -0.40 | -0.89 |
| 2018 | 0.05 | 0.84 | -1.05 | 0.84 | -1.05 | 0.71 | -0.00 |
| 2019 | 0.19 | -0.05 | -0.99 | -0.05 | -0.99 | -0.18 | -0.70 |
| 2020 | -0.13 | 0.94 | 0.56 | 0.94 | 0.56 | -0.50 | -0.80 |
| 2021 | 0.15 | -0.40 | -1.46 | -0.40 | -1.46 | -0.37 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 8% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.84% against 0.97%).
- Against the market: long side 1.38% a year (Sharpe 0.60), short side -0.41% (Sharpe -0.18; positive = its names lagged the market); long share 142%. Raw: long 9.25%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 1.05% | 0.67 | 0.66 |
| mid | -8% | -0.08% | -0.07 | 0.34 |
| high | -0% | -0.00% | -0.34 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.108% | 11.2% | 1066 |
| CWH@2016-10-07 | CWH | 0.096% | 9.9% | 453 |
| ANGI@2011-11-17 | ANGI | -0.074% | -7.7% | 1595 |
| CHEF@2011-07-28 | CHEF | 0.073% | 7.5% | 480 |
| FOE@2004-01-02 | FOE | -0.057% | -5.9% | 2309 |
| GTN@2004-01-02 | GTN | 0.054% | 5.6% | 1698 |
| KRA@2009-12-17 | KRA | -0.054% | -5.6% | 2475 |
| AIR@2004-01-02 | AIR | 0.053% | 5.5% | 2517 |
| KALU@2006-07-07 | KALU | -0.051% | -5.3% | 2517 |
| BHL@2004-01-02 | BHLB | -0.049% | -5.1% | 1047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00274 | 171.6% | 0.4698% | 4.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00246 | 121.7% | -0.2997% | -3.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00240 | 124.5% | -0.2986% | -3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 230.9% | 0.2939% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00129 | 193.5% | 0.2500% | 2.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00257 | 88.3% | 0.2273% | 2.4% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00343 | 65.2% | 0.2237% | 2.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00242 | -89.9% | 0.2176% | 2.3% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00238 | 91.1% | 0.2170% | 2.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00254 | 84.2% | -0.2138% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.06 | -2.02 |

## Trials

Trials in this window, every evaluation counted: **71,311**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
