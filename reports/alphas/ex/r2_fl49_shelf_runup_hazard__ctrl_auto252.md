# r2_fl49_shelf_runup_hazard__ctrl_auto252

FL49 control, automatic shelves: -1 for a firm with an automatic shelf (S-3ASR, F-3ASR, known by 15:30) known in the last 252 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.47 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.27 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -283% / 14% / -38% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.14 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.27 | 0.14 |
| residual Sharpe after momentum and reversal | 0.47 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.09 |
| rank IC x 100 | 0.19 | -0.20 |
| IC t-stat | 1.88 | -2.22 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.47 |
| Sharpe, gross, best-net half-life | 0.29 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.23 |
| best-net half-life | 40 | 2 |
| style R² | 0.12 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.31 | **0.47** | -0.03 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.27 | 0.44 | -0.03 | -0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | -0.25 | 0.04 | 0.01 | -0.15 | -0.14 | 0.15 | -0.10 | 0.09 | 0.05 | 0.06 | 0.22 | 0.06 | -0.13 | 0.12 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.27 | -0.30% | 0.35% | 2.7% |
| 2 | -0.20 | 0.30 | -0.22% | 0.30% | 2.4% |
| 5 | -0.17 | 0.31 | -0.19% | 0.29% | 2.3% |
| 10 | -0.17 | 0.31 | -0.18% | 0.28% | 2.2% |
| 20 | -0.17 | 0.30 | -0.18% | 0.27% | 2.1% |
| 40 | -0.16 | 0.29 | -0.19% | 0.26% | 2.1% |
| 60 | -0.18 | 0.26 | -0.21% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 | 0.19 | 0.20 | 0.21 | 0.22 | 0.21 | 0.20 | 0.21 | 0.20 | 0.21 | 0.22 | 0.21 | 0.22 | 0.22 | 0.23 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.77 | -1.28 | -0.49 | -1.07 | -1.17 | -1.63 |
| 2013 | 0.11 | 0.15 | -0.45 | 0.19 | -0.52 | 0.02 | -0.54 |
| 2014 | 0.45 | -0.04 | -0.51 | -0.05 | -0.59 | 0.26 | -0.19 |
| 2015 | 0.38 | 0.49 | 0.02 | 0.64 | 0.11 | 0.24 | -0.19 |
| 2016 | -0.07 | 0.73 | 0.24 | 0.34 | -0.22 | 1.15 | 0.67 |
| 2017 | 0.29 | -0.16 | -0.68 | -0.03 | -0.62 | -0.11 | -0.60 |
| 2018 | -0.04 | 1.19 | 0.65 | 1.37 | 0.78 | 1.03 | 0.52 |
| 2019 | 0.27 | -0.41 | -0.86 | -0.44 | -0.96 | -0.57 | -0.99 |
| 2020 | 0.21 | -0.05 | -0.49 | -0.59 | -1.07 | 0.06 | -0.37 |
| 2021 | 0.21 | 1.90 | 1.46 | 1.90 | 1.40 | 1.85 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.31

- Top 1% of name-days: -283% of the gross P&L (14% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.29% against 0.35%).
- Against the market: long side 0.30% a year (Sharpe 0.41), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 86%. Raw: long 8.17%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 157% | 0.54% | 0.79 | 0.21 |
| mid | -25% | -0.09% | -0.10 | 0.33 |
| high | -32% | -0.11% | -0.17 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.052% | -15.1% | 985 |
| EXAS@2004-01-02 | EXAS | -0.051% | -14.9% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.049% | -14.3% | 2517 |
| BLUE@2013-06-19 | BLUE | -0.048% | -13.8% | 1826 |
| TTWO@2004-01-02 | TTWO | -0.046% | -13.5% | 2517 |
| GME@2004-01-02 | GME | -0.045% | -13.1% | 2285 |
| CDIS@2004-01-02 | HLX | 0.044% | 12.8% | 1968 |
| BCEI@2011-12-15 |  | 0.039% | 11.4% | 1548 |
| KPTI@2013-11-06 | KPTI | 0.039% | 11.3% | 1657 |
| ENDP@2004-01-02 | ENDP | 0.038% | 11.2% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00169 | 130.0% | -0.2200% | -6.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00183 | 119.6% | -0.2187% | -6.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2071% | 6.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00177 | 101.1% | -0.1786% | -5.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00172 | 103.9% | -0.1782% | -5.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00183 | -92.8% | 0.1695% | 4.9% | yes |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00218 | -72.3% | 0.1580% | 4.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00187 | 73.9% | -0.1379% | -4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00097 | 134.8% | -0.1306% | -3.8% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | -0.00200 | -64.7% | 0.1296% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -330% of the gross P&L (14% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.26% against 0.30%).
- Against the market: long side 0.27% a year (Sharpe 0.35), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 86%. Raw: long 8.13%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 0.48% | 0.70 | 0.21 |
| mid | -14% | -0.04% | -0.05 | 0.33 |
| high | -47% | -0.14% | -0.22 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.055% | -18.5% | 985 |
| GME@2004-01-02 | GME | -0.049% | -16.4% | 2285 |
| EXAS@2004-01-02 | EXAS | -0.044% | -14.7% | 2517 |
| TTWO@2004-01-02 | TTWO | -0.044% | -14.7% | 2517 |
| BLUE@2013-06-19 | BLUE | -0.042% | -14.2% | 1826 |
| BCEI@2011-12-15 |  | 0.042% | 14.2% | 1548 |
| TSLA@2010-06-29 | TSLA | -0.042% | -14.1% | 2517 |
| CDIS@2004-01-02 | HLX | 0.042% | 14.1% | 1968 |
| ENDP@2004-01-02 | ENDP | 0.038% | 12.7% | 1948 |
| AVII@2004-01-02 | SRPT | -0.037% | -12.5% | 2286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00166 | 130.0% | -0.2160% | -7.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00172 | 119.6% | -0.2062% | -6.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00064 | 295.4% | 0.1894% | 6.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00176 | 101.1% | -0.1783% | -6.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00181 | -92.8% | 0.1675% | 5.6% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00160 | 103.9% | -0.1667% | -5.6% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00209 | -72.3% | 0.1510% | 5.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00180 | 73.9% | -0.1328% | -4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00096 | 134.8% | -0.1292% | -4.4% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | -0.00194 | -64.7% | 0.1254% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.05 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **50,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
