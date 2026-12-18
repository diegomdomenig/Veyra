# r2_ma25_release_day_return_seasonality__n36_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the last 36 events of each kind within 750 sessions (at least 16; FOMC: the 22-24 meetings that fit)).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.22 / -0.47 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.09 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -865% / 11% / -11% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.82 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.08 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | -0.24 | -0.32 |
| residual Sharpe after momentum and reversal | -0.22 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.03 |
| rank IC x 100 | 0.10 | 0.15 |
| IC t-stat | 1.43 | 1.60 |
| P&L t-stat, gross, unsmoothed | -0.82 | -1.09 |
| Sharpe, gross, best-net half-life | 0.02 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.34 |
| best-net half-life | 20 | 20 |
| style R² | 0.36 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.02 | **-0.22** | 0.18 | -0.01 | 0.32 |
| unsmoothed (h0) | -0.24 | -0.47 | 0.15 | -0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.19 | 0.12 | -0.09 | 0.08 | 0.52 | -0.01 | 0.34 | 0.13 | -0.26 | -0.25 | -0.20 | -0.20 | 0.23 | 0.36 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.84 | -0.24 | -5.17% | 4.66% | 37.0% |
| 2 | -0.43 | -0.03 | -0.62% | 0.33% | 2.7% |
| 5 | -0.37 | -0.00 | -0.54% | 0.29% | 2.3% |
| 10 | -0.34 | 0.02 | -0.49% | 0.27% | 2.1% |
| 20 | -0.32 | 0.02 | -0.47% | 0.25% | 2.0% |
| 40 | -0.34 | 0.01 | -0.48% | 0.24% | 1.9% |
| 60 | -0.35 | -0.01 | -0.50% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.13 | 0.13 | 0.10 | 0.16 | 0.15 | 0.06 | 0.11 | 0.14 | 0.06 | 0.12 | 0.11 | 0.16 | 0.03 | 0.10 | 0.17 | 0.16 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.27 | -0.13 | -0.13 | -4.09 | 0.27 | -0.13 |
| 2013 | -0.15 | -1.36 | -1.85 | -0.04 | -5.10 | -1.36 | -1.85 |
| 2014 | 0.01 | -0.76 | -1.21 | -1.43 | -6.06 | -0.76 | -1.21 |
| 2015 | -0.11 | -0.17 | -0.63 | -0.52 | -5.98 | -0.17 | -0.63 |
| 2016 | -0.21 | -0.97 | -1.40 | -1.54 | -5.69 | -0.97 | -1.40 |
| 2017 | 0.02 | -0.02 | -0.44 | -0.83 | -5.07 | -0.02 | -0.44 |
| 2018 | 0.38 | 0.45 | 0.08 | 0.35 | -3.86 | 0.45 | 0.08 |
| 2019 | 0.13 | 0.70 | 0.42 | -0.05 | -3.07 | 0.70 | 0.42 |
| 2020 | 0.59 | 0.49 | 0.24 | 0.02 | -2.07 | 0.49 | 0.24 |
| 2021 | 0.34 | 0.20 | -0.13 | 0.71 | -3.17 | 0.20 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.02

- Top 1% of name-days: -865% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.13% against 0.03%).
- Against the market: long side 0.54% a year (Sharpe 0.68), short side -0.49% (Sharpe -0.47; positive = its names lagged the market); long share 1262%. Raw: long 8.40%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -897% | -0.29% | -0.40 | 0.31 |
| mid | -119% | -0.04% | -0.05 | 0.33 |
| high | 1116% | 0.37% | 0.42 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.041% | -125.6% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.039% | 120.1% | 2468 |
| SPWRA@2008-09-30 | SPWR | -0.034% | -105.3% | 2331 |
| MNK@2013-07-01 | MNK | 0.034% | 103.1% | 984 |
| ITCI@2014-01-31 | ITCI | 0.033% | 101.6% | 1277 |
| CGNX@2004-01-02 | CGNX | -0.033% | -99.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.032% | -97.5% | 985 |
| BOOT@2014-10-30 | BOOT | 0.030% | 92.2% | 1153 |
| VEEV@2013-10-16 | VEEV | 0.030% | 92.1% | 1505 |
| ABFS@2004-01-02 | ARCB | -0.030% | -92.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00123 | 172.2% | 0.2122% | 64.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1554% | -47.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00124 | 120.1% | -0.1494% | -45.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00076 | 193.5% | 0.1465% | 44.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1321% | -40.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00088 | 124.5% | 0.1101% | 33.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00110 | 96.0% | -0.1057% | -32.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00120 | 87.0% | -0.1044% | -31.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00093 | 112.2% | -0.1038% | -31.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00111 | -92.8% | -0.1027% | -31.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: 158% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.26% against -0.32%).
- Against the market: long side 0.23% a year (Sharpe 0.33), short side -0.53% (Sharpe -0.58; positive = its names lagged the market); long share -74%. Raw: long 5.56%, short -5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | -0.27% | -0.40 | 0.24 |
| mid | 73% | -0.23% | -0.32 | 0.25 |
| high | -58% | 0.18% | 0.24 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.033% | -10.3% | 969 |
| SPWRA@2008-09-30 | SPWR | -0.030% | 9.6% | 1774 |
| ABFS@2004-01-02 | ARCB | -0.029% | 9.1% | 1916 |
| CGNX@2004-01-02 | CGNX | -0.027% | 8.5% | 1916 |
| DKS@2004-01-02 | DKS | -0.027% | 8.5% | 1916 |
| ERI@2014-09-22 | CZR | 0.026% | -8.3% | 645 |
| PLUG@2004-01-02 | PLUG | 0.026% | -8.2% | 286 |
| SLCA@2012-02-01 | SLCA | -0.026% | 8.2% | 1078 |
| CRC@2014-12-01 | CRC | -0.024% | 7.7% | 468 |
| MNK@2013-07-01 | MNK | 0.024% | -7.7% | 753 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1678% | 5.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00082 | 193.5% | 0.1581% | -5.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00089 | 172.2% | 0.1536% | -4.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00114 | 120.1% | -0.1367% | 4.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1365% | 4.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00100 | 124.5% | 0.1245% | -3.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00103 | 112.2% | -0.1151% | 3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00070 | 146.0% | -0.1024% | 3.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00107 | 89.7% | -0.0963% | 3.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00103 | -92.8% | -0.0958% | 3.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.21 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **54,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
