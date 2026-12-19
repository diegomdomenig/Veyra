# r2_fq90_profit_threshold_cross__n4

As the catalogue form, previous streak of 4 quarters (at least 3 observed).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.15 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.11 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -354% / 33% / 238% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -2.07 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0061 / 2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.00% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.02 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.09 | 0.01 |
| residual Sharpe after momentum and reversal | -0.15 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.03 |
| rank IC x 100 | -0.36 | -0.19 |
| IC t-stat | -2.07 | -1.54 |
| P&L t-stat, gross, unsmoothed | 0.26 | 0.03 |
| Sharpe, gross, best-net half-life | 0.10 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.18 |
| best-net half-life | 2 | 2 |
| style R² | 0.27 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.10 | **-0.15** | 0.33 | 0.03 | 0.27 |
| unsmoothed (h0) | 0.09 | -0.17 | 0.33 | 0.03 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.05 | -0.02 | 0.01 | 0.06 | 0.45 | -0.06 | 0.12 | 0.11 | -0.18 | -0.22 | -0.04 | -0.10 | 0.23 | 0.27 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.09 | -0.63% | 0.63% | 5.0% |
| 2 | -0.16 | 0.10 | -0.46% | 0.50% | 4.0% |
| 5 | -0.16 | 0.08 | -0.47% | 0.46% | 3.6% |
| 10 | -0.20 | 0.04 | -0.57% | 0.43% | 3.4% |
| 20 | -0.24 | -0.00 | -0.65% | 0.40% | 3.1% |
| 40 | -0.23 | 0.01 | -0.59% | 0.36% | 2.9% |
| 60 | -0.22 | 0.02 | -0.55% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.35 | -0.36 | -0.33 | -0.33 | -0.33 | -0.32 | -0.34 | -0.35 | -0.35 | -0.34 | -0.33 | -0.32 | -0.33 | -0.31 | -0.30 | -0.32 | -0.31 | -0.32 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | 1.87 | 1.60 | 1.71 | 1.38 | 1.87 | 1.60 |
| 2013 | -0.17 | -1.35 | -1.72 | -1.25 | -1.68 | -1.35 | -1.72 |
| 2014 | -1.21 | -0.90 | -1.22 | -0.92 | -1.31 | -0.90 | -1.22 |
| 2015 | -0.65 | 0.51 | 0.28 | 0.55 | 0.28 | 0.51 | 0.28 |
| 2016 | -0.20 | -2.07 | -2.31 | -1.99 | -2.27 | -2.07 | -2.31 |
| 2017 | -0.53 | 0.84 | 0.54 | 0.83 | 0.47 | 0.84 | 0.54 |
| 2018 | 0.08 | -0.23 | -0.54 | -0.09 | -0.46 | -0.23 | -0.54 |
| 2019 | -0.59 | -0.15 | -0.41 | -0.32 | -0.64 | -0.15 | -0.41 |
| 2020 | -0.85 | 0.11 | -0.07 | -0.02 | -0.24 | 0.11 | -0.07 |
| 2021 | 1.47 | 2.41 | 2.09 | 2.50 | 2.14 | 2.41 | 2.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.10

- Top 1% of name-days: -354% of the gross P&L (33% of the absolute contributions); top 10 names: 238%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.32% against 0.30%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 0.29% (Sharpe 0.09; positive = its names lagged the market); long share 0%. Raw: long 7.88%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.02% | 0.01 | 0.36 |
| mid | 76% | 0.22% | 0.13 | 0.33 |
| high | 18% | 0.05% | 0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.118% | 39.5% | 1929 |
| AMD@2004-01-02 | AMD | 0.097% | 32.5% | 1532 |
| DVN@2004-01-02 | DVN | 0.089% | 30.0% | 2517 |
| SIG@2004-11-16 | SIG | 0.086% | 28.7% | 2517 |
| ANR@2005-02-15 | ANR | 0.084% | 28.2% | 564 |
| WPXw@2011-12-12 |  | -0.080% | -26.9% | 1969 |
| BCEI@2011-12-15 |  | 0.080% | 26.8% | 1590 |
| EDMC@2009-10-02 | EDMC | 0.080% | 26.7% | 147 |
| VRX@2004-01-02 | BHC | 0.079% | 26.4% | 2517 |
| DO@2004-01-02 | DO | 0.078% | 26.0% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00475 | 114.4% | -0.5437% | -18.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00592 | -87.3% | 0.5174% | 17.4% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00562 | 83.0% | -0.4666% | -15.7% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00797 | 55.4% | 0.4411% | 14.8% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00953 | -44.4% | 0.4226% | 14.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00488 | 84.2% | -0.4107% | -13.8% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.00860 | 43.1% | 0.3702% | 12.4% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00743 | -49.7% | 0.3689% | 12.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00488 | 75.0% | -0.3659% | -12.3% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00651 | 55.9% | -0.3640% | -12.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -443% of the gross P&L (33% of the absolute contributions); top 10 names: 218%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.26% against 0.25%).
- Against the market: long side -0.09% a year (Sharpe -0.04), short side 0.34% (Sharpe 0.10; positive = its names lagged the market); long share -38%. Raw: long 7.79%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.07% | 0.04 | 0.36 |
| mid | 71% | 0.18% | 0.10 | 0.33 |
| high | 0% | 0.00% | 0.00 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.114% | 45.5% | 1929 |
| AMD@2004-01-02 | AMD | 0.097% | 38.5% | 1532 |
| WPXw@2011-12-12 |  | -0.091% | -36.1% | 1969 |
| DVN@2004-01-02 | DVN | 0.088% | 35.0% | 2517 |
| ANR@2005-02-15 | ANR | 0.087% | 34.6% | 564 |
| SSP@2004-01-02 | SSP | 0.083% | 33.1% | 2055 |
| BCEI@2011-12-15 |  | 0.083% | 33.0% | 1590 |
| DO@2004-01-02 | DO | 0.082% | 32.7% | 2034 |
| EDMC@2009-10-02 | EDMC | 0.081% | 32.1% | 147 |
| CVI@2007-10-23 | CVI | -0.075% | -29.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00453 | 114.4% | -0.5185% | -20.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00584 | -87.3% | 0.5101% | 20.3% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00556 | 83.0% | -0.4609% | -18.4% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00967 | -44.4% | 0.4292% | 17.1% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00768 | 55.4% | 0.4254% | 16.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00488 | 84.2% | -0.4105% | -16.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00349 | 108.3% | 0.3779% | 15.1% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.00857 | 43.1% | 0.3690% | 14.7% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00736 | -49.7% | 0.3653% | 14.5% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00651 | 55.9% | -0.3639% | -14.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.34 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **90,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
