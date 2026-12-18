# r2_pr58_liq_shock__mix

Mean of the ranks of __to63 and __xpx (turnover shock and price-free Amihud shock).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.19 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.09 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 1.10 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.84 | 0.94 |
| residual Sharpe after momentum and reversal | 1.19 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 1.00 |
| rank IC x 100 | 0.13 | -0.01 |
| IC t-stat | 1.69 | -0.15 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.89 |
| Sharpe, gross, best-net half-life | 1.13 | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.72 |
| best-net half-life | 60 | 40 |
| style R² | 0.20 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.13 | **1.19** | 0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.84 | 0.85 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.05 | 0.02 | 0.03 | -0.06 | 0.23 | -0.06 | 0.09 | -0.01 | 0.28 | 0.05 | 0.01 | -0.03 | 0.02 | -0.01 | 0.20 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.84 | -0.56% | 1.52% | 12.0% |
| 2 | 0.10 | 0.86 | 0.14% | 0.81% | 6.4% |
| 5 | 0.26 | 0.90 | 0.36% | 0.62% | 4.9% |
| 10 | 0.41 | 0.98 | 0.55% | 0.51% | 4.0% |
| 20 | 0.55 | 1.06 | 0.72% | 0.42% | 3.4% |
| 40 | 0.64 | 1.11 | 0.84% | 0.37% | 2.9% |
| 60 | 0.68 | 1.13 | 0.91% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.14 | 0.14 | 0.15 | 0.14 | 0.12 | 0.13 | 0.15 | 0.15 | 0.16 | 0.16 | 0.18 | 0.18 | 0.19 | 0.19 | 0.20 | 0.20 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.56 | 0.98 | 1.31 | -0.22 | 1.56 | 0.98 |
| 2013 | 0.05 | 0.06 | -0.44 | -0.43 | -1.92 | 0.06 | -0.44 |
| 2014 | 0.39 | 1.99 | 1.48 | 1.28 | -0.39 | 1.99 | 1.48 |
| 2015 | 0.26 | 0.58 | 0.12 | 1.08 | -0.42 | 0.58 | 0.12 |
| 2016 | -0.07 | 1.55 | 1.06 | 1.14 | -0.26 | 1.55 | 1.06 |
| 2017 | 0.01 | 1.12 | 0.63 | 1.19 | -0.53 | 1.12 | 0.63 |
| 2018 | -0.20 | -0.13 | -0.65 | -0.15 | -1.70 | -0.13 | -0.65 |
| 2019 | -0.29 | 0.13 | -0.30 | -1.05 | -2.27 | 0.13 | -0.30 |
| 2020 | 0.33 | 2.90 | 2.48 | 1.60 | 0.75 | 2.90 | 2.48 |
| 2021 | 0.61 | 1.17 | 0.85 | 1.87 | 1.04 | 1.17 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.13

- Top 1% of name-days: 26% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.40% against 1.51%).
- Against the market: long side 0.91% a year (Sharpe 1.06), short side 0.63% (Sharpe 0.67; positive = its names lagged the market); long share 59%. Raw: long 8.76%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.21% | -0.14 | 0.35 |
| mid | 60% | 0.91% | 0.85 | 0.34 |
| high | 54% | 0.81% | 0.98 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.082% | 5.4% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.048% | -3.2% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.047% | 3.1% | 1951 |
| TNDM@2013-11-14 | TNDM | -0.043% | -2.8% | 903 |
| UBNT@2011-10-14 | UI | -0.037% | -2.4% | 2307 |
| IMGN@2004-01-02 | IMGN | 0.036% | 2.4% | 1308 |
| WRLD@2004-01-02 | WRLD | -0.035% | -2.3% | 2379 |
| ICPT@2012-10-11 | ICPT | 0.033% | 2.2% | 2014 |
| STMP@2004-01-02 |  | -0.032% | -2.1% | 2333 |
| MNK@2013-07-01 | MNK | 0.032% | 2.1% | 1283 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00174 | 168.1% | -0.2921% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00109 | 230.9% | -0.2519% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2353% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00068 | 281.1% | 0.1919% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00130 | 146.0% | -0.1898% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1761% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1593% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00117 | 134.8% | 0.1582% | 1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00146 | 97.6% | 0.1424% | 0.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00170 | -81.4% | 0.1381% | 0.9% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 39% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.16% against 1.21%).
- Against the market: long side 0.85% a year (Sharpe 1.09), short side 0.40% (Sharpe 0.42; positive = its names lagged the market); long share 68%. Raw: long 8.70%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.04 | 0.34 |
| mid | 44% | 0.53% | 0.62 | 0.34 |
| high | 61% | 0.74% | 0.84 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.057% | 4.7% | 2285 |
| STMP@2004-01-02 |  | -0.037% | -3.1% | 2321 |
| CLB@2004-01-02 | CLB | -0.034% | -2.8% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.030% | -2.5% | 985 |
| TSRO@2012-06-28 |  | 0.028% | 2.3% | 1395 |
| AGIO@2013-07-24 | AGIO | 0.028% | 2.3% | 1854 |
| WATT@2014-03-28 | WATT | -0.028% | -2.3% | 669 |
| RDUS@2014-06-06 | RDUS | -0.027% | -2.3% | 1655 |
| TNDM@2013-11-14 | TNDM | -0.027% | -2.3% | 903 |
| WRLD@2004-01-02 | WRLD | -0.027% | -2.2% | 2379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00169 | 168.1% | -0.2844% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1800% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1635% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 130.4% | 0.1591% | 1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00054 | 281.1% | 0.1526% | 1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00084 | 172.2% | 0.1442% | 1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00107 | 121.7% | 0.1297% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00122 | 99.8% | -0.1220% | -1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00113 | 106.0% | -0.1202% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00079 | 151.2% | 0.1189% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | -0.03 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **37,606**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
