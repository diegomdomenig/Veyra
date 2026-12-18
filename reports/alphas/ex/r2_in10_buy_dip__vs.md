# r2_in10_buy_dip__vs

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); confirmed against unconfirmed falls: names with a live purchase after a fall (Z <= -2, L = 10) score its DEC(min(-Z, 4) / 2, 20), names with a fall of Z(t - 10, t - 1) <= -2 in the last 20 sessions and no such purchase score minus the same DEC over the fall.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.11 / -0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 14% / 69% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.21% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.54 | -0.34 |
| residual Sharpe after momentum and reversal | -0.01 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.17 |
| rank IC x 100 | -0.06 | 0.05 |
| IC t-stat | -0.44 | 0.38 |
| P&L t-stat, gross, unsmoothed | -1.71 | -1.12 |
| Sharpe, gross, best-net half-life | 0.17 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **-0.01** | 0.42 | -0.09 | 0.61 |
| unsmoothed (h0) | -0.54 | -0.35 | 0.12 | -0.24 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.21 | 0.19 | -0.00 | -0.00 | -0.04 | 0.73 | 0.11 | 0.26 | 0.16 | -0.30 | -0.37 | -0.32 | -0.32 | 0.17 | 0.63 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | -0.54 | -3.03% | 1.61% | 12.8% |
| 2 | -1.20 | -0.53 | -2.54% | 1.18% | 9.3% |
| 5 | -1.08 | -0.49 | -2.27% | 0.99% | 7.9% |
| 10 | -0.85 | -0.34 | -1.80% | 0.83% | 6.6% |
| 20 | -0.59 | -0.16 | -1.27% | 0.67% | 5.3% |
| 40 | -0.28 | 0.06 | -0.66% | 0.55% | 4.4% |
| 60 | -0.13 | 0.17 | -0.33% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.04 | -0.05 | -0.07 | -0.09 | -0.13 | -0.07 | -0.06 | -0.05 | -0.08 | -0.08 | -0.15 | -0.17 | -0.17 | -0.19 | -0.16 | -0.10 | -0.10 | -0.18 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.67 | -1.06 | -1.45 | -0.60 | -1.67 | -1.06 | -1.45 |
| 2013 | 0.25 | 1.56 | 1.19 | 1.39 | 0.21 | 1.56 | 1.19 |
| 2014 | -0.25 | 0.98 | 0.68 | 1.22 | 0.37 | 0.98 | 0.68 |
| 2015 | 0.08 | 0.77 | 0.54 | 0.47 | -0.39 | 0.77 | 0.54 |
| 2016 | 0.59 | -2.28 | -2.64 | -1.23 | -2.25 | -2.28 | -2.64 |
| 2017 | 0.06 | -0.55 | -0.92 | -1.00 | -2.17 | -0.55 | -0.92 |
| 2018 | 0.17 | 1.37 | 1.02 | -0.88 | -2.10 | 1.37 | 1.02 |
| 2019 | 0.45 | -0.21 | -0.55 | -1.30 | -2.43 | -0.21 | -0.55 |
| 2020 | -0.89 | 0.12 | -0.11 | -1.54 | -2.07 | 0.12 | -0.11 |
| 2021 | -0.36 | 0.61 | 0.30 | -1.24 | -1.98 | 0.61 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: -107% of the gross P&L (14% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.27% against 0.43%).
- Against the market: long side 0.22% a year (Sharpe 0.19), short side 0.21% (Sharpe 0.13; positive = its names lagged the market); long share 50%. Raw: long 8.08%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | 0.53% | 0.56 | 0.34 |
| mid | -53% | -0.23% | -0.19 | 0.34 |
| high | 30% | 0.13% | 0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.056% | 13.1% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.051% | -12.0% | 1951 |
| SPWRA@2008-09-30 | SPWR | 0.043% | 10.1% | 2331 |
| SDRL@2010-04-15 | SDRL | 0.037% | 8.6% | 1151 |
| SOLR@2008-07-24 |  | 0.036% | 8.5% | 506 |
| TROX@2012-06-18 | TROX | 0.036% | 8.4% | 1658 |
| CWH@2016-10-07 | CWH | 0.035% | 8.3% | 1070 |
| FTAI@2015-05-15 | FTAI | 0.035% | 8.2% | 442 |
| CSTM@2013-05-23 | CSTM | 0.034% | 8.0% | 1702 |
| TEN@2004-01-02 | TEN | 0.033% | 7.7% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00155 | 295.4% | -0.4576% | -10.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00151 | 140.1% | 0.2111% | 4.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00144 | 146.0% | -0.2098% | -4.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00094 | 199.7% | 0.1886% | 4.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00197 | 83.0% | -0.1634% | -3.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00237 | 68.6% | 0.1628% | 3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00092 | 170.8% | -0.1567% | -3.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00129 | 119.6% | -0.1544% | -3.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00177 | 85.8% | 0.1517% | 3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00109 | 134.8% | 0.1472% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.54

- Top 1% of name-days: 270% of the gross P&L (17% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.62 (return a year -1.31% against -1.17%).
- Against the market: long side -0.34% a year (Sharpe -0.35), short side -0.84% (Sharpe -0.36; positive = its names lagged the market); long share 29%. Raw: long 7.53%, short -8.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | -0.27% | -0.26 | 0.34 |
| mid | 21% | -0.25% | -0.23 | 0.34 |
| high | 55% | -0.65% | -0.64 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATRA@2014-10-16 | ATRA | -0.074% | 6.3% | 1574 |
| EVH@2015-06-05 | EVH | -0.061% | 5.2% | 1300 |
| KPTI@2013-11-06 | KPTI | 0.051% | -4.3% | 1699 |
| PCG@2004-01-02 | PCG | -0.046% | 3.9% | 2517 |
| SOLR@2008-07-24 |  | 0.044% | -3.8% | 506 |
| UNT@2004-01-02 | UNT | -0.044% | 3.7% | 1929 |
| CCXI@2012-02-08 | CCXI | 0.043% | -3.7% | 483 |
| ESPR@2013-06-26 | ESPR | -0.042% | 3.6% | 1762 |
| SGMO@2004-01-02 | SGMO | -0.039% | 3.4% | 1890 |
| PCR@2004-01-02 | TPC | -0.039% | 3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00526 | -61.9% | 0.3256% | -2.8% |  |
| 2020-06-25 | FTCH@2018-09-21 | FTCH | -0.01312 | 19.4% | -0.2541% | 2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00233 | -87.3% | 0.2031% | -1.7% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00185 | 103.9% | -0.1918% | 1.6% |  |
| 2020-07-28 | LRW@2004-01-02 | TBI | -0.00821 | 23.3% | -0.1915% | 1.6% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.00310 | -60.0% | 0.1860% | -1.6% |  |
| 2016-06-07 | LDRH@2013-10-09 | LDRH | -0.00290 | 63.8% | -0.1853% | 1.6% |  |
| 2020-07-29 | ALEC@2019-02-07 | ALEC | -0.00783 | -23.6% | 0.1845% | -1.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00242 | 74.6% | -0.1808% | 1.5% |  |
| 2020-06-11 | RETA@2016-05-26 | RETA | -0.00634 | 28.1% | -0.1779% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.10 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **40,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
