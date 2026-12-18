# r2_nw1_nonews_reversal__av2

Main, only where dollar volume of t-1 is at least 2x its 63-session mean.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.46 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.89 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 20% / -4% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.19 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 6.9% |
| cost-model cost a year | 3.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.49 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.30 | 0.04 |
| residual Sharpe after momentum and reversal | 0.46 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.79 |
| rank IC x 100 | -0.01 | 0.07 |
| IC t-stat | -0.19 | 1.27 |
| P&L t-stat, gross, unsmoothed | 0.93 | 0.14 |
| Sharpe, gross, best-net half-life | 0.53 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.05 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.68 | **0.46** | -0.02 | 0.17 | 0.11 |
| unsmoothed (h0) | 0.30 | 0.16 | -0.00 | 0.54 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.06 | -0.06 | 0.03 | 0.01 | 0.08 | -0.08 | -0.25 | 0.02 | -0.06 | 0.05 | 0.09 | 0.10 | 0.09 | 0.02 | 0.10 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | 0.30 | -17.19% | 20.22% | 160.4% |
| 2 | -0.96 | 0.40 | -4.82% | 6.56% | 52.1% |
| 5 | -0.49 | 0.60 | -1.52% | 3.14% | 24.9% |
| 10 | -0.23 | 0.67 | -0.53% | 1.84% | 14.6% |
| 20 | -0.05 | 0.68 | -0.09% | 1.18% | 9.4% |
| 40 | -0.05 | 0.53 | -0.09% | 0.87% | 6.9% |
| 60 | -0.08 | 0.43 | -0.16% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | 0.08 | 0.00 | -0.08 | 0.02 | 0.10 | 0.08 | 0.08 | 0.01 | 0.05 | 0.02 | 0.06 | -0.04 | 0.00 | 0.02 | -0.04 | 0.06 | 0.07 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.29 | 0.37 | 1.95 | -1.22 | 1.53 | 0.79 |
| 2013 | 0.08 | -1.09 | -1.97 | 0.02 | -3.67 | -0.99 | -1.68 |
| 2014 | 0.02 | -1.32 | -1.82 | -0.66 | -2.68 | -1.31 | -1.64 |
| 2015 | 0.04 | 1.72 | 0.78 | 1.69 | -0.97 | 1.40 | 0.67 |
| 2016 | -0.26 | 0.86 | -0.06 | -0.11 | -2.54 | 0.59 | -0.19 |
| 2017 | 0.11 | 2.65 | 1.85 | -0.04 | -2.39 | 2.50 | 1.91 |
| 2018 | 0.12 | 1.26 | 0.41 | 1.27 | -1.53 | 0.77 | 0.02 |
| 2019 | -0.25 | -0.09 | -1.00 | 0.24 | -0.79 | -0.03 | -0.86 |
| 2020 | -0.13 | 0.85 | 0.34 | -0.20 | -1.39 | 0.67 | 0.21 |
| 2021 | 0.09 | 2.03 | 1.34 | 0.25 | -1.51 | 1.94 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.68

- Top 1% of name-days: 26% of the gross P&L (20% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.57% against 1.34%).
- Against the market: long side 0.54% a year (Sharpe 0.39), short side 0.80% (Sharpe 0.45; positive = its names lagged the market); long share 41%. Raw: long 8.42%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.03 | 0.43 |
| mid | 51% | 0.69% | 0.52 | 0.35 |
| high | 46% | 0.61% | 0.80 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.231% | -17.3% | 2010 |
| ZAGG@2009-11-10 | ZAGG | 0.085% | 6.4% | 1012 |
| FOE@2004-01-02 | FOE | -0.076% | -5.7% | 2311 |
| TCO@2004-01-02 |  | -0.060% | -4.5% | 2266 |
| AIMT@2015-08-06 |  | 0.059% | 4.4% | 943 |
| TXMD@2013-04-23 | TXMD | 0.058% | 4.3% | 702 |
| ARNA@2004-01-02 | ARNA | 0.055% | 4.1% | 1594 |
| FCEL@2004-01-02 | FCEL | 0.054% | 4.1% | 273 |
| TASR@2004-01-02 | AXON | -0.054% | -4.0% | 2166 |
| TRCO@2014-12-05 |  | 0.053% | 3.9% | 964 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00748 | 281.1% | -2.1019% | -15.7% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | -0.04420 | -20.0% | 0.8840% | 6.6% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | 0.04357 | 20.1% | 0.8743% | 6.5% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.01978 | 30.8% | -0.6086% | -4.6% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.01084 | 53.2% | -0.5767% | -4.3% |  |
| 2016-05-03 | BBG@2004-12-10 | BBG | 0.05557 | -9.5% | -0.5279% | -4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00243 | 199.7% | 0.4850% | 3.6% |  |
| 2015-06-08 | CBPO@2009-12-02 | CBPO | -0.03317 | -12.4% | 0.4120% | 3.1% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00770 | 52.4% | -0.4039% | -3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00207 | 193.5% | 0.4009% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 82% of the gross P&L (19% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 2.96% against 3.23%).
- Against the market: long side 4.01% a year (Sharpe 0.47), short side -0.80% (Sharpe -0.11; positive = its names lagged the market); long share 125%. Raw: long 8.49%, short -5.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.77% | 0.21 | 0.39 |
| mid | -23% | -0.75% | -0.12 | 0.30 |
| high | 69% | 2.22% | 0.73 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 1.662% | 51.4% | 47 |
| ICPT@2012-10-11 | ICPT | -0.671% | -20.8% | 37 |
| VRAY@2016-03-31 | VRAY | -0.571% | -17.6% | 7 |
| TNET@2014-03-27 | TNET | 0.482% | 14.9% | 45 |
| TCO@2004-01-02 | TCO | -0.474% | -14.7% | 78 |
| BE@2018-07-25 | BE | 0.372% | 11.5% | 11 |
| AXK@2004-01-02 | AXDX | 0.364% | 11.3% | 48 |
| MGEE@2004-01-02 | MGEE | 0.345% | 10.7% | 101 |
| BLDP@2004-01-02 | BLDP | -0.344% | -10.6% | 10 |
| GLUU@2007-03-22 | GLUU | 0.339% | 10.5% | 14 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.07918 | 193.5% | 15.3201% | 47.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.02586 | 281.1% | -7.2679% | -22.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.10563 | -54.0% | -5.7046% | -17.7% |  |
| 2020-02-14 | TNET@2014-03-27 | TNET | 0.23476 | 20.0% | 4.6915% | 14.5% |  |
| 2020-07-15 | BE@2018-07-25 | BE | 0.13108 | 34.8% | 4.5663% | 14.1% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.08489 | -46.8% | -3.9747% | -12.3% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.06270 | 53.2% | -3.3369% | -10.3% |  |
| 2019-01-29 | AXK@2004-01-02 | AXDX | -0.22794 | -13.3% | 3.0309% | 9.4% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.06088 | 46.3% | 2.8176% | 8.7% |  |
| 2015-04-30 | GLUU@2007-03-22 | GLUU | 0.10954 | 25.2% | 2.7588% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.03 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **16,354**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
