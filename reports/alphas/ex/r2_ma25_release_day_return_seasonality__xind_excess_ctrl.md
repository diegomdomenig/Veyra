# r2_ma25_release_day_return_seasonality__xind_excess_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (``__long_excess`` over the main's window (the last 24 events of each kind within 750 sessions, everyday mean over 750 sessions)).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.33 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.16 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 11% / -43% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.86 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / -0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | -0.23 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.28 | -0.34 |
| residual Sharpe after momentum and reversal | -0.33 | -0.28 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.22 |
| rank IC x 100 | -0.07 | -0.11 |
| IC t-stat | -1.00 | -0.91 |
| P&L t-stat, gross, unsmoothed | -0.86 | -1.13 |
| Sharpe, gross, best-net half-life | -0.21 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.49 |
| best-net half-life | 5 | 60 |
| style R² | 0.13 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.17 | **-0.33** | 0.06 | 0.04 | 0.04 |
| unsmoothed (h0) | -0.28 | -0.45 | 0.05 | 0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | 0.24 | 0.07 | -0.08 | 0.18 | 0.14 | -0.11 | 0.03 | 0.04 | -0.12 | -0.07 | -0.14 | -0.07 | 0.13 | 0.13 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.98 | -0.28 | -5.29% | 4.74% | 37.6% |
| 2 | -0.61 | -0.17 | -0.87% | 0.37% | 2.9% |
| 5 | -0.61 | -0.21 | -0.86% | 0.32% | 2.5% |
| 10 | -0.63 | -0.25 | -0.88% | 0.29% | 2.3% |
| 20 | -0.65 | -0.28 | -0.91% | 0.27% | 2.1% |
| 40 | -0.65 | -0.29 | -0.91% | 0.26% | 2.0% |
| 60 | -0.64 | -0.29 | -0.91% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.04 | -0.00 | -0.01 | -0.01 | -0.05 | -0.05 | -0.04 | -0.08 | 0.01 | -0.05 | -0.07 | -0.09 | -0.08 | -0.11 | -0.12 | -0.04 | -0.06 | -0.07 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -0.70 | -1.29 | -1.01 | -5.71 | -0.75 | -1.29 |
| 2013 | -0.12 | -1.20 | -1.79 | -0.60 | -5.36 | -1.28 | -1.82 |
| 2014 | -0.28 | -1.53 | -1.95 | -1.61 | -5.25 | -1.51 | -1.90 |
| 2015 | -0.47 | -1.39 | -1.82 | -1.45 | -5.62 | -1.33 | -1.72 |
| 2016 | -0.19 | -0.88 | -1.33 | -1.01 | -4.60 | -0.80 | -1.22 |
| 2017 | 0.03 | 0.67 | 0.25 | -0.47 | -4.20 | 0.53 | 0.14 |
| 2018 | 0.06 | 0.48 | 0.07 | -0.08 | -3.81 | 0.49 | 0.11 |
| 2019 | 0.07 | 0.57 | 0.19 | 0.76 | -2.95 | 0.64 | 0.28 |
| 2020 | 0.30 | 0.50 | 0.12 | 0.78 | -1.89 | 0.19 | -0.17 |
| 2021 | 0.17 | 0.89 | 0.46 | 0.90 | -3.15 | 0.95 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.17

- Top 1% of name-days: -28% of the gross P&L (11% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.22% against -0.25%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side -0.24% (Sharpe -0.30; positive = its names lagged the market); long share 1%. Raw: long 7.86%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | -0.25% | -0.27 | 0.34 |
| mid | 153% | -0.38% | -0.41 | 0.34 |
| high | -155% | 0.38% | 0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.032% | 12.8% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.029% | -11.6% | 376 |
| CTRN@2005-05-18 | CTRN | 0.028% | -11.3% | 2517 |
| CLR@2007-05-15 | CLR | 0.027% | -11.1% | 2517 |
| IPHI@2010-11-11 |  | 0.027% | -11.0% | 1532 |
| FTNT@2009-11-18 | FTNT | 0.027% | -10.9% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.027% | -10.8% | 1824 |
| SQ@2015-11-19 | SQ | -0.026% | 10.7% | 1209 |
| BLUE@2013-06-19 | BLUE | 0.026% | -10.4% | 1823 |
| ALNY@2004-05-28 | ALNY | -0.025% | 10.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00095 | 193.5% | 0.1838% | -7.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00113 | 145.0% | -0.1639% | 6.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1597% | 6.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00091 | 168.1% | 0.1522% | -6.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00098 | 121.7% | -0.1195% | 4.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00062 | 172.2% | 0.1063% | -4.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00085 | 120.1% | -0.1015% | 4.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00108 | 89.7% | -0.0967% | 3.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00085 | 112.2% | -0.0957% | 3.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 130.4% | 0.0952% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: -28% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.34% against -0.36%).
- Against the market: long side -0.15% a year (Sharpe -0.22), short side -0.20% (Sharpe -0.28; positive = its names lagged the market); long share 44%. Raw: long 5.18%, short -5.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -0.18% | -0.21 | 0.26 |
| mid | 111% | -0.40% | -0.48 | 0.26 |
| high | -61% | 0.22% | 0.34 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.030% | -8.5% | 254 |
| PLUG@2004-01-02 | PLUG | 0.027% | -7.5% | 335 |
| CTRN@2005-05-18 | CTRN | 0.026% | -7.4% | 1916 |
| BE@2018-07-25 | BE | 0.026% | -7.4% | 398 |
| ITCI@2014-01-31 | ITCI | 0.025% | -7.0% | 1215 |
| NIHD@2004-01-02 | NIHD | -0.023% | 6.4% | 323 |
| SQ@2015-11-19 | SQ | -0.022% | 6.3% | 916 |
| CPE@2004-01-02 | CPE | 0.022% | -6.2% | 1085 |
| DPLO@2014-10-10 | DPLO | -0.022% | 6.1% | 649 |
| CGNX@2004-01-02 | CGNX | -0.021% | 6.0% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1826% | -5.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00113 | 145.0% | -0.1644% | 4.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1588% | 4.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00091 | 168.1% | 0.1530% | -4.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00097 | 121.7% | -0.1181% | 3.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00084 | 120.1% | -0.1005% | 2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00058 | 172.2% | 0.0991% | -2.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00086 | 112.2% | -0.0969% | 2.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00106 | 89.7% | -0.0950% | 2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00054 | 170.8% | 0.0918% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | 0.08 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **55,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
