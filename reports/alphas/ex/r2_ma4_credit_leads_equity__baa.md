# r2_ma4_credit_leads_equity__baa

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(-dBAA10Y; 3): the Moody's Baa spread change (FRED; the news known over the last 3 decisions by publication date) in place of HYG - IEF.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.42 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 9.9% |
| cost-model cost a year | 3.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.83 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.14 | 0.40 |
| residual Sharpe after momentum and reversal | 0.42 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.84 |
| rank IC x 100 | 0.05 | 0.13 |
| IC t-stat | 0.53 | 1.03 |
| P&L t-stat, gross, unsmoothed | 0.43 | 1.23 |
| Sharpe, gross, best-net half-life | 0.44 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.42** | 0.05 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.14 | 0.17 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.06 | 0.01 | -0.04 | 0.03 | 0.13 | 0.01 | 0.13 | -0.05 | -0.12 | -0.17 | -0.15 | -0.10 | 0.09 | 0.06 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.86 | 0.14 | -6.50% | 6.47% | 51.4% |
| 2 | -2.78 | 0.28 | -4.79% | 4.99% | 39.6% |
| 5 | -1.89 | 0.33 | -3.21% | 3.51% | 27.8% |
| 10 | -1.58 | 0.28 | -2.58% | 2.77% | 22.0% |
| 20 | -1.07 | 0.39 | -1.68% | 2.05% | 16.2% |
| 40 | -0.70 | 0.43 | -1.08% | 1.50% | 11.9% |
| 60 | -0.50 | 0.44 | -0.80% | 1.24% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.11 | 0.19 | 0.23 | 0.06 | 0.11 | 0.04 | -0.09 | -0.06 | 0.09 | 0.06 | -0.06 | 0.05 | 0.07 | 0.12 | 0.11 | 0.11 | -0.18 | -0.12 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.43 | -0.78 | 0.16 | -4.73 | 0.43 | -0.78 |
| 2013 | 0.05 | 1.96 | 0.05 | 0.51 | -6.03 | 1.96 | 0.05 |
| 2014 | -0.60 | 0.99 | -0.19 | -1.92 | -8.16 | 0.99 | -0.19 |
| 2015 | -0.13 | 2.92 | 2.26 | -0.96 | -4.94 | 2.92 | 2.26 |
| 2016 | 0.36 | -0.40 | -0.95 | 0.84 | -2.02 | -0.40 | -0.95 |
| 2017 | 0.38 | 0.05 | -1.38 | 1.66 | -4.25 | 0.05 | -1.38 |
| 2018 | 0.45 | 0.25 | -0.98 | 0.76 | -3.81 | 0.25 | -0.98 |
| 2019 | -0.41 | -0.77 | -1.70 | -1.09 | -4.39 | -0.77 | -1.70 |
| 2020 | 0.35 | 0.28 | -0.40 | 1.14 | -1.26 | 0.28 | -0.40 |
| 2021 | 0.26 | -0.26 | -1.09 | 0.19 | -4.64 | -0.26 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 15% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.65% against 0.70%).
- Against the market: long side 0.74% a year (Sharpe 0.65), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 107%. Raw: long 8.61%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.05% | 0.06 | 0.31 |
| mid | 56% | 0.39% | 0.44 | 0.33 |
| high | 37% | 0.26% | 0.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARDX@2014-06-19 | ARDX | 0.103% | 14.8% | 17 |
| NVAX@2004-01-02 | NVAX | -0.061% | -8.7% | 985 |
| PTIE@2004-01-02 | SAVA | 0.051% | 7.3% | 212 |
| CLR@2007-05-15 | CLR | -0.043% | -6.2% | 2517 |
| DXC@2017-04-03 | DXC | 0.042% | 6.0% | 606 |
| COWN@2006-07-13 | COWN | 0.041% | 5.9% | 442 |
| ITCI@2014-01-31 | ITCI | -0.040% | -5.7% | 1152 |
| SPWRA@2008-09-30 | SPWR | -0.037% | -5.4% | 2331 |
| SCMP@2007-08-02 |  | -0.036% | -5.1% | 185 |
| AVYA@2018-01-17 | AVYA | 0.035% | 5.0% | 417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.01045 | -73.9% | 0.7722% | 11.1% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | -0.01566 | -30.5% | 0.4773% | 6.9% |  |
| 2017-08-08 | FGEN@2014-11-14 | FGEN | -0.00733 | 48.2% | -0.3532% | -5.1% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00459 | -69.3% | -0.3179% | -4.6% |  |
| 2020-09-03 | ZUO@2018-04-12 | ZUO | -0.00874 | -30.6% | 0.2676% | 3.8% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.00607 | 43.3% | -0.2630% | -3.8% |  |
| 2020-03-16 | LACO@2004-01-02 | GDEN | 0.00632 | -40.7% | -0.2574% | -3.7% |  |
| 2021-07-21 | ACMR@2017-11-03 | ACMR | 0.02113 | 11.8% | 0.2497% | 3.6% |  |
| 2020-05-11 | AVYA@2018-01-17 | AVYA | 0.01136 | 21.8% | 0.2474% | 3.6% |  |
| 2020-03-05 | NVAX@2004-01-02 | NVAX | -0.01728 | 13.7% | -0.2366% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -43% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.26% against 0.21%).
- Against the market: long side 0.68% a year (Sharpe 0.57), short side -0.47% (Sharpe -0.40; positive = its names lagged the market); long share 321%. Raw: long 8.18%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | -0.11% | -0.14 | 0.30 |
| mid | 11% | 0.02% | 0.03 | 0.31 |
| high | 140% | 0.29% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DK@2006-05-04 | DK | -0.045% | -21.3% | 2405 |
| BLUE@2013-06-19 | BLUE | 0.035% | 16.9% | 1419 |
| ENDP@2004-01-02 | ENDP | 0.032% | 15.1% | 1836 |
| ANIK@2004-01-02 | ANIK | 0.030% | 14.5% | 1545 |
| CLR@2007-05-15 | CLR | -0.030% | -14.5% | 2405 |
| MUR@2004-01-02 | MUR | 0.030% | 14.3% | 2405 |
| FLR@2004-01-02 | FLR | -0.030% | -14.1% | 2405 |
| GES@2004-01-02 | GES | -0.027% | -12.8% | 2405 |
| HQY@2014-07-31 | HQY | -0.025% | -11.7% | 1173 |
| IRTC@2016-10-20 | IRTC | 0.025% | 11.7% | 711 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1984% | -9.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1506% | -7.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00075 | 170.8% | 0.1279% | 6.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00130 | 95.2% | 0.1238% | 5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1229% | 5.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00059 | 172.2% | 0.1012% | 4.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00087 | 112.2% | 0.0974% | 4.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00115 | 84.4% | -0.0972% | -4.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00100 | 92.7% | -0.0927% | -4.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00095 | -89.9% | 0.0857% | 4.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.07 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **15,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
