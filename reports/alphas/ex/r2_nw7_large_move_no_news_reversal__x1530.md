# r2_nw7_large_move_no_news_reversal__x1530

As main scoring minus (z[k] + z1530[k+1]): the move through 15:30 of the decision day, so a continuation on k+1 is faded too.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.84** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.55 / -0.52 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.92 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 20% / -8% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 2.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 1.11% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.55 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.04 | -0.05 |
| residual Sharpe after momentum and reversal | 0.55 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.59 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 3.27 | 2.80 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.15 |
| Sharpe, gross, best-net half-life | 0.79 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.32 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.84 | **0.55** | -0.03 | 0.32 | 0.24 |
| unsmoothed (h0) | -0.04 | -0.52 | 0.10 | 0.72 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.20 | -0.01 | -0.08 | 0.05 | 0.19 | -0.13 | -0.45 | 0.06 | -0.15 | 0.08 | 0.15 | 0.19 | 0.14 | 0.08 | 0.32 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.04 | -6.48% | 6.00% | 47.7% |
| 2 | -0.47 | 0.27 | -2.25% | 3.29% | 26.1% |
| 5 | -0.12 | 0.52 | -0.43% | 2.11% | 16.8% |
| 10 | 0.14 | 0.71 | 0.41% | 1.40% | 11.1% |
| 20 | 0.37 | 0.84 | 0.89% | 0.91% | 7.2% |
| 40 | 0.38 | 0.79 | 0.81% | 0.63% | 5.0% |
| 60 | 0.34 | 0.72 | 0.69% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.20 | 0.15 | 0.17 | 0.14 | 0.14 | 0.13 | 0.13 | 0.11 | 0.17 | 0.21 | 0.20 | 0.13 | 0.13 | 0.07 | 0.08 | 0.09 | 0.13 | 0.11 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.33 | -0.35 | 0.96 | -0.60 | 0.26 | -0.29 |
| 2013 | 0.08 | -0.44 | -1.16 | -1.03 | -2.97 | -0.59 | -1.18 |
| 2014 | -0.11 | 0.19 | -0.38 | -0.99 | -2.27 | -0.21 | -0.67 |
| 2015 | 0.15 | 1.13 | 0.59 | 0.35 | -0.94 | 1.16 | 0.72 |
| 2016 | 0.29 | 0.44 | -0.18 | -0.61 | -1.79 | 0.69 | 0.16 |
| 2017 | 0.16 | 0.07 | -0.54 | -1.46 | -2.79 | 0.55 | 0.04 |
| 2018 | 0.46 | 0.82 | 0.08 | 1.49 | -0.11 | 0.74 | 0.16 |
| 2019 | 0.15 | 1.30 | 0.77 | -1.74 | -2.77 | 1.25 | 0.78 |
| 2020 | 0.24 | 1.11 | 0.86 | 0.51 | -0.14 | 1.13 | 0.91 |
| 2021 | 0.48 | 3.10 | 2.59 | 1.59 | 0.57 | 2.58 | 2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.84

- Top 1% of name-days: 46% of the gross P&L (20% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.12% against 2.05%).
- Against the market: long side 0.74% a year (Sharpe 0.44), short side 1.30% (Sharpe 0.87; positive = its names lagged the market); long share 36%. Raw: long 8.61%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.50% | 0.38 | 0.38 |
| mid | 51% | 1.05% | 0.79 | 0.36 |
| high | 24% | 0.50% | 0.50 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.055% | -2.7% | 943 |
| VNDA@2006-04-12 | VNDA | 0.053% | 2.6% | 2057 |
| SSW@2005-08-09 | ATCO | 0.049% | 2.4% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.048% | 2.3% | 2321 |
| SM@2004-01-02 | SM | -0.046% | -2.2% | 1997 |
| PBYI@2012-10-19 | PBYI | -0.045% | -2.2% | 1704 |
| AT@2010-07-23 | AT | -0.045% | -2.2% | 311 |
| HIIQ@2013-02-08 |  | -0.044% | -2.2% | 754 |
| IMAX@2004-01-02 | IMAX | -0.043% | -2.1% | 2517 |
| AAOI@2013-09-26 | AAOI | -0.042% | -2.1% | 1553 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00396 | 95.9% | 0.3800% | 1.9% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00633 | -60.0% | -0.3798% | -1.9% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00918 | 41.2% | -0.3781% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00189 | 193.5% | -0.3664% | -1.8% |  |
| 2021-08-05 | ANVS@2020-01-29 | ANVS | 0.02191 | 15.9% | 0.3490% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00151 | 230.9% | -0.3490% | -1.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00508 | 68.1% | -0.3459% | -1.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00434 | 69.2% | 0.3004% | 1.5% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00807 | 36.2% | 0.2923% | 1.4% |  |
| 2016-06-29 | ESPR@2013-06-26 | ESPR | -0.00680 | -40.3% | 0.2740% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 995% of the gross P&L (17% of the absolute contributions); top 10 names: 525%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.76% against -0.22%).
- Against the market: long side -1.20% a year (Sharpe -0.30), short side 0.98% (Sharpe 0.24; positive = its names lagged the market); long share 554%. Raw: long 6.46%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1113% | -2.47% | -0.66 | 0.40 |
| mid | -583% | 1.30% | 0.40 | 0.35 |
| high | -429% | 0.95% | 0.44 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.316% | -142.2% | 175 |
| IMGN@2004-01-02 | IMGN | -0.268% | 120.7% | 173 |
| CVT@2013-08-09 |  | -0.236% | 106.1% | 31 |
| OSG@2004-01-02 | OSG | -0.203% | 91.4% | 39 |
| DLX@2004-01-02 | DLX | -0.197% | 88.8% | 269 |
| WVE@2015-11-11 | WVE | -0.196% | 88.2% | 123 |
| AVN@2004-01-02 | AVNR | -0.193% | 86.9% | 10 |
| LGND@2004-01-02 | LGND | -0.174% | 78.1% | 241 |
| PCRX@2011-02-03 | PCRX | -0.174% | 78.1% | 227 |
| ARDX@2014-06-19 | ARDX | 0.157% | -70.7% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.05458 | -46.8% | -2.5554% | 115.1% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.03906 | 65.4% | -2.5543% | 115.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.02444 | 85.3% | -2.0850% | 93.9% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.02363 | -62.2% | -1.4687% | 66.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.01671 | -87.3% | -1.4590% | 65.7% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00707 | 193.5% | -1.3678% | 61.6% |  |
| 2018-05-25 | ZOES@2014-04-11 | ZOES | 0.03220 | -40.2% | -1.2952% | 58.3% |  |
| 2020-06-11 | CRON@2018-02-27 | CRON | -0.08360 | -15.4% | 1.2887% | -58.0% |  |
| 2020-08-25 | WVE@2015-11-11 | WVE | -0.08767 | 14.1% | -1.2400% | 55.8% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01695 | -69.2% | -1.1725% | 52.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.27 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **52,628**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
