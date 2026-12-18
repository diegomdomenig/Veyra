# r2_nw7_large_move_no_news_reversal__1530

[1530] entered on the move's day: |z1530[k]| >= 2.5, no non-LIST article in the close-to-close window of k-1 nor known by 15:30 of k; -z1530[k] at row k, then -z[k] decayed to k+9, ended at k+1 if a non-LIST article is known by 15:30 of k+1.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.54** |
| Sharpe, gross, unsmoothed | -0.49 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.17 / -0.95 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.64 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 20% / -1% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.56 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.91% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.41 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.49 | -0.59 |
| residual Sharpe after momentum and reversal | 0.17 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.49 |
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 2.69 | 2.91 |
| P&L t-stat, gross, unsmoothed | -1.56 | -2.02 |
| Sharpe, gross, best-net half-life | 0.53 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.14 |
| best-net half-life | 40 | 60 |
| style R² | 0.35 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.54 | **0.17** | -0.01 | 0.33 | 0.26 |
| unsmoothed (h0) | -0.49 | -0.95 | 0.08 | 0.69 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.20 | -0.01 | -0.09 | 0.05 | 0.17 | -0.07 | -0.49 | 0.08 | -0.14 | 0.07 | 0.14 | 0.18 | 0.14 | 0.09 | 0.35 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | -0.49 | -9.83% | 6.68% | 53.0% |
| 2 | -0.94 | -0.16 | -4.45% | 3.42% | 27.2% |
| 5 | -0.50 | 0.16 | -1.81% | 2.15% | 17.0% |
| 10 | -0.18 | 0.39 | -0.53% | 1.41% | 11.2% |
| 20 | 0.07 | 0.54 | 0.16% | 0.91% | 7.2% |
| 40 | 0.12 | 0.53 | 0.27% | 0.62% | 4.9% |
| 60 | 0.11 | 0.49 | 0.23% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.19 | 0.20 | 0.15 | 0.16 | 0.13 | 0.14 | 0.14 | 0.13 | 0.10 | 0.15 | 0.19 | 0.13 | 0.06 | 0.05 | 0.08 | 0.07 | 0.06 | 0.13 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.47 | -0.22 | 0.03 | -1.57 | 0.23 | -0.33 |
| 2013 | 0.03 | -0.61 | -1.34 | -1.14 | -3.17 | -0.67 | -1.26 |
| 2014 | -0.07 | -0.20 | -0.76 | -1.79 | -3.29 | -0.48 | -0.94 |
| 2015 | 0.03 | 0.80 | 0.27 | -0.53 | -1.91 | 0.84 | 0.41 |
| 2016 | 0.11 | -0.21 | -0.82 | -1.16 | -2.24 | 0.01 | -0.51 |
| 2017 | 0.43 | -0.27 | -0.92 | -0.44 | -2.08 | 0.02 | -0.52 |
| 2018 | 0.31 | 1.81 | 1.02 | 1.64 | -0.04 | 1.79 | 1.15 |
| 2019 | 0.33 | 1.31 | 0.77 | -0.62 | -1.83 | 1.35 | 0.87 |
| 2020 | -0.08 | 0.56 | 0.32 | -1.15 | -1.82 | 0.72 | 0.51 |
| 2021 | 0.33 | 1.97 | 1.48 | 0.60 | -0.37 | 1.55 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.54

- Top 1% of name-days: -7% of the gross P&L (20% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.48% against 1.32%).
- Against the market: long side 0.35% a year (Sharpe 0.21), short side 0.96% (Sharpe 0.66; positive = its names lagged the market); long share 27%. Raw: long 8.22%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.12% | -0.09 | 0.37 |
| mid | 74% | 0.97% | 0.73 | 0.35 |
| high | 35% | 0.46% | 0.47 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.068% | -5.2% | 943 |
| VNDA@2006-04-12 | VNDA | 0.058% | 4.4% | 2058 |
| SSW@2005-08-09 | ATCO | 0.052% | 4.0% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.049% | -3.7% | 1608 |
| CBPO@2009-12-02 |  | 0.044% | 3.4% | 1489 |
| ALEC@2019-02-07 | ALEC | -0.044% | -3.3% | 453 |
| CYRX@2015-07-24 | CYRX | 0.042% | 3.2% | 584 |
| TERP@2014-07-18 |  | -0.042% | -3.2% | 1259 |
| AER@2006-11-21 | AER | -0.041% | -3.1% | 2517 |
| CSIQ@2006-11-09 | CSIQ | 0.040% | 3.0% | 1785 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.01103 | 41.2% | -0.4540% | -3.5% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00645 | -60.0% | -0.3868% | -2.9% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.00586 | -63.6% | -0.3724% | -2.8% |  |
| 2016-06-29 | ESPR@2013-06-26 | ESPR | -0.00715 | -40.3% | 0.2883% | 2.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00337 | 85.3% | -0.2878% | -2.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00296 | 95.9% | 0.2836% | 2.2% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00557 | 50.6% | 0.2816% | 2.1% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00438 | -63.6% | 0.2786% | 2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00209 | 121.7% | 0.2542% | 1.9% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00363 | -69.3% | -0.2514% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.49

- Top 1% of name-days: 178% of the gross P&L (16% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -2.29% against -2.90%).
- Against the market: long side -2.77% a year (Sharpe -0.66), short side -0.12% (Sharpe -0.03; positive = its names lagged the market); long share 96%. Raw: long 5.08%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | -2.85% | -0.74 | 0.40 |
| mid | -24% | 0.70% | 0.20 | 0.35 |
| high | 26% | -0.75% | -0.34 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.367% | -12.7% | 128 |
| CVT@2013-08-09 | CVT | -0.264% | 9.1% | 53 |
| WVE@2015-11-11 | WVE | -0.255% | 8.8% | 121 |
| IMGN@2004-01-02 | IMGN | -0.211% | 7.3% | 155 |
| CRON@2018-02-27 | CRON | 0.205% | -7.1% | 66 |
| FIZ@2004-01-02 | FIZZ | -0.201% | 7.0% | 167 |
| STM@2004-01-02 | STM | 0.181% | -6.2% | 359 |
| DLX@2004-01-02 | DLX | -0.180% | 6.2% | 264 |
| GTT@2013-06-17 | GTT | -0.174% | 6.0% | 121 |
| VVI@2004-01-02 | VVI | 0.174% | -6.0% | 341 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.04340 | 65.4% | -2.8384% | 9.8% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.04122 | -46.8% | -1.9299% | 6.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.01901 | 85.3% | -1.6221% | 5.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02165 | 74.1% | 1.6051% | -5.6% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.04446 | 33.8% | -1.5029% | 5.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.01552 | -87.3% | -1.3554% | 4.7% | yes |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.03328 | 38.3% | -1.2760% | 4.4% |  |
| 2020-05-08 | CTMX@2015-10-08 | CTMX | -0.07617 | 16.2% | -1.2374% | 4.3% |  |
| 2020-06-18 | SGMO@2004-01-02 | SGMO | -0.07992 | -13.2% | 1.0533% | -3.6% |  |
| 2020-05-13 | UPWK@2018-10-03 | UPWK | -0.09994 | 10.5% | -1.0490% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.21 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **52,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
