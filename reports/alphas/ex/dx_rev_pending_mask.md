# dx_rev_pending_mask

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a pending event taken out of the book: an earnings release expected within w sessions, a merger/tender/going-private filing in the last 126 sessions, or a filtered insider purchase in the last 3 (catalogue section 4, interaction 11) [w=5, rank].

Family D, catalogue idea NWx4.11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.99** |
| Sharpe, gross, unsmoothed | 1.79 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 2.28 / 1.59 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 2.04 / 1.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 14% / 5% |
| rank IC (1 session ahead), mean | 0.0099 |
| IC information ratio, annualised | 3.22 |
| IC t-stat (Newey-West, 10 lags) | 6.77 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0099 / 6.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.53 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.80 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 26.7% |
| cost-model cost a year | 9.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.87% / 1.72% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 77% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.99 | **2.28** | -0.04 | 0.68 | 0.63 |
| unsmoothed (h0) | 1.79 | 1.59 | 0.03 | 0.28 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.32 | 0.00 | -0.09 | 0.07 | 0.25 | -0.36 | -0.67 | -0.07 | -0.30 | 0.14 | 0.28 | 0.16 | 0.21 | -0.03 | 0.68 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.18 | 1.79 | -12.88% | 17.08% | 135.6% |
| 2 | -1.39 | 1.89 | -4.41% | 10.17% | 80.7% |
| 5 | -0.13 | 1.99 | -0.42% | 6.53% | 51.8% |
| 10 | 0.19 | 1.77 | 0.59% | 4.60% | 36.5% |
| 20 | 0.33 | 1.54 | 0.97% | 3.37% | 26.7% |
| 40 | 0.32 | 1.25 | 0.94% | 2.54% | 20.1% |
| 60 | 0.27 | 1.08 | 0.82% | 2.21% | 17.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.99 | 0.06 | -0.01 | 0.09 | -0.10 | -0.13 | 0.02 | -0.02 | -0.02 | -0.12 | -0.08 | 0.06 | 0.00 | 0.05 | -0.03 | -0.02 | 0.03 | 0.10 | -0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 3.75 | -0.53 | 1.88 | -10.64 | 3.82 | 1.93 |
| 2013 | 1.30 | 3.32 | -1.91 | 3.55 | -11.28 | 2.59 | 0.09 |
| 2014 | 1.08 | 1.55 | -1.96 | 1.79 | -9.56 | 0.62 | -1.22 |
| 2015 | 1.21 | 1.91 | -1.54 | 3.09 | -8.69 | -0.08 | -1.61 |
| 2016 | 1.25 | 3.19 | -0.29 | 3.33 | -5.59 | 2.62 | 0.79 |
| 2017 | 1.29 | 2.78 | -1.57 | 2.94 | -10.00 | 1.86 | -0.33 |
| 2018 | 0.82 | 3.51 | -0.17 | 3.70 | -7.57 | 0.76 | -0.88 |
| 2019 | 0.84 | 1.19 | -2.16 | 1.29 | -8.39 | 1.94 | 0.38 |
| 2020 | 1.18 | 2.61 | 1.72 | 1.78 | -1.32 | 2.04 | 1.49 |
| 2021 | 0.51 | 1.79 | -0.02 | 0.57 | -4.56 | 1.60 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.99

- Top 1% of name-days: 53% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 2.04 (return a year 6.30% against 6.36%).
- Against the market: long side 3.59% a year (Sharpe 2.11), short side 2.78% (Sharpe 1.62; positive = its names lagged the market); long share 56%. Raw: long 11.47%, short -5.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 2.74% | 2.01 | 0.34 |
| mid | 33% | 2.09% | 1.48 | 0.33 |
| high | 24% | 1.53% | 1.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPPI@2004-01-02 | SPPI | 0.049% | 0.8% | 1369 |
| CRBP@2015-04-16 | CRBP | 0.042% | 0.7% | 851 |
| MGNX@2013-10-10 | MGNX | 0.038% | 0.6% | 1740 |
| THC@2004-01-02 | THC | 0.037% | 0.6% | 2450 |
| METH@2004-01-09 | MEI | 0.033% | 0.5% | 2050 |
| PTCT@2013-06-20 | PTCT | 0.033% | 0.5% | 1825 |
| ASTE@2004-01-02 | ASTE | 0.031% | 0.5% | 2511 |
| SNTA@2007-02-06 | MDGL | 0.030% | 0.5% | 1319 |
| EHTH@2006-10-13 | EHTH | -0.030% | -0.5% | 1817 |
| HDI@2004-01-02 | HOG | 0.030% | 0.5% | 2505 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00332 | 110.5% | 0.3664% | 0.6% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00453 | 51.3% | 0.2324% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00166 | 112.4% | -0.1864% | -0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00194 | 95.2% | -0.1849% | -0.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1751% | 0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00182 | 96.0% | -0.1748% | -0.3% |  |
| 2013-03-13 | SPPI@2004-01-02 | SPPI | -0.00459 | -37.3% | 0.1715% | 0.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00084 | 199.7% | 0.1681% | 0.3% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.00590 | -28.4% | -0.1676% | -0.3% |  |
| 2021-01-29 | EHTH@2006-10-13 | EHTH | 0.00432 | -38.8% | -0.1675% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.79

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.85 (return a year 4.40% against 4.45%).
- Against the market: long side 2.17% a year (Sharpe 1.59), short side 2.28% (Sharpe 1.58; positive = its names lagged the market); long share 49%. Raw: long 10.05%, short -5.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 3.11% | 2.58 | 0.34 |
| mid | 18% | 0.80% | 0.66 | 0.33 |
| high | 12% | 0.54% | 0.57 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.039% | 0.9% | 1694 |
| ZONA@2004-01-02 | RPRX | -0.034% | -0.8% | 626 |
| IPAR@2004-01-02 | IPAR | 0.034% | 0.8% | 2296 |
| VDSI@2004-01-02 | OSPN | 0.033% | 0.8% | 1597 |
| RMTI@2004-01-02 | RMTI | -0.033% | -0.7% | 995 |
| PETS@2004-01-23 | PETS | 0.032% | 0.7% | 2261 |
| SUPN@2012-05-01 | SUPN | 0.031% | 0.7% | 1427 |
| OMER@2009-10-08 | OMER | -0.031% | -0.7% | 1558 |
| MBI@2004-01-02 | MBI | -0.030% | -0.7% | 2199 |
| MOV@2004-01-02 | MOV | 0.029% | 0.7% | 2284 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1820% | -0.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00097 | 172.2% | 0.1668% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1619% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00107 | 151.2% | -0.1612% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1546% | 0.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00141 | 108.0% | 0.1525% | 0.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00110 | 134.8% | -0.1485% | -0.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00208 | -68.0% | -0.1413% | -0.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00069 | 199.7% | 0.1377% | 0.3% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00245 | -55.6% | -0.1359% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.42 | 0.67 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **70,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
