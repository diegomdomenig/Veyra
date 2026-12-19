# r2_ma63_subindustry_etf_momentum__oos

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: loadings fitted on the 504 sessions before the momentum window (no overlap with the stock's own returns in it), spread sums over rows t-126 .. t-1.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.20 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 12% / -57% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | -0.10 |
| residual Sharpe after momentum and reversal | 0.04 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.07 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 0.66 | 0.68 |
| P&L t-stat, gross, unsmoothed | 0.12 | -0.30 |
| Sharpe, gross, best-net half-life | 0.19 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.19 | **0.04** | 0.17 | -0.02 | 0.27 |
| unsmoothed (h0) | 0.04 | -0.03 | 0.12 | -0.03 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.00 | 0.01 | -0.00 | -0.06 | 0.46 | 0.07 | 0.10 | 0.13 | -0.20 | -0.18 | -0.14 | -0.09 | 0.13 | 0.25 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 0.04 | -2.12% | 1.94% | 15.4% |
| 2 | -0.73 | 0.03 | -1.09% | 0.88% | 7.0% |
| 5 | -0.61 | -0.03 | -0.91% | 0.61% | 4.9% |
| 10 | -0.54 | -0.05 | -0.81% | 0.48% | 3.8% |
| 20 | -0.46 | -0.03 | -0.68% | 0.39% | 3.1% |
| 40 | -0.30 | 0.09 | -0.45% | 0.33% | 2.6% |
| 60 | -0.18 | 0.19 | -0.27% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.06 | 0.07 | 0.03 | 0.03 | 0.02 | 0.02 | 0.01 | 0.00 | 0.02 | 0.01 | 0.01 | 0.02 | -0.01 | 0.01 | -0.00 | -0.01 | -0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.54 | -0.95 | -0.37 | -2.19 | -0.54 | -0.95 |
| 2013 | -0.34 | 0.18 | -0.34 | -1.07 | -2.89 | 0.18 | -0.34 |
| 2014 | -0.03 | -0.52 | -1.03 | -0.12 | -2.63 | -0.52 | -1.03 |
| 2015 | 0.93 | 2.07 | 1.76 | 2.82 | 1.43 | 2.07 | 1.76 |
| 2016 | -0.16 | -1.51 | -1.90 | -0.97 | -2.59 | -1.51 | -1.90 |
| 2017 | -0.07 | 0.82 | 0.35 | -0.49 | -2.18 | 0.82 | 0.35 |
| 2018 | -0.04 | 0.64 | 0.24 | -0.31 | -1.88 | 0.64 | 0.24 |
| 2019 | -0.16 | -0.98 | -1.44 | -1.28 | -3.00 | -0.98 | -1.44 |
| 2020 | 0.45 | 0.92 | 0.62 | 1.21 | 0.26 | 0.92 | 0.62 |
| 2021 | -0.04 | -0.23 | -0.54 | -0.51 | -1.53 | -0.23 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.19

- Top 1% of name-days: -29% of the gross P&L (12% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.30% against 0.28%).
- Against the market: long side 0.59% a year (Sharpe 0.48), short side -0.32% (Sharpe -0.24; positive = its names lagged the market); long share 223%. Raw: long 8.46%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.10% | 0.12 | 0.29 |
| mid | 55% | 0.16% | 0.18 | 0.32 |
| high | 9% | 0.03% | 0.03 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -17.2% | 2285 |
| BCEI@2011-12-15 |  | -0.044% | -15.7% | 1149 |
| AAPL@2004-01-02 | AAPL | -0.040% | -14.2% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.035% | 12.2% | 501 |
| MANH@2004-01-02 | MANH | -0.034% | -11.9% | 2517 |
| HBAN@2004-01-02 | HBAN | 0.031% | 10.9% | 2517 |
| AIR@2004-01-02 | AIR | -0.030% | -10.7% | 2517 |
| XHR@2015-02-04 | XHR | -0.030% | -10.6% | 1047 |
| JAZZ@2007-06-01 | JAZZ | -0.029% | -10.3% | 2412 |
| EXXI@2007-08-01 | EXXI | 0.029% | 10.1% | 733 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00177 | 97.6% | -0.1725% | -6.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00085 | 170.8% | -0.1460% | -5.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00095 | 134.8% | -0.1285% | -4.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1143% | 4.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00121 | 92.6% | -0.1124% | -4.0% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00230 | 43.1% | 0.0990% | 3.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00116 | -84.5% | -0.0983% | -3.5% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00056 | 172.2% | 0.0968% | 3.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00091 | 103.9% | -0.0949% | -3.4% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00135 | -69.2% | -0.0936% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -423%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.05% against 0.06%).
- Against the market: long side 0.41% a year (Sharpe 0.32), short side -0.37% (Sharpe -0.28; positive = its names lagged the market); long share 1003%. Raw: long 8.29%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -224% | -0.14% | -0.16 | 0.29 |
| mid | 255% | 0.16% | 0.20 | 0.32 |
| high | 69% | 0.04% | 0.04 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.043% | -70.2% | 2285 |
| CLR@2007-05-15 | CLR | -0.038% | -62.7% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.037% | -60.0% | 2517 |
| HAL@2004-01-02 | HAL | -0.030% | -48.5% | 2517 |
| JAZZ@2007-06-01 | JAZZ | -0.029% | -48.0% | 2412 |
| ALLY@2014-04-10 | ALLY | -0.029% | -47.0% | 1257 |
| RRC@2004-01-02 | RRC | 0.028% | 46.4% | 2330 |
| BCEI@2011-12-15 |  | -0.028% | -45.7% | 1149 |
| XHR@2015-02-04 | XHR | -0.027% | -44.2% | 1047 |
| MTDR@2012-02-02 | MTDR | -0.026% | -42.7% | 1551 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00122 | 134.8% | -0.1651% | -27.2% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00176 | -71.0% | 0.1246% | 20.5% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00258 | 47.9% | 0.1237% | 20.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00124 | 92.7% | -0.1152% | -18.9% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00142 | 78.7% | -0.1116% | -18.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00114 | 92.8% | -0.1059% | -17.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00234 | -44.4% | 0.1039% | 17.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00054 | 170.8% | 0.0925% | 15.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00138 | -66.0% | -0.0909% | -15.0% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.00187 | 46.6% | -0.0874% | -14.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.11 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **85,136**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
