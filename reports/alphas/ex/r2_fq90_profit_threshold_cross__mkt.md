# r2_fq90_profit_threshold_cross__mkt

As the catalogue form, neutralised to market and styles (a market-wide holder story, not an industry one).

Family FU-Q, catalogue idea FQ90; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.32 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.01 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9842% / 44% / -1390% |
| rank IC (1 session ahead), mean | -0.0057 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.74 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0024 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.53% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.01 | -0.09 |
| residual Sharpe after momentum and reversal | -0.32 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | -0.09 |
| rank IC x 100 | -0.57 | 0.14 |
| IC t-stat | -1.74 | 1.66 |
| P&L t-stat, gross, unsmoothed | -0.02 | -0.28 |
| Sharpe, gross, best-net half-life | -0.03 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.21 |
| best-net half-life | 2 | 0 |
| style R² | 0.32 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.01 | **-0.32** | 0.45 | 0.02 | 0.29 |
| unsmoothed (h0) | -0.01 | -0.32 | 0.45 | 0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | 0.14 | -0.03 | 0.01 | 0.04 | 0.49 | -0.03 | 0.25 | 0.03 | -0.23 | -0.30 | -0.15 | -0.24 | 0.29 | 0.32 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | -0.01 | -0.88% | 0.60% | 4.7% |
| 2 | -0.18 | -0.03 | -0.87% | 0.47% | 3.8% |
| 5 | -0.21 | -0.06 | -0.98% | 0.44% | 3.5% |
| 10 | -0.24 | -0.10 | -1.12% | 0.41% | 3.3% |
| 20 | -0.28 | -0.14 | -1.29% | 0.39% | 3.1% |
| 40 | -0.29 | -0.15 | -1.27% | 0.35% | 2.8% |
| 60 | -0.30 | -0.16 | -1.26% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.57 | -0.53 | -0.57 | -0.57 | -0.59 | -0.62 | -0.64 | -0.66 | -0.65 | -0.68 | -0.67 | -0.67 | -0.67 | -0.70 | -0.67 | -0.67 | -0.69 | -0.65 | -0.62 | -0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.59 | 1.50 | 1.31 | 1.50 | 1.31 | 1.69 | 1.53 |
| 2013 | -0.68 | -0.40 | -0.67 | -0.40 | -0.67 | -0.57 | -0.81 |
| 2014 | -1.51 | 0.03 | -0.21 | 0.03 | -0.21 | -0.11 | -0.32 |
| 2015 | -2.44 | 1.25 | 1.12 | 1.25 | 1.12 | 1.11 | 1.00 |
| 2016 | -0.24 | -2.42 | -2.56 | -2.42 | -2.56 | -2.32 | -2.45 |
| 2017 | -1.09 | -0.44 | -0.66 | -0.44 | -0.66 | -0.38 | -0.57 |
| 2018 | 0.26 | -0.96 | -1.19 | -0.96 | -1.19 | -1.12 | -1.31 |
| 2019 | -1.09 | -0.32 | -0.53 | -0.32 | -0.53 | -0.12 | -0.30 |
| 2020 | -0.76 | 0.32 | 0.18 | 0.32 | 0.18 | 0.27 | 0.14 |
| 2021 | 2.51 | 0.90 | 0.69 | 0.90 | 0.69 | 0.78 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.01

- Top 1% of name-days: 9842% of the gross P&L (44% of the absolute contributions); top 10 names: -1390%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.06% against -0.04%).
- Against the market: long side 0.36% a year (Sharpe 0.13), short side -0.41% (Sharpe -0.09; positive = its names lagged the market); long share -800%. Raw: long 8.24%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1645% | -0.58% | -0.24 | 0.38 |
| mid | -935% | 0.33% | 0.13 | 0.34 |
| high | -610% | 0.22% | 0.09 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | 0.218% | -614.3% | 251 |
| EDMC@2009-10-02 | EDMC | 0.190% | -536.6% | 147 |
| AMD@2004-01-02 | AMD | 0.167% | -472.1% | 1532 |
| ANR@2005-02-15 | ANR | 0.156% | -439.0% | 564 |
| SM@2004-01-02 | SM | -0.135% | 380.8% | 2307 |
| BCEI@2011-12-15 |  | 0.131% | -369.4% | 1590 |
| CVI@2007-10-23 | CVI | -0.124% | 349.8% | 2517 |
| SGY@2004-01-02 | SGY | 0.117% | -329.5% | 1027 |
| RUBI@2014-04-02 | MGNI | -0.114% | 321.9% | 944 |
| HOMS@2004-01-02 |  | -0.113% | 318.5% | 271 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01076 | -87.3% | 0.9398% | -265.2% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00770 | 114.4% | -0.8808% | 248.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01354 | 55.4% | 0.7498% | -211.6% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.01715 | -43.3% | 0.7423% | -209.5% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01500 | -44.4% | 0.6656% | -187.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00740 | 84.2% | -0.6235% | 176.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00725 | 83.0% | -0.6014% | 169.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00704 | 75.0% | -0.5275% | 148.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00946 | 55.7% | -0.5265% | 148.6% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.01008 | -50.5% | 0.5089% | -143.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.48 | -0.49 |

## Trials

Trials in this window, every evaluation counted: **90,918**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
