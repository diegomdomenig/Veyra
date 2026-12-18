# r2_pr46_lottery_x_cgo

Lot x xr(CGO): lottery composite (SMAX, QS, iv63) times capital-gains overhang.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.75 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -160% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.76 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.06 |
| residual Sharpe after momentum and reversal | 0.45 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.85 |
| rank IC x 100 | 0.19 | 0.19 |
| IC t-stat | 3.33 | 3.02 |
| P&L t-stat, gross, unsmoothed | -0.24 | -0.20 |
| Sharpe, gross, best-net half-life | 0.63 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.45** | 0.18 | 0.03 | 0.26 |
| unsmoothed (h0) | -0.08 | -0.15 | 0.10 | -0.03 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.17 | 0.12 | -0.03 | -0.09 | 0.46 | -0.07 | 0.22 | 0.34 | -0.12 | -0.13 | 0.11 | -0.03 | 0.06 | 0.41 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.08 | -0.08 | -2.93% | 2.56% | 20.3% |
| 2 | -1.07 | 0.00 | -1.54% | 1.30% | 10.3% |
| 5 | -0.68 | 0.12 | -1.00% | 0.92% | 7.3% |
| 10 | -0.36 | 0.27 | -0.55% | 0.71% | 5.6% |
| 20 | -0.07 | 0.44 | -0.11% | 0.54% | 4.3% |
| 40 | 0.15 | 0.57 | 0.25% | 0.43% | 3.4% |
| 60 | 0.24 | 0.63 | 0.40% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.18 | 0.17 | 0.18 | 0.17 | 0.18 | 0.17 | 0.17 | 0.17 | 0.18 | 0.21 | 0.21 | 0.20 | 0.19 | 0.21 | 0.24 | 0.24 | 0.24 | 0.26 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.41 | -0.07 | 0.39 | -2.12 | 0.41 | -0.07 |
| 2013 | 0.31 | 1.10 | 0.57 | 0.83 | -1.98 | 1.10 | 0.57 |
| 2014 | 0.50 | 0.45 | -0.02 | 1.35 | -1.05 | 0.45 | -0.02 |
| 2015 | 0.15 | 1.57 | 1.13 | -0.22 | -2.58 | 1.57 | 1.13 |
| 2016 | 0.21 | 0.26 | -0.18 | 0.19 | -2.07 | 0.26 | -0.18 |
| 2017 | 0.05 | 0.93 | 0.50 | -0.00 | -2.40 | 0.93 | 0.50 |
| 2018 | 0.05 | 1.46 | 1.01 | 0.03 | -2.57 | 1.46 | 1.01 |
| 2019 | 0.18 | 0.42 | 0.03 | 0.58 | -1.76 | 0.42 | 0.03 |
| 2020 | -0.12 | 0.16 | -0.13 | -1.46 | -2.71 | 0.16 | -0.13 |
| 2021 | 0.21 | 0.43 | 0.16 | -0.52 | -2.10 | 0.43 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: -160% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.19% against 1.04%).
- Against the market: long side 0.70% a year (Sharpe 0.76), short side 0.34% (Sharpe 0.30; positive = its names lagged the market); long share 68%. Raw: long 8.57%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.21% | 0.15 | 0.34 |
| mid | 63% | 0.65% | 0.65 | 0.32 |
| high | 17% | 0.17% | 0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.051% | -4.9% | 1560 |
| GNRC@2010-02-11 | GNRC | 0.041% | 4.0% | 2400 |
| RNG@2013-09-27 | RNG | 0.041% | 4.0% | 1435 |
| GME@2004-01-02 | GME | -0.040% | -3.9% | 2285 |
| AEGR@2010-10-22 | AEGR | 0.039% | 3.8% | 636 |
| ODFL@2004-01-02 | ODFL | -0.039% | -3.7% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.038% | -3.7% | 1415 |
| DVAX@2004-02-19 | DVAX | 0.038% | 3.6% | 1009 |
| PACB@2010-10-27 | PACB | 0.036% | 3.5% | 699 |
| ARVN@2018-09-27 | ARVN | -0.036% | -3.5% | 345 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00150 | 230.9% | -0.3464% | -3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00146 | 168.1% | -0.2461% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2193% | -2.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00218 | 95.1% | -0.2077% | -2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00205 | 98.0% | 0.2010% | 1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00184 | 95.9% | -0.1767% | -1.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00215 | 76.3% | -0.1644% | -1.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00195 | 83.4% | 0.1626% | 1.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00184 | 86.9% | -0.1601% | -1.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00170 | 92.5% | -0.1570% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 1448% of the gross P&L (12% of the absolute contributions); top 10 names: 216%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.02% against -0.12%).
- Against the market: long side 0.13% a year (Sharpe 0.16), short side -0.25% (Sharpe -0.27; positive = its names lagged the market); long share -109%. Raw: long 8.02%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | -0.14% | -0.12 | 0.34 |
| mid | -36% | 0.04% | 0.05 | 0.32 |
| high | 20% | -0.02% | -0.03 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.037% | 31.5% | 985 |
| CLVS@2011-11-16 | CLVS | 0.037% | -31.3% | 1731 |
| NAV@2004-01-02 |  | -0.034% | 29.3% | 2391 |
| DXPE@2004-01-02 | DXPE | -0.034% | 29.1% | 2161 |
| PCR@2004-01-02 | TPC | -0.033% | 27.9% | 2517 |
| LEAF@2013-10-16 | OMF | -0.031% | 26.7% | 1605 |
| OAS@2010-06-17 | OAS | -0.031% | 26.2% | 1875 |
| LXU@2004-01-02 | LXU | -0.030% | 25.9% | 1592 |
| ANGI@2011-11-17 | ANGI | -0.030% | 25.3% | 1853 |
| OMI@2004-01-02 | OMI | -0.030% | 25.3% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00123 | 230.9% | -0.2844% | 24.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00111 | 193.5% | 0.2156% | -18.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00103 | 172.2% | -0.1768% | 15.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00108 | 145.0% | -0.1572% | 13.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00088 | 170.8% | -0.1506% | 12.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00224 | 65.2% | -0.1459% | 12.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00122 | 106.0% | -0.1295% | 11.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00133 | 95.9% | -0.1276% | 10.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00129 | 98.0% | 0.1268% | -10.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00105 | 119.6% | -0.1259% | 10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.26 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **26,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
