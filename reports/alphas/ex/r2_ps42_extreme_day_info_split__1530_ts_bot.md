# r2_ps42_extreme_day_info_split__1530_ts_bot

__1530_ts within the less liquid half.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.44 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.49 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 26% / 20% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -3.18 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 13.4% |
| cost-model cost a year | 14.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.33% / 1.67% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.68 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.40 | 0.46 |
| residual Sharpe after momentum and reversal | 0.44 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.65 |
| rank IC x 100 | 0.07 | 0.10 |
| IC t-stat | 0.66 | 0.89 |
| P&L t-stat, gross, unsmoothed | 1.14 | 1.32 |
| Sharpe, gross, best-net half-life | 0.39 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.39 |
| best-net half-life | 10 | 40 |
| style R² | 0.02 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.50 | **0.44** | 0.06 | 0.09 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.32 | 0.06 | 0.19 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | -0.06 | -0.00 | 0.03 | 0.04 | 0.06 | -0.02 | 0.02 | 0.01 | -0.02 | 0.05 | 0.07 | 0.04 | 0.03 | 0.02 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.40 | -5.42% | 8.57% | 68.0% |
| 2 | -0.24 | 0.50 | -1.33% | 3.94% | 31.3% |
| 5 | -0.40 | 0.22 | -1.79% | 2.57% | 20.4% |
| 10 | -0.16 | 0.39 | -0.55% | 1.68% | 13.4% |
| 20 | -0.22 | 0.19 | -0.55% | 0.78% | 6.2% |
| 40 | -0.21 | 0.14 | -0.47% | 0.54% | 4.3% |
| 60 | -0.22 | 0.11 | -0.49% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.00 | -0.07 | -0.12 | 0.00 | 0.14 | 0.12 | 0.00 | 0.01 | -0.00 | 0.05 | 0.05 | 0.16 | -0.06 | -0.05 | 0.03 | -0.02 | -0.05 | -0.03 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.21 | 1.43 | 3.26 | 2.10 | 1.76 | 1.08 |
| 2013 | 0.06 | 1.91 | 0.68 | 1.29 | -0.48 | 0.03 | -0.61 |
| 2014 | -0.32 | 0.35 | -0.50 | 0.06 | -1.26 | -0.66 | -1.22 |
| 2015 | -0.05 | -0.19 | -0.89 | 0.53 | -0.43 | -0.27 | -0.88 |
| 2016 | 0.47 | 0.98 | 0.08 | 0.80 | -0.35 | 1.40 | 0.70 |
| 2017 | 0.24 | -0.57 | -1.35 | 0.32 | -0.92 | -0.45 | -1.01 |
| 2018 | -0.04 | -0.85 | -1.64 | -0.88 | -1.99 | 0.73 | -0.03 |
| 2019 | 0.12 | 1.11 | 0.39 | -0.06 | -0.83 | -0.01 | -0.66 |
| 2020 | 0.51 | 0.79 | 0.21 | 0.54 | -0.33 | 0.86 | 0.47 |
| 2021 | -0.39 | 0.44 | -0.08 | -0.52 | -1.39 | 0.44 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.50

- Top 1% of name-days: 72% of the gross P&L (26% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 2.48% against 2.77%).
- Against the market: long side -1.02% a year (Sharpe -0.25), short side 3.77% (Sharpe 0.83; positive = its names lagged the market); long share -37%. Raw: long 2.63%, short 0.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.12% | 0.25 | 0.41 |
| mid | 60% | 1.66% | 0.50 | 0.21 |
| high | -0% | -0.01% | -0.10 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RP@2010-08-12 | RP | 0.296% | 10.7% | 421 |
| FXCM@2010-12-02 | FXCM | 0.256% | 9.3% | 77 |
| ACXM@2004-01-02 | RAMP | 0.213% | 7.7% | 506 |
| OSUR@2004-01-02 | OSUR | -0.211% | -7.6% | 401 |
| LCI@2004-01-02 | LCI | -0.206% | -7.5% | 162 |
| THOR@2004-01-02 | THOR | 0.202% | 7.3% | 145 |
| NAK@2004-11-04 | NAK | 0.197% | 7.1% | 9 |
| MBI@2004-01-02 | MBI | -0.185% | -6.7% | 375 |
| GSM@2009-07-30 | GSM | -0.184% | -6.6% | 175 |
| EROS@2013-11-13 | EROS | 0.169% | 6.1% | 148 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.05195 | -72.0% | 3.7396% | 13.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.03106 | -87.3% | 2.7126% | 9.8% | yes |
| 2017-05-25 | AERI@2013-10-25 | AERI | -0.07471 | 34.0% | -2.5363% | -9.2% |  |
| 2018-03-29 | ACXM@2004-01-02 | ACXM | -0.12591 | -19.0% | 2.3970% | 8.7% |  |
| 2012-05-22 | NAK@2004-11-04 | NAK | -0.06075 | -33.0% | 2.0039% | 7.3% |  |
| 2018-09-25 | TGTX@2013-05-30 | TGTX | 0.04510 | -44.3% | -1.9991% | -7.2% |  |
| 2019-07-23 | LCI@2004-01-02 | LCI | 0.09929 | -19.5% | -1.9339% | -7.0% |  |
| 2015-12-18 | TK@2004-01-02 | TK | -0.09054 | 21.0% | -1.9054% | -6.9% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.02807 | 61.6% | 1.7296% | 6.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.01378 | 121.7% | -1.6769% | -6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 69% of the gross P&L (16% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 2.84% against 3.26%).
- Against the market: long side -0.74% a year (Sharpe -0.13), short side 3.99% (Sharpe 0.63; positive = its names lagged the market); long share -23%. Raw: long 2.51%, short 0.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 2.19% | 0.34 | 0.30 |
| mid | 32% | 1.03% | 0.22 | 0.15 |
| high | 1% | 0.04% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | 0.519% | 15.9% | 38 |
| ZFGN@2014-06-19 | ZFGN | 0.468% | 14.4% | 3 |
| DCPH@2017-09-28 | DCPH | -0.447% | -13.7% | 23 |
| THOR@2004-01-02 | THOR | 0.415% | 12.7% | 21 |
| CWEI@2004-01-02 | CWEI | -0.341% | -10.5% | 39 |
| NAK@2004-11-04 | NAK | 0.329% | 10.1% | 5 |
| BBIO@2019-06-27 | BBIO | 0.317% | 9.7% | 9 |
| ICPT@2012-10-11 | ICPT | 0.290% | 8.9% | 20 |
| BLUE@2013-06-19 | BLUE | 0.286% | 8.8% | 4 |
| LCI@2004-01-02 | LCI | -0.263% | -8.1% | 19 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.06263 | 79.9% | -5.0070% | -15.4% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.06317 | 72.0% | 4.5503% | 14.0% |  |
| 2015-10-13 | ZFGN@2014-06-19 | ZFGN | -0.15746 | -28.9% | 4.5496% | 14.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.06146 | -72.0% | 4.4242% | 13.6% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.04341 | 72.4% | 3.1424% | 9.7% |  |
| 2019-07-23 | LCI@2004-01-02 | LCI | 0.15918 | -19.5% | -3.1004% | -9.5% |  |
| 2017-05-25 | AERI@2013-10-25 | AERI | -0.09038 | 34.0% | -3.0683% | -9.4% |  |
| 2012-05-22 | NAK@2004-11-04 | NAK | -0.08831 | -33.0% | 2.9129% | 8.9% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.04300 | 61.6% | 2.6493% | 8.1% |  |
| 2021-07-27 | DNJR@2018-03-20 | BTBT | 0.07449 | -33.6% | -2.5025% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.09 | 1.64 |

## Trials

Trials in this window, every evaluation counted: **38,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
