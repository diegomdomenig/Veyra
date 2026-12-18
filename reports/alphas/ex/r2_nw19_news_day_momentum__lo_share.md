# r2_nw19_news_day_momentum__lo_share

Main among names with under 10% news days, gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.31** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.12 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.39 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -179% / 22% / 38% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -1.68 |
| IC t-stat (Newey-West, 10 lags) | -5.42 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0069 / -5.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / -0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.31 | -0.33 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.39 |
| residual Sharpe after momentum and reversal | -0.12 | -0.40 |
| Sharpe, gross, returns clipped at ±30% | -0.39 | -0.43 |
| rank IC x 100 | -0.38 | -0.42 |
| IC t-stat | -5.42 | -5.27 |
| P&L t-stat, gross, unsmoothed | -1.15 | -1.23 |
| Sharpe, gross, best-net half-life | -0.31 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.50 |
| best-net half-life | 40 | 60 |
| style R² | 0.39 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.31 | **-0.12** | -0.43 | 0.02 | 0.40 |
| unsmoothed (h0) | -0.37 | -0.17 | -0.47 | 0.01 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.09 | -0.04 | 0.01 | -0.03 | 0.10 | -0.58 | -0.03 | -0.24 | -0.12 | 0.22 | 0.25 | 0.14 | 0.19 | -0.17 | 0.39 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.37 | -2.89% | 1.45% | 11.5% |
| 2 | -0.67 | -0.35 | -2.15% | 0.78% | 6.2% |
| 5 | -0.60 | -0.34 | -1.91% | 0.60% | 4.7% |
| 10 | -0.56 | -0.32 | -1.76% | 0.50% | 3.9% |
| 20 | -0.54 | -0.32 | -1.66% | 0.42% | 3.4% |
| 40 | -0.52 | -0.31 | -1.58% | 0.38% | 3.0% |
| 60 | -0.52 | -0.32 | -1.57% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.38 | -0.36 | -0.38 | -0.36 | -0.35 | -0.34 | -0.34 | -0.36 | -0.35 | -0.34 | -0.34 | -0.35 | -0.36 | -0.34 | -0.34 | -0.34 | -0.36 | -0.35 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.43 | -0.70 | -0.54 | -1.27 | -0.43 | -0.70 |
| 2013 | -0.13 | -0.04 | -0.32 | 0.33 | -0.43 | -0.04 | -0.32 |
| 2014 | -0.37 | 0.68 | 0.41 | 0.22 | -0.51 | 0.68 | 0.41 |
| 2015 | -0.94 | -2.31 | -2.48 | -2.08 | -2.51 | -2.31 | -2.48 |
| 2016 | -0.27 | 0.83 | 0.62 | -0.31 | -0.85 | 0.83 | 0.62 |
| 2017 | -0.16 | 0.02 | -0.25 | 0.26 | -0.36 | 0.02 | -0.25 |
| 2018 | -0.48 | -1.33 | -1.56 | -0.71 | -1.25 | -1.33 | -1.56 |
| 2019 | -0.34 | 0.39 | 0.22 | -0.32 | -0.76 | 0.39 | 0.22 |
| 2020 | -0.45 | -0.09 | -0.26 | 0.27 | -0.10 | -0.09 | -0.26 |
| 2021 | -0.37 | -0.49 | -0.70 | -0.50 | -1.02 | -0.49 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.31

- Top 1% of name-days: -179% of the gross P&L (22% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -1.13% against -0.95%).
- Against the market: long side -0.65% a year (Sharpe -0.24), short side -0.26% (Sharpe -0.09; positive = its names lagged the market); long share 72%. Raw: long 7.18%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | -0.40% | -0.28 | 0.22 |
| mid | 14% | -0.13% | -0.07 | 0.41 |
| high | 44% | -0.42% | -0.28 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | -0.105% | 11.0% | 1904 |
| SEDG@2015-03-26 | SEDG | -0.100% | 10.6% | 1449 |
| DXCM@2005-04-14 | DXCM | -0.090% | 9.5% | 2104 |
| MRNA@2018-12-07 | MRNA | 0.087% | -9.1% | 525 |
| AEGR@2010-10-22 | AEGR | -0.084% | 8.8% | 817 |
| AXSM@2015-11-19 | AXSM | 0.082% | -8.7% | 695 |
| EXAS@2004-01-02 | EXAS | -0.078% | 8.2% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.077% | 8.1% | 903 |
| ENPH@2012-03-30 | ENPH | -0.075% | 7.9% | 989 |
| AVII@2004-01-02 | SRPT | 0.074% | -7.8% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00423 | 199.7% | 0.8442% | -8.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00315 | 230.9% | 0.7272% | -7.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00584 | 87.3% | 0.5095% | -5.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00735 | 68.6% | -0.5041% | 5.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00488 | 95.9% | 0.4683% | -4.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00539 | -81.2% | 0.4373% | -4.6% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00471 | 92.8% | -0.4366% | 4.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00482 | 86.9% | -0.4189% | 4.4% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00587 | -64.7% | -0.3796% | 4.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00256 | 145.0% | 0.3714% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: -191% of the gross P&L (15% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -1.18% against -1.20%).
- Against the market: long side -0.78% a year (Sharpe -0.28), short side -0.33% (Sharpe -0.11; positive = its names lagged the market); long share 70%. Raw: long 7.01%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.36% | -0.23 | 0.21 |
| mid | 49% | -0.58% | -0.30 | 0.41 |
| high | 21% | -0.25% | -0.16 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.109% | 9.1% | 1671 |
| PTCT@2013-06-20 | PTCT | -0.097% | 8.1% | 1239 |
| SEDG@2015-03-26 | SEDG | -0.096% | 8.0% | 1207 |
| AXSM@2015-11-19 | AXSM | 0.092% | -7.7% | 512 |
| CLVS@2011-11-16 | CLVS | -0.091% | 7.6% | 1424 |
| ENPH@2012-03-30 | ENPH | -0.084% | 7.0% | 654 |
| AEGR@2010-10-22 | AEGR | -0.082% | 6.9% | 641 |
| TLRY@2018-07-19 | TLRY | 0.080% | -6.7% | 124 |
| CHRS@2014-11-06 | CHRS | 0.079% | -6.6% | 1182 |
| ONCE@2015-01-30 |  | -0.078% | 6.6% | 551 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00386 | 199.7% | 0.7704% | -6.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00310 | 168.1% | 0.5213% | -4.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00411 | 120.1% | -0.4933% | 4.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00715 | 68.6% | -0.4906% | 4.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00521 | 92.8% | -0.4832% | 4.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00544 | 87.3% | 0.4753% | -4.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00481 | 95.9% | 0.4616% | -3.9% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00609 | 74.6% | -0.4540% | 3.8% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00573 | 78.6% | -0.4503% | 3.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00490 | 86.9% | -0.4254% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.45 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **70,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
