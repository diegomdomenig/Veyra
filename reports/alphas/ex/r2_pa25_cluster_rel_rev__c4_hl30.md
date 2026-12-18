# r2_pa25_cluster_rel_rev__c4_hl30

__c4 with the half-life capped at 30 sessions.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.57** |
| Sharpe, gross, unsmoothed | 1.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.45 / 1.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.59 / 1.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.85 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.25 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 11.3% |
| cost-model cost a year | 3.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 1.02% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.57 | 1.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.57 | 1.14 |
| residual Sharpe after momentum and reversal | 1.45 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.59 | 1.16 |
| rank IC x 100 | 0.17 | 0.13 |
| IC t-stat | 1.82 | 1.25 |
| P&L t-stat, gross, unsmoothed | 3.85 | 3.17 |
| Sharpe, gross, best-net half-life | 1.37 | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.20 |
| best-net half-life | 10 | 10 |
| style R² | 0.32 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.57 | **1.45** | -0.01 | 0.34 | 0.49 |
| unsmoothed (h0) | 1.57 | 1.45 | -0.01 | 0.34 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.29 | 0.03 | -0.11 | 0.07 | 0.23 | -0.17 | -0.40 | -0.01 | -0.28 | 0.11 | 0.21 | 0.11 | 0.12 | -0.01 | 0.32 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 1.57 | -2.28% | 4.90% | 38.9% |
| 2 | -0.01 | 1.48 | -0.01% | 2.41% | 19.2% |
| 5 | 0.23 | 1.49 | 0.36% | 1.77% | 14.0% |
| 10 | 0.28 | 1.37 | 0.42% | 1.43% | 11.3% |
| 20 | 0.25 | 1.06 | 0.39% | 0.98% | 7.8% |
| 40 | 0.16 | 0.73 | 0.26% | 0.68% | 5.4% |
| 60 | 0.12 | 0.61 | 0.21% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.12 | 0.12 | 0.07 | 0.08 | 0.11 | 0.09 | 0.10 | 0.12 | 0.08 | 0.04 | -0.00 | 0.03 | 0.01 | 0.04 | 0.06 | 0.04 | -0.02 | -0.05 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.90 | -1.26 | 2.90 | -1.26 | 1.50 | 0.22 |
| 2013 | 0.03 | 0.22 | -4.83 | 0.22 | -4.83 | 0.12 | -1.69 |
| 2014 | 0.17 | 0.24 | -3.87 | 0.24 | -3.87 | 0.88 | -0.46 |
| 2015 | 0.16 | 1.75 | -2.08 | 1.75 | -2.08 | 0.64 | -0.64 |
| 2016 | 0.24 | 0.87 | -2.97 | 0.87 | -2.97 | 1.82 | 0.56 |
| 2017 | 0.26 | 2.08 | -2.09 | 2.08 | -2.09 | 1.97 | 0.45 |
| 2018 | -0.23 | 0.70 | -3.62 | 0.70 | -3.62 | 0.60 | -0.83 |
| 2019 | 0.08 | 1.95 | -1.78 | 1.95 | -1.78 | 1.68 | 0.34 |
| 2020 | 0.67 | 2.87 | 1.56 | 2.87 | 1.56 | 2.24 | 1.67 |
| 2021 | -0.01 | 1.63 | -0.79 | 1.63 | -0.79 | 1.77 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.57

- Top 1% of name-days: 71% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.59 (return a year 2.87% against 2.87%).
- Against the market: long side 1.41% a year (Sharpe 1.15), short side 1.46% (Sharpe 1.11; positive = its names lagged the market); long share 49%. Raw: long 9.29%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.76% | 0.87 | 0.29 |
| mid | 30% | 0.86% | 0.89 | 0.33 |
| high | 44% | 1.26% | 1.40 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | 0.041% | 1.4% | 1933 |
| SEDG@2015-03-26 | SEDG | 0.039% | 1.4% | 1304 |
| ARMK@2013-12-12 | ARMK | 0.039% | 1.3% | 417 |
| UAUA@2006-02-02 | UAL | 0.037% | 1.3% | 2266 |
| SPWRA@2008-09-30 | SPWR | 0.036% | 1.3% | 1932 |
| HA@2004-01-02 | HA | -0.035% | -1.2% | 1880 |
| BANR@2004-01-02 | BANR | 0.033% | 1.2% | 1425 |
| DATA@2013-05-17 |  | 0.033% | 1.2% | 978 |
| PHM@2004-01-02 | PHM | 0.033% | 1.2% | 2036 |
| MUR@2004-01-02 | MUR | 0.033% | 1.2% | 1566 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00212 | 95.1% | -0.2014% | -0.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00175 | 114.4% | 0.1998% | 0.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00242 | 64.9% | 0.1572% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00135 | 108.0% | -0.1460% | -0.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00190 | -73.9% | 0.1403% | 0.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00151 | 92.5% | 0.1401% | 0.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00171 | -81.4% | -0.1394% | -0.5% | yes |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00182 | -72.3% | -0.1314% | -0.5% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00176 | 72.4% | -0.1278% | -0.4% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00246 | -49.4% | 0.1219% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.12 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **48,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
