# r2_nw19_news_day_momentum__ana

Main with NMOM over analyst-only days (every non-LIST article an analyst item), names with 10+ news days.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.27 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -270% / 16% / -49% |
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -1.67 |
| IC t-stat (Newey-West, 10 lags) | -5.49 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0049 / -5.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.22% / -0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.38 |
| residual Sharpe after momentum and reversal | -0.02 | -0.34 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.33 |
| rank IC x 100 | -0.49 | -0.59 |
| IC t-stat | -5.49 | -5.38 |
| P&L t-stat, gross, unsmoothed | -0.98 | -1.20 |
| Sharpe, gross, best-net half-life | -0.21 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.21 | **-0.02** | -0.33 | 0.03 | 0.38 |
| unsmoothed (h0) | -0.31 | -0.12 | -0.34 | 0.02 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.10 | -0.01 | -0.01 | 0.01 | 0.13 | -0.57 | -0.05 | -0.26 | -0.11 | 0.19 | 0.26 | 0.14 | 0.20 | -0.15 | 0.38 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.31 | -2.21% | 1.18% | 9.4% |
| 2 | -0.66 | -0.30 | -1.65% | 0.65% | 5.2% |
| 5 | -0.62 | -0.31 | -1.53% | 0.51% | 4.1% |
| 10 | -0.56 | -0.28 | -1.38% | 0.44% | 3.5% |
| 20 | -0.57 | -0.31 | -1.41% | 0.39% | 3.1% |
| 40 | -0.50 | -0.25 | -1.22% | 0.36% | 2.8% |
| 60 | -0.46 | -0.21 | -1.11% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.49 | -0.49 | -0.49 | -0.49 | -0.48 | -0.48 | -0.49 | -0.48 | -0.48 | -0.49 | -0.48 | -0.49 | -0.49 | -0.49 | -0.49 | -0.48 | -0.49 | -0.48 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.76 | -2.04 | -2.39 | -2.25 | -3.04 | -2.04 | -2.39 |
| 2013 | -0.49 | -0.49 | -0.82 | -0.63 | -1.46 | -0.49 | -0.82 |
| 2014 | -0.39 | 0.85 | 0.55 | 0.44 | -0.31 | 0.85 | 0.55 |
| 2015 | -0.75 | -1.57 | -1.77 | -1.51 | -1.96 | -1.57 | -1.77 |
| 2016 | -0.33 | 0.25 | 0.02 | -0.17 | -0.71 | 0.25 | 0.02 |
| 2017 | -0.57 | -0.44 | -0.74 | -1.13 | -1.78 | -0.44 | -0.74 |
| 2018 | -0.74 | -0.82 | -1.09 | -0.98 | -1.58 | -0.82 | -1.09 |
| 2019 | -0.43 | 0.03 | -0.15 | -0.37 | -0.84 | 0.03 | -0.15 |
| 2020 | -0.12 | 0.98 | 0.74 | 1.94 | 1.44 | 0.98 | 0.74 |
| 2021 | -0.35 | 0.30 | 0.06 | 0.53 | 0.02 | 0.30 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.21

- Top 1% of name-days: -270% of the gross P&L (16% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.63% against -0.51%).
- Against the market: long side -0.22% a year (Sharpe -0.09), short side -0.29% (Sharpe -0.12; positive = its names lagged the market); long share 43%. Raw: long 7.64%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | -0.13% | -0.13 | 0.18 |
| mid | 55% | -0.28% | -0.20 | 0.35 |
| high | 19% | -0.10% | -0.07 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.149% | -28.9% | 985 |
| MRNA@2018-12-07 | MRNA | 0.085% | -16.5% | 525 |
| GME@2004-01-02 | GME | 0.084% | -16.3% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.077% | -15.0% | 1821 |
| SHOP@2015-05-21 | SHOP | -0.073% | 14.2% | 1407 |
| ARWR@2004-09-03 | ARWR | -0.072% | 14.0% | 1429 |
| W@2014-10-02 | W | -0.065% | 12.7% | 1574 |
| TSLA@2010-06-29 | TSLA | 0.065% | -12.6% | 2517 |
| MNK@2013-07-01 | MNK | 0.062% | -12.1% | 1302 |
| RETA@2016-05-26 | RETA | -0.062% | 12.0% | 786 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00228 | 295.4% | 0.6742% | -13.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00217 | 199.7% | 0.4330% | -8.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00214 | 168.1% | -0.3602% | 7.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00281 | 120.1% | -0.3380% | 6.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00377 | -81.2% | 0.3060% | -6.0% | yes |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00399 | 62.5% | 0.2497% | -4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2260% | -4.4% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00266 | -78.8% | 0.2093% | -4.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00433 | 47.2% | 0.2044% | -4.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00372 | -54.0% | -0.2011% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: -201% of the gross P&L (15% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -0.91% against -0.78%).
- Against the market: long side -0.45% a year (Sharpe -0.18), short side -0.32% (Sharpe -0.13; positive = its names lagged the market); long share 58%. Raw: long 7.40%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | -0.11% | -0.11 | 0.15 |
| mid | 50% | -0.39% | -0.27 | 0.33 |
| high | 36% | -0.28% | -0.19 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.123% | -15.9% | 985 |
| GME@2004-01-02 | GME | 0.118% | -15.2% | 2285 |
| PTCT@2013-06-20 | PTCT | -0.084% | 10.8% | 1820 |
| ARWR@2004-09-03 | ARWR | -0.076% | 9.7% | 1429 |
| SHOP@2015-05-21 | SHOP | -0.075% | 9.7% | 1407 |
| PCYC@2004-01-02 |  | -0.073% | 9.4% | 856 |
| AEGR@2010-10-22 | AEGR | -0.071% | 9.1% | 817 |
| DXCM@2005-04-14 | DXCM | -0.068% | 8.8% | 1876 |
| MRNA@2018-12-07 | MRNA | 0.067% | -8.7% | 525 |
| SEDG@2015-03-26 | SEDG | -0.061% | 7.8% | 1311 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00191 | 295.4% | 0.5631% | -7.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00215 | 199.7% | 0.4298% | -5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00155 | 230.9% | 0.3572% | -4.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00276 | 120.1% | -0.3316% | 4.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00298 | 103.9% | 0.3098% | -4.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00355 | -81.2% | 0.2879% | -3.7% | yes |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00372 | 69.6% | -0.2594% | 3.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00225 | 112.4% | -0.2533% | 3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00183 | 134.8% | 0.2473% | -3.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00289 | -81.4% | 0.2353% | -3.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.60 | -0.43 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **71,227**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
