# r2_sh26_svr_deretailed_proxy__w5

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 5 (catalogue window).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 15% / -27% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.45 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.17 |
| residual Sharpe after momentum and reversal | 0.35 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.51 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.62 | -0.85 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.53 |
| Sharpe, gross, best-net half-life | 0.46 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.35** | 0.05 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.30 | 0.34 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | 0.00 | 0.04 | -0.01 | 0.02 | 0.11 | -0.12 | 0.03 | 0.07 | -0.10 | -0.10 | -0.10 | -0.03 | 0.08 | 0.10 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.57 | 0.30 | -4.66% | 4.71% | 37.4% |
| 2 | -2.75 | 0.12 | -2.88% | 2.76% | 21.9% |
| 5 | -1.81 | 0.23 | -1.96% | 1.95% | 15.5% |
| 10 | -1.23 | 0.32 | -1.40% | 1.51% | 11.9% |
| 20 | -0.85 | 0.36 | -1.03% | 1.21% | 9.6% |
| 40 | -0.54 | 0.43 | -0.72% | 1.04% | 8.2% |
| 60 | -0.39 | 0.46 | -0.56% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.08 | -0.09 | -0.07 | -0.05 | -0.04 | -0.03 | 0.00 | 0.02 | 0.03 | 0.05 | 0.05 | 0.03 | 0.02 | 0.01 | 0.00 | 0.01 | 0.02 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -0.01 | -1.18 | 0.09 | -5.90 | -0.01 | -1.18 |
| 2013 | 0.12 | 0.69 | -0.37 | 0.70 | -5.98 | 0.69 | -0.37 |
| 2014 | 0.42 | 2.60 | 1.61 | 2.14 | -3.41 | 2.60 | 1.61 |
| 2015 | 0.28 | 0.77 | -0.27 | 1.28 | -3.97 | 0.77 | -0.27 |
| 2016 | -0.01 | -0.55 | -1.49 | 1.53 | -3.50 | -0.55 | -1.49 |
| 2017 | 0.36 | 0.54 | -0.54 | 2.05 | -3.76 | 0.54 | -0.54 |
| 2018 | -0.41 | 0.97 | -0.02 | -0.59 | -5.24 | 0.97 | -0.02 |
| 2019 | -0.26 | 0.12 | -0.74 | -1.65 | -6.51 | 0.12 | -0.74 |
| 2020 | -0.09 | 0.71 | 0.21 | 0.20 | -3.07 | 0.71 | 0.21 |
| 2021 | -0.44 | -0.81 | -1.51 | -1.82 | -6.01 | -0.81 | -1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: -20% of the gross P&L (15% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.88% against 0.66%).
- Against the market: long side 0.87% a year (Sharpe 0.93), short side -0.20% (Sharpe -0.20; positive = its names lagged the market); long share 130%. Raw: long 8.72%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.23% | -0.25 | 0.33 |
| mid | 87% | 0.57% | 0.63 | 0.33 |
| high | 48% | 0.31% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRTX@2013-07-15 | MRTX | -0.062% | -9.5% | 1040 |
| NVAX@2004-01-02 | NVAX | 0.057% | 8.6% | 877 |
| ZGNX@2010-11-23 | ZGNX | -0.048% | -7.3% | 1538 |
| ACAD@2004-05-27 | ACAD | -0.048% | -7.3% | 2209 |
| CLR@2007-05-15 | CLR | -0.044% | -6.6% | 2517 |
| NBR@2004-01-02 | NBR | 0.040% | 6.0% | 2042 |
| MVIS@2004-01-02 | MVIS | -0.039% | -5.9% | 196 |
| PBYI@2012-10-19 | PBYI | -0.039% | -5.9% | 1915 |
| HEES@2006-01-31 | HEES | 0.038% | 5.8% | 2376 |
| ENPH@2012-03-30 | ENPH | -0.036% | -5.4% | 875 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00126 | 295.4% | -0.3711% | -5.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00570 | 64.4% | -0.3670% | -5.6% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00554 | 50.7% | -0.2807% | -4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00132 | 193.5% | -0.2559% | -3.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00250 | 95.9% | -0.2400% | -3.6% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00461 | 47.1% | -0.2174% | -3.3% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00327 | -63.6% | 0.2078% | 3.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00223 | 92.4% | -0.2061% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1900% | -2.9% |  |
| 2021-04-23 | MVIS@2004-01-02 | MVIS | -0.00475 | 36.8% | -0.1745% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -7% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.47% against 0.31%).
- Against the market: long side 0.72% a year (Sharpe 1.09), short side -0.41% (Sharpe -0.60; positive = its names lagged the market); long share 232%. Raw: long 8.60%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | -0.16% | -0.22 | 0.33 |
| mid | 52% | 0.16% | 0.23 | 0.33 |
| high | 100% | 0.31% | 0.56 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | 0.035% | 11.3% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.034% | -11.1% | 1706 |
| GME@2004-01-02 | GME | 0.033% | 10.9% | 2213 |
| ZGNX@2010-11-23 | ZGNX | -0.033% | -10.8% | 1538 |
| SNTA@2007-02-06 | MDGL | -0.032% | -10.5% | 1207 |
| CTMX@2015-10-08 | CTMX | -0.029% | -9.5% | 910 |
| DBD@2004-01-02 | DBD | 0.029% | 9.4% | 1896 |
| LXU@2004-01-02 | LXU | -0.027% | -8.7% | 1592 |
| AGIO@2013-07-24 | AGIO | 0.026% | 8.6% | 1832 |
| IIVI@2004-01-02 | IIVI | 0.026% | 8.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2600% | -8.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1907% | -6.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1629% | -5.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 130.4% | -0.1450% | -4.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1366% | -4.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00092 | 146.0% | -0.1341% | -4.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00097 | 134.8% | 0.1314% | 4.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1274% | -4.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00088 | 145.0% | -0.1274% | -4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00068 | 172.2% | -0.1171% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | 0.10 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **63,681**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
