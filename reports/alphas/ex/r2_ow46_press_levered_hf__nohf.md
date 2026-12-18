# r2_ow46_press_levered_hf__nohf

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; control: ACT filers that are not HF.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.60 / 1.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.47 / 1.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 16% / 5% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 3.78 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.89 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 2.25% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.94% / 1.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.41 | 1.06 |
| residual Sharpe after momentum and reversal | 1.60 | 1.52 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 1.08 |
| rank IC x 100 | 0.40 | 0.48 |
| IC t-stat | 3.78 | 3.03 |
| P&L t-stat, gross, unsmoothed | 3.89 | 3.22 |
| Sharpe, gross, best-net half-life | 1.30 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 | 0.45 |
| best-net half-life | 40 | 40 |
| style R² | 0.14 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.41 | **1.60** | -0.01 | -0.14 | 0.04 |
| unsmoothed (h0) | 1.41 | 1.60 | -0.01 | -0.14 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.13 | 0.04 | -0.05 | 0.08 | 0.28 | 0.03 | 0.17 | 0.05 | -0.21 | -0.21 | -0.21 | -0.19 | 0.18 | 0.14 | 0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 1.41 | -2.13% | 5.64% | 44.8% |
| 2 | 0.07 | 1.23 | 0.19% | 2.74% | 21.8% |
| 5 | 0.25 | 1.11 | 0.64% | 1.97% | 15.6% |
| 10 | 0.46 | 1.14 | 1.17% | 1.50% | 11.9% |
| 20 | 0.74 | 1.27 | 1.89% | 1.13% | 9.0% |
| 40 | 0.87 | 1.30 | 2.25% | 0.87% | 6.9% |
| 60 | 0.83 | 1.22 | 2.19% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.31 | 0.26 | 0.29 | 0.24 | 0.16 | 0.18 | 0.17 | 0.14 | 0.11 | 0.14 | 0.14 | 0.20 | 0.22 | 0.08 | 0.00 | 0.00 | 0.02 | 0.00 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.20 | -2.69 | 1.20 | -2.69 | 1.87 | 1.13 |
| 2013 | 0.19 | 0.13 | -4.01 | 0.13 | -4.01 | 0.64 | -0.08 |
| 2014 | 0.77 | 3.18 | -0.12 | 3.18 | -0.12 | 2.16 | 1.66 |
| 2015 | 0.80 | 2.87 | 0.74 | 2.87 | 0.74 | 2.37 | 1.93 |
| 2016 | 0.60 | 2.40 | 0.41 | 2.40 | 0.41 | 2.40 | 1.90 |
| 2017 | -0.34 | -0.34 | -3.28 | -0.34 | -3.28 | 0.05 | -0.48 |
| 2018 | 0.41 | 1.35 | -1.21 | 1.35 | -1.21 | 2.21 | 1.76 |
| 2019 | 0.43 | 2.18 | -0.17 | 2.18 | -0.17 | 0.59 | 0.10 |
| 2020 | 0.12 | 0.04 | -1.29 | 0.04 | -1.29 | 1.67 | 1.43 |
| 2021 | 0.73 | 2.12 | 0.33 | 2.12 | 0.33 | -0.35 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.41

- Top 1% of name-days: 53% of the gross P&L (16% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 3.80% against 3.76%).
- Against the market: long side 1.91% a year (Sharpe 1.05), short side 1.85% (Sharpe 0.95; positive = its names lagged the market); long share 51%. Raw: long 9.79%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.34% | 0.95 | 0.38 |
| mid | 38% | 1.42% | 1.03 | 0.34 |
| high | 26% | 0.99% | 0.91 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.076% | 2.0% | 2320 |
| ITCI@2014-01-31 | ITCI | -0.057% | -1.5% | 1590 |
| STRP@2013-08-01 |  | 0.051% | 1.4% | 560 |
| BKS@2004-01-02 | BKS | 0.047% | 1.3% | 1654 |
| CEMP@2012-02-03 | CEMP | 0.047% | 1.2% | 476 |
| SRNE@2013-10-25 | SRNE | 0.046% | 1.2% | 880 |
| DO@2004-01-02 | DO | -0.046% | -1.2% | 2034 |
| ARRY@2004-01-02 |  | -0.046% | -1.2% | 1017 |
| MIK@2014-06-27 |  | 0.044% | 1.2% | 1285 |
| AERI@2013-10-25 | AERI | 0.044% | 1.2% | 1718 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00184 | 230.9% | -0.4243% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00189 | 193.5% | -0.3650% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00236 | 151.2% | 0.3567% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00216 | 146.0% | 0.3156% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00267 | 112.4% | -0.2997% | -0.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00225 | 103.9% | 0.2341% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00192 | 119.6% | 0.2293% | 0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00255 | -89.9% | 0.2291% | 0.6% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00209 | 108.0% | -0.2256% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00183 | 121.7% | -0.2223% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.39 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **41,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
