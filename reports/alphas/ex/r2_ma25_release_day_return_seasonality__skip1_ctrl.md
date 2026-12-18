# r2_ma25_release_day_return_seasonality__skip1_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (leaving out the most recent event of the kind).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.27 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.09 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2185% / 11% / 29% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.37 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.11 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.11 | -0.21 |
| residual Sharpe after momentum and reversal | -0.27 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.04 |
| rank IC x 100 | 0.13 | 0.17 |
| IC t-stat | 1.87 | 1.96 |
| P&L t-stat, gross, unsmoothed | -0.37 | -0.74 |
| Sharpe, gross, best-net half-life | -0.02 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.40 |
| best-net half-life | 5 | 60 |
| style R² | 0.36 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.01 | **-0.27** | 0.19 | 0.01 | 0.34 |
| unsmoothed (h0) | -0.11 | -0.38 | 0.15 | 0.01 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.20 | 0.08 | -0.08 | 0.06 | 0.54 | -0.03 | 0.32 | 0.12 | -0.24 | -0.26 | -0.19 | -0.20 | 0.21 | 0.36 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.70 | -0.11 | -5.02% | 4.68% | 37.2% |
| 2 | -0.40 | 0.01 | -0.58% | 0.35% | 2.8% |
| 5 | -0.40 | -0.02 | -0.58% | 0.30% | 2.4% |
| 10 | -0.41 | -0.04 | -0.58% | 0.28% | 2.2% |
| 20 | -0.41 | -0.05 | -0.58% | 0.26% | 2.0% |
| 40 | -0.41 | -0.05 | -0.57% | 0.24% | 1.9% |
| 60 | -0.41 | -0.05 | -0.56% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.11 | 0.13 | 0.12 | 0.17 | 0.16 | 0.11 | 0.11 | 0.16 | 0.08 | 0.16 | 0.13 | 0.12 | 0.05 | 0.08 | 0.13 | 0.13 | 0.13 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.54 | 0.07 | 0.55 | -3.38 | 0.54 | 0.10 |
| 2013 | -0.09 | -1.26 | -1.86 | -0.32 | -5.52 | -1.31 | -1.88 |
| 2014 | 0.03 | -0.84 | -1.45 | -0.93 | -6.11 | -0.90 | -1.47 |
| 2015 | 0.15 | 0.45 | -0.09 | 0.25 | -4.97 | 0.50 | 0.01 |
| 2016 | -0.24 | -1.11 | -1.60 | -1.25 | -5.11 | -1.17 | -1.61 |
| 2017 | 0.25 | 0.71 | 0.26 | -0.33 | -4.29 | 0.52 | 0.10 |
| 2018 | 0.36 | 0.48 | 0.06 | 0.31 | -3.64 | 0.40 | 0.01 |
| 2019 | 0.02 | 0.42 | 0.09 | -0.05 | -3.24 | 0.47 | 0.16 |
| 2020 | 0.36 | -0.35 | -0.67 | -0.58 | -2.88 | -0.34 | -0.64 |
| 2021 | 0.38 | 0.47 | 0.14 | 0.93 | -2.22 | 0.45 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.01

- Top 1% of name-days: -2185% of the gross P&L (11% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.13% against 0.02%).
- Against the market: long side 0.60% a year (Sharpe 0.76), short side -0.58% (Sharpe -0.55; positive = its names lagged the market); long share 2398%. Raw: long 8.47%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -796% | -0.13% | -0.15 | 0.32 |
| mid | -1357% | -0.22% | -0.25 | 0.33 |
| high | 2253% | 0.36% | 0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.038% | -238.3% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.034% | 209.4% | 1254 |
| EHTH@2006-10-13 | EHTH | 0.033% | 209.2% | 1824 |
| VEEV@2013-10-16 | VEEV | 0.030% | 189.9% | 1486 |
| FTNT@2009-11-18 | FTNT | 0.030% | 186.9% | 2449 |
| CRC@2014-12-01 | CRC | -0.030% | -184.9% | 603 |
| BOOT@2014-10-30 | BOOT | 0.029% | 184.2% | 1129 |
| DKS@2004-01-02 | DKS | -0.028% | -177.7% | 2517 |
| ABFS@2004-01-02 | ARCB | -0.028% | -176.7% | 2517 |
| GME@2004-01-02 | GME | -0.028% | -173.2% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00130 | 172.2% | 0.2234% | 139.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00103 | 193.5% | 0.1992% | 124.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1907% | -119.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00129 | 120.1% | -0.1553% | -97.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1365% | -85.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00091 | 145.0% | -0.1319% | -82.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1114% | -69.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00107 | 103.9% | -0.1112% | -69.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00115 | 89.7% | -0.1035% | -64.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00106 | 96.0% | -0.1018% | -63.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 318% of the gross P&L (11% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.05% against -0.14%).
- Against the market: long side 0.36% a year (Sharpe 0.50), short side -0.49% (Sharpe -0.53; positive = its names lagged the market); long share -270%. Raw: long 5.69%, short -5.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | -0.11% | -0.14 | 0.24 |
| mid | 186% | -0.26% | -0.35 | 0.25 |
| high | -162% | 0.23% | 0.30 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.033% | -23.4% | 950 |
| DKS@2004-01-02 | DKS | -0.031% | 21.6% | 1916 |
| CRC@2014-12-01 | CRC | -0.029% | 20.7% | 454 |
| MGG@2004-01-02 | MGM | -0.028% | 19.8% | 1916 |
| PLUG@2004-01-02 | PLUG | 0.027% | -19.3% | 286 |
| ABFS@2004-01-02 | ARCB | -0.027% | 19.1% | 1916 |
| BOOT@2014-10-30 | BOOT | 0.025% | -17.5% | 851 |
| AVAV@2007-01-23 | AVAV | 0.024% | -17.3% | 1916 |
| CTRN@2005-05-18 | CTRN | 0.024% | -17.0% | 1916 |
| FTNT@2009-11-18 | FTNT | 0.023% | -16.4% | 1866 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00129 | 172.2% | 0.2229% | -15.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00101 | 193.5% | 0.1953% | -13.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1907% | 13.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00129 | 120.1% | -0.1554% | 11.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1366% | 9.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00093 | 145.0% | -0.1343% | 9.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00100 | 112.2% | -0.1124% | 8.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00105 | 103.9% | -0.1090% | 7.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00114 | 89.7% | -0.1025% | 7.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00079 | 124.5% | 0.0989% | -7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.27 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **53,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
