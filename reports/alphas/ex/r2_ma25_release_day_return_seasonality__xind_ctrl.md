# r2_ma25_release_day_return_seasonality__xind_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the return minus its leave-one-out SIC2 mean in place of e (no fitted coefficients), the main's window).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.34 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.04 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1770% / 12% / 333% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.13 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | -0.18 | -0.36 |
| residual Sharpe after momentum and reversal | -0.34 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.13 |
| rank IC x 100 | 0.15 | 0.07 |
| IC t-stat | 1.54 | 0.53 |
| P&L t-stat, gross, unsmoothed | -0.61 | -1.27 |
| Sharpe, gross, best-net half-life | 0.01 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.31 |
| best-net half-life | 20 | 60 |
| style R² | 0.54 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.01 | **-0.34** | 0.30 | 0.01 | 0.45 |
| unsmoothed (h0) | -0.18 | -0.50 | 0.24 | -0.02 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.30 | 0.09 | -0.09 | 0.14 | 0.61 | -0.06 | 0.43 | 0.08 | -0.35 | -0.34 | -0.32 | -0.31 | 0.34 | 0.54 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.87 | -0.18 | -5.21% | 4.70% | 37.3% |
| 2 | -0.31 | -0.00 | -0.61% | 0.36% | 2.9% |
| 5 | -0.27 | 0.01 | -0.54% | 0.31% | 2.5% |
| 10 | -0.26 | 0.01 | -0.51% | 0.29% | 2.3% |
| 20 | -0.25 | 0.01 | -0.50% | 0.27% | 2.1% |
| 40 | -0.26 | 0.00 | -0.50% | 0.26% | 2.0% |
| 60 | -0.26 | 0.00 | -0.50% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.18 | 0.17 | 0.18 | 0.17 | 0.23 | 0.23 | 0.15 | 0.15 | 0.23 | 0.18 | 0.18 | 0.17 | 0.22 | 0.09 | 0.14 | 0.25 | 0.27 | 0.23 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.12 | -0.32 | 0.48 | -3.52 | 0.22 | -0.18 |
| 2013 | -0.03 | -1.49 | -2.03 | -0.67 | -5.45 | -1.57 | -2.06 |
| 2014 | -0.21 | -1.64 | -2.10 | -1.64 | -5.99 | -1.72 | -2.12 |
| 2015 | 0.14 | 0.43 | 0.07 | -0.21 | -3.88 | 0.45 | 0.09 |
| 2016 | -0.46 | -1.67 | -1.96 | -2.03 | -4.60 | -1.55 | -1.81 |
| 2017 | 0.27 | 0.98 | 0.70 | -0.17 | -2.87 | 0.77 | 0.51 |
| 2018 | 0.33 | 0.66 | 0.38 | 0.16 | -2.68 | 0.50 | 0.23 |
| 2019 | 0.20 | 0.21 | -0.01 | 0.06 | -2.27 | 0.34 | 0.13 |
| 2020 | 0.73 | 0.54 | 0.34 | 0.34 | -1.28 | 0.60 | 0.42 |
| 2021 | 0.47 | 0.35 | 0.08 | 0.73 | -2.02 | 0.33 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.01

- Top 1% of name-days: -1770% of the gross P&L (12% of the absolute contributions); top 10 names: 333%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.07% against 0.03%).
- Against the market: long side 0.16% a year (Sharpe 0.16), short side -0.12% (Sharpe -0.11; positive = its names lagged the market); long share 418%. Raw: long 8.02%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -959% | -0.28% | -0.31 | 0.33 |
| mid | -333% | -0.10% | -0.09 | 0.34 |
| high | 1392% | 0.40% | 0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.034% | -117.3% | 2517 |
| IPHI@2010-11-11 |  | 0.028% | 96.7% | 1532 |
| EHTH@2006-10-13 | EHTH | 0.027% | 92.8% | 1824 |
| FTNT@2009-11-18 | FTNT | 0.026% | 88.7% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.026% | -88.6% | 2517 |
| CLR@2007-05-15 | CLR | 0.026% | 88.4% | 2517 |
| ABFS@2004-01-02 | ARCB | -0.026% | -88.3% | 2517 |
| LNG@2004-01-02 | LNG | 0.026% | 87.9% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.025% | 86.9% | 1823 |
| CTRN@2005-05-18 | CTRN | 0.025% | 86.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00090 | 193.5% | 0.1750% | 60.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1675% | -57.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1572% | 54.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00095 | 145.0% | -0.1370% | -47.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00073 | 172.2% | 0.1260% | 43.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00099 | 121.7% | -0.1206% | -41.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00088 | 120.1% | -0.1062% | -36.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00115 | 89.7% | -0.1032% | -35.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00073 | 134.8% | -0.0987% | -34.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00117 | -81.2% | -0.0946% | -32.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 147% of the gross P&L (12% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.29% against -0.32%).
- Against the market: long side -0.09% a year (Sharpe -0.10), short side -0.22% (Sharpe -0.23; positive = its names lagged the market); long share 31%. Raw: long 5.24%, short -5.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | -0.24% | -0.29 | 0.25 |
| mid | 73% | -0.23% | -0.25 | 0.26 |
| high | -47% | 0.15% | 0.17 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.033% | -10.5% | 254 |
| CTRN@2005-05-18 | CTRN | 0.026% | -8.2% | 1916 |
| ITCI@2014-01-31 | ITCI | 0.026% | -8.1% | 1215 |
| PLUG@2004-01-02 | PLUG | 0.025% | -7.9% | 335 |
| BE@2018-07-25 | BE | 0.024% | -7.7% | 398 |
| ACMR@2017-11-03 | ACMR | 0.023% | -7.3% | 352 |
| DKS@2004-01-02 | DKS | -0.023% | 7.2% | 1916 |
| CPE@2004-01-02 | CPE | 0.023% | -7.1% | 1085 |
| ETSY@2015-04-16 | ETSY | 0.022% | -7.0% | 1045 |
| DPLO@2014-10-10 | DPLO | -0.022% | 6.8% | 649 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1718% | -5.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1661% | 5.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00096 | 168.1% | 0.1618% | -5.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00095 | 145.0% | -0.1384% | 4.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00100 | 121.7% | -0.1220% | 3.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00060 | 172.2% | 0.1037% | -3.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00083 | 120.1% | -0.0996% | 3.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00110 | 89.7% | -0.0990% | 3.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00087 | 112.2% | -0.0976% | 3.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00113 | -81.2% | -0.0917% | 2.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.32 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **54,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
