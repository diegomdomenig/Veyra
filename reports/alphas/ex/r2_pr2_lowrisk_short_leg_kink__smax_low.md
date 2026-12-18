# r2_pr2_lowrisk_short_leg_kink__smax_low

Mirror: the bottom SMAX hinge (kink at 0.2): long the least lottery-like.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.38 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.62 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 14% / 5% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.21% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.30 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.30 |
| residual Sharpe after momentum and reversal | 0.38 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.30 |
| rank IC x 100 | 0.15 | -0.20 |
| IC t-stat | 1.31 | -1.88 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.87 |
| Sharpe, gross, best-net half-life | 0.54 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.16 |
| best-net half-life | 10 | 10 |
| style R² | 0.35 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.56 | **0.38** | -0.11 | 0.24 | 0.20 |
| unsmoothed (h0) | 0.52 | 0.08 | -0.04 | 0.43 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.11 | -0.19 | 0.01 | 0.03 | 0.16 | -0.35 | -0.25 | -0.07 | -0.07 | 0.13 | 0.15 | 0.21 | 0.14 | -0.05 | 0.35 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.52 | -2.29% | 3.38% | 26.8% |
| 2 | -0.36 | 0.51 | -0.89% | 1.91% | 15.2% |
| 5 | -0.15 | 0.56 | -0.34% | 1.40% | 11.1% |
| 10 | -0.06 | 0.54 | -0.13% | 1.11% | 8.8% |
| 20 | -0.14 | 0.36 | -0.31% | 0.87% | 6.9% |
| 40 | -0.30 | 0.09 | -0.73% | 0.70% | 5.6% |
| 60 | -0.40 | -0.05 | -1.00% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.10 | 0.11 | 0.11 | 0.10 | 0.15 | 0.15 | 0.13 | 0.09 | 0.02 | 0.01 | 0.00 | 0.01 | 0.04 | 0.11 | 0.12 | 0.07 | 0.05 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.32 | 0.25 | 0.93 | -1.62 | 1.55 | 0.72 |
| 2013 | 0.10 | -1.82 | -2.80 | -1.05 | -3.43 | -1.78 | -2.54 |
| 2014 | 0.58 | 1.22 | 0.05 | 0.97 | -1.76 | 1.07 | 0.16 |
| 2015 | 0.28 | 1.21 | 0.27 | 0.60 | -1.79 | 1.27 | 0.53 |
| 2016 | 0.05 | 1.46 | 0.43 | 1.13 | -1.27 | 1.35 | 0.53 |
| 2017 | -0.02 | 0.02 | -1.06 | -0.13 | -2.65 | -0.01 | -0.83 |
| 2018 | -0.53 | -0.64 | -1.45 | -1.16 | -3.23 | -0.41 | -1.02 |
| 2019 | -0.37 | 0.96 | -0.08 | 0.60 | -1.94 | 0.67 | -0.16 |
| 2020 | 0.23 | 1.36 | 1.02 | 1.53 | 0.95 | 1.39 | 1.06 |
| 2021 | 0.85 | 0.18 | -0.50 | 0.33 | -1.23 | 0.03 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.56

- Top 1% of name-days: 131% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.39% against 1.31%).
- Against the market: long side 1.18% a year (Sharpe 0.57), short side 0.21% (Sharpe 0.17; positive = its names lagged the market); long share 85%. Raw: long 8.98%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.42% | 0.38 | 0.34 |
| mid | 52% | 0.68% | 0.61 | 0.33 |
| high | 16% | 0.21% | 0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.044% | 3.3% | 1780 |
| LXU@2004-01-02 | LXU | -0.041% | -3.1% | 1592 |
| SGMS@2004-01-02 | SGMS | 0.040% | 3.1% | 2517 |
| WTW@2004-01-02 | WW | -0.040% | -3.0% | 2411 |
| TDSC@2004-01-02 | DDD | -0.037% | -2.8% | 2434 |
| SRNE@2013-10-25 | SRNE | 0.036% | 2.7% | 839 |
| VSTO@2015-02-10 | VSTO | 0.035% | 2.7% | 1445 |
| BOOT@2014-10-30 | BOOT | -0.035% | -2.7% | 1425 |
| WGO@2004-01-02 | WGO | 0.034% | 2.6% | 2014 |
| SGMO@2004-01-02 | SGMO | 0.033% | 2.5% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00169 | 171.6% | 0.2905% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00156 | 151.2% | 0.2356% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00146 | 146.0% | -0.2131% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00071 | 295.4% | -0.2103% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00160 | 130.4% | 0.2090% | 1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00157 | 124.5% | 0.1952% | 1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00171 | 95.2% | -0.1626% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00093 | 172.2% | -0.1606% | -1.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00202 | 78.6% | 0.1591% | 1.2% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00212 | 70.5% | 0.1494% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 149% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.43% against 1.35%).
- Against the market: long side 1.27% a year (Sharpe 0.48), short side 0.15% (Sharpe 0.11; positive = its names lagged the market); long share 90%. Raw: long 9.08%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.30% | 0.26 | 0.34 |
| mid | 57% | 0.76% | 0.66 | 0.33 |
| high | 21% | 0.29% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | -0.041% | -3.0% | 2411 |
| SGMO@2004-01-02 | SGMO | 0.037% | 2.7% | 1890 |
| PTCT@2013-06-20 | PTCT | 0.036% | 2.7% | 1780 |
| BOOT@2014-10-30 | BOOT | -0.036% | -2.7% | 1425 |
| EVH@2015-06-05 | EVH | -0.034% | -2.5% | 1254 |
| LXU@2004-01-02 | LXU | -0.034% | -2.5% | 1592 |
| SHAK@2015-01-30 | SHAK | -0.033% | -2.5% | 1445 |
| ESIO@2004-01-02 |  | 0.033% | 2.5% | 835 |
| SRNE@2013-10-25 | SRNE | 0.033% | 2.4% | 839 |
| CENX@2004-01-02 | CENX | 0.030% | 2.2% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00122 | 295.4% | -0.3617% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00126 | 171.6% | 0.2170% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 130.4% | 0.1894% | 1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00143 | 121.7% | 0.1734% | 1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00111 | 151.2% | 0.1680% | 1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00166 | 99.8% | 0.1656% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00114 | 124.5% | 0.1419% | 1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00169 | 83.0% | 0.1398% | 1.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00172 | -81.4% | -0.1397% | -1.0% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00081 | 172.2% | -0.1388% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.05 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **8,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
