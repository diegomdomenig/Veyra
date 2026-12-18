# r2_ma25_release_day_return_seasonality__excess_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the event mean minus the stock's mean e over all of the last 750 sessions, over the event mean's standard error (seasonal part only)).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.19 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.08 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 11% / -2% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.93 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.79 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.63% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.05 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.25 | -0.19 |
| residual Sharpe after momentum and reversal | -0.19 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.01 |
| rank IC x 100 | -0.05 | -0.05 |
| IC t-stat | -0.93 | -0.68 |
| P&L t-stat, gross, unsmoothed | -0.79 | -0.61 |
| Sharpe, gross, best-net half-life | -0.13 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.47 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.13 | **-0.19** | 0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | -0.25 | -0.34 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.08 | 0.04 | -0.07 | 0.11 | 0.03 | -0.08 | -0.12 | 0.09 | 0.01 | 0.07 | 0.03 | 0.09 | -0.02 | 0.07 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.63 | -0.25 | -5.19% | 4.73% | 37.6% |
| 2 | -0.65 | -0.13 | -0.76% | 0.36% | 2.8% |
| 5 | -0.67 | -0.19 | -0.78% | 0.31% | 2.4% |
| 10 | -0.72 | -0.26 | -0.83% | 0.28% | 2.2% |
| 20 | -0.76 | -0.31 | -0.87% | 0.26% | 2.0% |
| 40 | -0.78 | -0.35 | -0.89% | 0.24% | 1.9% |
| 60 | -0.80 | -0.37 | -0.90% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | -0.00 | -0.03 | 0.00 | -0.05 | -0.05 | -0.06 | -0.08 | -0.01 | -0.09 | -0.07 | -0.08 | -0.09 | -0.09 | -0.12 | -0.08 | -0.12 | -0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.23 | -0.39 | -0.54 | -5.50 | 0.23 | -0.39 |
| 2013 | -0.05 | -0.91 | -1.57 | -0.10 | -5.60 | -0.91 | -1.57 |
| 2014 | -0.09 | -0.96 | -1.53 | -1.00 | -5.77 | -0.96 | -1.53 |
| 2015 | -0.39 | -1.22 | -1.66 | -0.85 | -5.07 | -1.22 | -1.66 |
| 2016 | -0.04 | 0.21 | -0.32 | 0.20 | -4.03 | 0.21 | -0.32 |
| 2017 | 0.09 | -0.03 | -0.59 | -0.48 | -5.14 | -0.03 | -0.59 |
| 2018 | 0.08 | 0.79 | 0.22 | 0.15 | -5.01 | 0.79 | 0.22 |
| 2019 | -0.12 | 0.78 | 0.27 | 0.37 | -4.49 | 0.78 | 0.27 |
| 2020 | 0.14 | -0.36 | -0.80 | -0.39 | -3.37 | -0.36 | -0.80 |
| 2021 | 0.04 | 0.27 | -0.22 | 0.12 | -4.40 | 0.27 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.13

- Top 1% of name-days: -60% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.09% against -0.15%).
- Against the market: long side 0.48% a year (Sharpe 0.64), short side -0.63% (Sharpe -0.69; positive = its names lagged the market); long share -339%. Raw: long 8.34%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | -0.13% | -0.15 | 0.32 |
| mid | 230% | -0.35% | -0.41 | 0.33 |
| high | -218% | 0.33% | 0.49 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADPT@2014-06-25 | ADPT | 0.034% | -22.5% | 120 |
| ALNY@2004-05-28 | ALNY | -0.034% | 22.3% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.033% | -22.2% | 1277 |
| CGNX@2004-01-02 | CGNX | -0.032% | 21.1% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.030% | -19.9% | 1505 |
| CMN@2004-01-02 |  | -0.029% | 19.6% | 2390 |
| FTNT@2009-11-18 | FTNT | 0.029% | -19.5% | 2468 |
| DKS@2004-01-02 | DKS | -0.029% | 19.4% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.029% | -19.1% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.028% | 18.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00110 | 193.5% | 0.2128% | -14.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1874% | 12.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00117 | 145.0% | -0.1699% | 11.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1602% | -10.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00119 | 121.7% | -0.1449% | 9.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00115 | 120.1% | -0.1376% | 9.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1234% | 8.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1226% | -8.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00096 | 119.6% | -0.1149% | 7.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00158 | -68.0% | 0.1077% | -7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 16% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.21% against -0.27%).
- Against the market: long side 0.29% a year (Sharpe 0.43), short side -0.54% (Sharpe -0.68; positive = its names lagged the market); long share -110%. Raw: long 5.62%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | -0.11% | -0.14 | 0.24 |
| mid | 141% | -0.38% | -0.51 | 0.25 |
| high | -83% | 0.22% | 0.36 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.032% | -11.9% | 969 |
| DKS@2004-01-02 | DKS | -0.029% | 10.8% | 1916 |
| CGNX@2004-01-02 | CGNX | -0.028% | 10.4% | 1916 |
| AVAV@2007-01-23 | AVAV | 0.028% | -10.3% | 1916 |
| CTRN@2005-05-18 | CTRN | 0.028% | -10.3% | 1916 |
| SGMS@2004-01-02 | SGMS | -0.026% | 9.6% | 1916 |
| MGG@2004-01-02 | MGM | -0.025% | 9.5% | 1916 |
| IMMU@2004-01-02 |  | -0.025% | 9.5% | 457 |
| PLUG@2004-01-02 | PLUG | 0.025% | -9.4% | 286 |
| TGTX@2013-05-30 | TGTX | -0.025% | 9.4% | 959 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00110 | 193.5% | 0.2123% | -7.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1860% | 7.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00117 | 145.0% | -0.1690% | 6.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00089 | 172.2% | 0.1529% | -5.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00118 | 121.7% | -0.1432% | 5.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00113 | 120.1% | -0.1358% | 5.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1254% | -4.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00111 | 112.2% | -0.1243% | 4.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00095 | 119.6% | -0.1136% | 4.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00108 | -92.8% | -0.1001% | 3.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | 0.10 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **53,972**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
