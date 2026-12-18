# r2_ma25_release_day_return_seasonality__pool

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: one pooled t-statistic over the last 72 A-day events of any kind (at least 48), on every A-day eve.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -74% / 12% / 33% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.02 |
| residual Sharpe after momentum and reversal | -0.09 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.16 |
| rank IC x 100 | 0.09 | 0.14 |
| IC t-stat | 0.51 | 0.69 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.06 |
| Sharpe, gross, best-net half-life | 0.15 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.09** | 0.15 | 0.02 | 0.24 |
| unsmoothed (h0) | 0.14 | 0.08 | 0.02 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.21 | 0.14 | -0.13 | 0.14 | 0.45 | -0.07 | 0.38 | 0.08 | -0.28 | -0.24 | -0.19 | -0.24 | 0.23 | 0.35 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.12 | 0.14 | -2.94% | 2.98% | 23.6% |
| 2 | -2.17 | -0.03 | -2.36% | 2.19% | 17.4% |
| 5 | -1.05 | -0.13 | -1.42% | 1.03% | 8.1% |
| 10 | -0.38 | 0.00 | -0.52% | 0.27% | 2.1% |
| 20 | -0.32 | 0.05 | -0.43% | 0.25% | 2.0% |
| 40 | -0.24 | 0.11 | -0.34% | 0.24% | 1.9% |
| 60 | -0.20 | 0.15 | -0.28% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.08 | 0.06 | 0.29 | -0.08 | 0.19 | 0.01 | 0.24 | -0.03 | 0.19 | 0.38 | 0.15 | 0.02 | 0.02 | 0.84 | -0.03 | -0.14 | 0.07 | 0.29 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.65 | 0.26 | -0.12 | -0.73 | -5.74 | 0.26 | -0.12 |
| 2013 | -0.22 | -1.21 | -1.68 | -0.35 | -6.55 | -1.21 | -1.68 |
| 2014 | -0.13 | -0.46 | -0.91 | -0.98 | -6.92 | -0.46 | -0.91 |
| 2015 | 0.57 | -1.29 | -1.78 | 1.19 | -4.89 | -1.29 | -1.78 |
| 2016 | -0.59 | -0.53 | -0.95 | -1.96 | -6.35 | -0.53 | -0.95 |
| 2017 | 1.45 | 0.73 | 0.27 | 2.10 | -3.83 | 0.73 | 0.27 |
| 2018 | 0.77 | -0.24 | -0.63 | 1.14 | -4.49 | -0.24 | -0.63 |
| 2019 | 0.59 | 1.76 | 1.43 | 0.74 | -4.30 | 1.76 | 1.43 |
| 2020 | -0.33 | 0.94 | 0.69 | 0.31 | -3.77 | 0.94 | 0.69 |
| 2021 | -0.47 | -0.05 | -0.35 | -1.09 | -5.79 | -0.05 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -74% of the gross P&L (12% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.35% against 0.21%).
- Against the market: long side 0.55% a year (Sharpe 0.69), short side -0.33% (Sharpe -0.29; positive = its names lagged the market); long share 251%. Raw: long 8.41%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -188% | -0.40% | -0.52 | 0.31 |
| mid | 31% | 0.07% | 0.08 | 0.33 |
| high | 258% | 0.55% | 0.65 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.058% | 27.3% | 757 |
| GME@2004-01-02 | GME | -0.053% | -25.1% | 2283 |
| EXAS@2004-01-02 | EXAS | 0.052% | 24.5% | 2413 |
| ALNY@2004-05-28 | ALNY | -0.052% | -24.2% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.051% | -24.0% | 974 |
| ABFS@2004-01-02 | ARCB | -0.049% | -23.1% | 2517 |
| UCTT@2004-03-25 | UCTT | 0.045% | 21.0% | 1193 |
| ARWR@2004-09-03 | ARWR | 0.042% | 19.7% | 1026 |
| PANL@2004-01-02 | OLED | 0.041% | 19.1% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.038% | 17.9% | 379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00140 | 120.1% | -0.1682% | -7.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00113 | 134.8% | -0.1523% | -7.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00153 | -92.8% | -0.1422% | -6.7% | yes |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | -0.00204 | -64.7% | 0.1318% | 6.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00170 | 76.3% | 0.1301% | 6.1% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00219 | -55.6% | -0.1215% | -5.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00121 | 95.9% | -0.1164% | -5.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00149 | 77.5% | -0.1156% | -5.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00181 | -62.9% | -0.1142% | -5.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00123 | 92.7% | -0.1139% | -5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: 117% of the gross P&L (11% of the absolute contributions); top 10 names: 175%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.07% against 0.06%).
- Against the market: long side -0.02% a year (Sharpe -0.09), short side 0.09% (Sharpe 0.24; positive = its names lagged the market); long share -39%. Raw: long 2.06%, short -2.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -138% | -0.09% | -0.32 | 0.04 |
| mid | 135% | 0.09% | 0.32 | 0.04 |
| high | 103% | 0.07% | 0.27 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.016% | 25.2% | 83 |
| PANL@2004-01-02 | OLED | 0.016% | 24.9% | 310 |
| BLUE@2013-06-19 | BLUE | 0.014% | 22.1% | 179 |
| RUBI@2014-04-02 | MGNI | 0.014% | 21.7% | 67 |
| CLR@2007-05-15 | CLR | 0.013% | 21.3% | 310 |
| EXAS@2004-01-02 | EXAS | 0.013% | 21.1% | 297 |
| MED@2004-01-02 | MED | 0.012% | 19.7% | 310 |
| ALNY@2004-05-28 | ALNY | -0.012% | -19.3% | 310 |
| PBYI@2012-10-19 | PBYI | 0.012% | 19.0% | 191 |
| CTCT@2007-10-03 |  | 0.012% | 18.9% | 130 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00096 | 96.0% | -0.0923% | -14.6% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00145 | 56.9% | 0.0822% | 13.0% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00112 | -64.9% | 0.0730% | 11.5% |  |
| 2021-11-05 | TRHC@2016-09-29 | TRHC | 0.00130 | -52.3% | -0.0681% | -10.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00077 | -75.5% | -0.0581% | -9.2% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00135 | -42.8% | 0.0580% | 9.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00064 | 87.7% | -0.0566% | -8.9% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | -0.00118 | -47.8% | 0.0564% | 8.9% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00096 | 55.3% | -0.0530% | -8.4% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.00103 | -50.3% | 0.0518% | 8.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.36 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **53,664**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
