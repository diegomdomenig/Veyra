# r2_pa57_ll_big_small_ind__ctrl_ind_plain

Control: the industry equal-weighted aggregate (every name scored) on bars to t-1, matched-lag gamma.

Family PX-A, catalogue idea PA57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.25 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.20 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.70 |
| Sharpe, net, traded one session later | -1.55 |
| Sharpe, net of the cost model ($100M) | -4.37 |
| annual return, net of 5 bps | -2.42% |
| daily turnover | 16.7% |
| cost-model cost a year | 6.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.35 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.17 | 0.17 |
| residual Sharpe after momentum and reversal | 0.25 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.35 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.26 | 0.42 |
| P&L t-stat, gross, unsmoothed | 0.54 | 0.57 |
| Sharpe, gross, best-net half-life | -0.04 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.58 | -1.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.20 | **0.25** | -0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.17 | 0.23 | -0.01 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.06 | -0.02 | 0.04 | 0.01 | -0.07 | 0.00 | -0.07 | 0.03 | 0.04 | 0.09 | 0.10 | 0.10 | -0.05 | 0.02 | -1.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.71 | 0.17 | -15.52% | 15.47% | 122.8% |
| 2 | -8.11 | -0.04 | -10.67% | 10.37% | 82.3% |
| 5 | -5.38 | 0.12 | -7.09% | 7.00% | 55.5% |
| 10 | -3.70 | 0.20 | -4.99% | 5.01% | 39.8% |
| 20 | -2.52 | 0.19 | -3.52% | 3.54% | 28.1% |
| 40 | -1.82 | 0.07 | -2.67% | 2.51% | 19.9% |
| 60 | -1.58 | -0.04 | -2.42% | 2.10% | 16.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | -0.04 | -0.02 | -0.05 | 0.01 | 0.06 | 0.01 | -0.08 | 0.06 | 0.09 | -0.00 | -0.13 | 0.02 | 0.03 | -0.01 | 0.02 | -0.05 | -0.02 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -0.35 | -5.17 | -0.26 | -16.01 | -0.12 | -2.22 |
| 2013 | -0.06 | 0.87 | -4.82 | -1.08 | -19.99 | 0.51 | -1.64 |
| 2014 | -0.08 | -0.14 | -5.62 | 0.23 | -16.81 | -1.03 | -3.17 |
| 2015 | -0.23 | -0.12 | -4.03 | -1.63 | -17.04 | 0.53 | -0.90 |
| 2016 | -0.15 | -0.30 | -4.64 | -0.93 | -14.71 | -0.33 | -2.02 |
| 2017 | -0.09 | -0.92 | -5.31 | 0.09 | -14.35 | -0.87 | -2.67 |
| 2018 | 0.16 | 1.06 | -3.30 | 1.15 | -12.50 | 0.92 | -0.75 |
| 2019 | 0.01 | -0.27 | -3.80 | 1.01 | -12.58 | -0.35 | -1.60 |
| 2020 | 0.22 | 0.46 | -2.00 | 1.27 | -6.21 | -1.17 | -2.22 |
| 2021 | 0.19 | 1.47 | -2.00 | 0.28 | -11.63 | 1.61 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.20

- Top 1% of name-days: 25% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.26% against 0.27%).
- Against the market: long side 1.04% a year (Sharpe 0.81), short side -0.76% (Sharpe -0.62; positive = its names lagged the market); long share 379%. Raw: long 8.91%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | 0.34% | 0.33 | 0.33 |
| mid | 124% | 0.34% | 0.41 | 0.33 |
| high | -147% | -0.40% | -0.56 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.045% | 16.4% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.043% | 15.6% | 1467 |
| PBYI@2012-10-19 | PBYI | -0.040% | -14.8% | 1823 |
| ZAGG@2009-11-10 | ZAGG | -0.039% | -14.4% | 875 |
| GTLS@2006-07-26 | GTLS | 0.039% | 14.4% | 2517 |
| GES@2004-01-02 | GES | 0.037% | 13.6% | 2517 |
| MW@2004-01-02 | TLRD | -0.037% | -13.4% | 1946 |
| SAVE@2011-05-26 | SAVE | -0.036% | -13.3% | 2284 |
| MGNX@2013-10-10 | MGNX | -0.036% | -13.3% | 1395 |
| ARQL@2004-01-02 |  | 0.036% | 13.0% | 41 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00189 | 193.5% | 0.3657% | 13.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00301 | 103.9% | 0.3125% | 11.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00147 | 171.6% | 0.2520% | 9.2% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00342 | 72.0% | -0.2464% | -9.0% |  |
| 2016-07-08 | JUNO@2014-12-19 | JUNO | 0.00698 | -31.9% | -0.2226% | -8.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00128 | 170.8% | -0.2183% | -8.0% |  |
| 2018-04-10 | SPPI@2004-01-02 | SPPI | 0.00498 | 41.9% | 0.2088% | 7.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00209 | 92.8% | 0.1935% | 7.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1912% | -7.0% |  |
| 2018-05-09 | ZAGG@2009-11-10 | ZAGG | -0.00742 | 25.7% | -0.1902% | -6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 144% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.20% against 0.20%).
- Against the market: long side 0.22% a year (Sharpe 0.23), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 111%. Raw: long 8.10%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 0.26% | 0.30 | 0.34 |
| mid | 93% | 0.19% | 0.26 | 0.33 |
| high | -121% | -0.24% | -0.38 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LACO@2004-01-02 | GDEN | 0.044% | 22.1% | 455 |
| TRGP@2010-12-07 | TRGP | -0.039% | -19.7% | 2409 |
| MGNX@2013-10-10 | MGNX | -0.034% | -16.9% | 1375 |
| BCEI@2011-12-15 |  | -0.033% | -16.8% | 1315 |
| OKE@2004-01-02 | OKE | -0.033% | -16.7% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.033% | 16.6% | 2517 |
| DTC@2004-01-02 | UFS | 0.032% | 16.3% | 2367 |
| FARO@2004-01-02 | FARO | -0.032% | -16.3% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.032% | 16.0% | 1488 |
| VG@2006-05-24 | VG | 0.031% | 15.7% | 1346 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00122 | 230.9% | -0.2816% | -14.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00116 | 193.5% | 0.2251% | 11.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00099 | 170.8% | -0.1696% | -8.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1501% | 7.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1326% | 6.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00121 | 106.0% | -0.1280% | -6.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00114 | 103.9% | -0.1186% | -6.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00114 | 98.0% | -0.1115% | -5.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00120 | 92.5% | -0.1107% | -5.6% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00167 | -62.3% | -0.1037% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.07 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **86,655**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
