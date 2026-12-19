# dx_insider_gift_timing

Minus the number of large stock gifts (officers/directors, >= $1M and >= 5% of the holding) filed in the last h sessions [h=60, rank].

Family D, catalogue idea IN9; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.43** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.33 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.44 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 394% / 25% / 80% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.93 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.43 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -1.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.43 | **-0.33** | -0.16 | 0.01 | 0.18 |
| unsmoothed (h0) | -0.46 | -0.33 | -0.16 | -0.00 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.17 | 0.01 | -0.00 | -0.02 | -0.39 | -0.04 | -0.24 | -0.04 | 0.26 | 0.23 | 0.24 | 0.22 | -0.25 | 0.24 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | -0.46 | -1.76% | 0.70% | 5.6% |
| 2 | -0.88 | -0.44 | -1.55% | 0.52% | 4.1% |
| 5 | -0.84 | -0.43 | -1.47% | 0.46% | 3.6% |
| 10 | -0.82 | -0.44 | -1.42% | 0.41% | 3.3% |
| 20 | -0.87 | -0.50 | -1.44% | 0.36% | 2.9% |
| 40 | -0.98 | -0.63 | -1.57% | 0.31% | 2.4% |
| 60 | -1.05 | -0.71 | -1.65% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.68 | 0.68 | 0.67 | 0.68 | 0.67 | 0.68 | 0.69 | 0.71 | 0.70 | 0.71 | 0.72 | 0.74 | 0.76 | 0.76 | 0.74 | 0.76 | 0.77 | 0.75 | 0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | -0.79 | -1.28 | -0.35 | -1.03 | -0.85 | -1.30 |
| 2013 | 0.35 | 0.53 | 0.07 | 0.61 | -0.00 | 0.49 | 0.05 |
| 2014 | 1.12 | -0.42 | -0.92 | -0.37 | -1.05 | -0.47 | -0.95 |
| 2015 | 0.99 | -0.08 | -0.53 | 0.02 | -0.57 | -0.26 | -0.69 |
| 2016 | -0.16 | 1.45 | 1.02 | 1.36 | 0.76 | 1.47 | 1.06 |
| 2017 | 0.52 | -1.96 | -2.46 | -1.91 | -2.55 | -2.02 | -2.50 |
| 2018 | 0.60 | 0.12 | -0.25 | -0.18 | -0.67 | 0.09 | -0.26 |
| 2019 | 0.90 | -0.23 | -0.59 | -0.01 | -0.47 | -0.36 | -0.70 |
| 2020 | 0.99 | -2.00 | -2.30 | -2.17 | -2.54 | -1.87 | -2.15 |
| 2021 | 0.86 | -0.42 | -0.83 | -0.78 | -1.32 | -0.18 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.43

- Top 1% of name-days: 394% of the gross P&L (25% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -0.76% against -0.76%).
- Against the market: long side 0.21% a year (Sharpe 0.13), short side -0.99% (Sharpe -0.39; positive = its names lagged the market); long share -27%. Raw: long 8.08%, short -8.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.12% | -0.13 | 0.18 |
| mid | -7% | 0.05% | 0.05 | 0.27 |
| high | 91% | -0.69% | -0.48 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | -0.101% | 13.3% | 2162 |
| ANET@2014-06-06 | ANET | -0.084% | 11.0% | 1660 |
| AMC@2013-12-18 | AMC | -0.082% | 10.8% | 1491 |
| ZM@2019-04-18 | ZM | -0.080% | 10.6% | 442 |
| ARIA@2004-01-02 |  | 0.077% | -10.2% | 1257 |
| SCSS@2004-01-02 | SNBR | -0.071% | 9.3% | 2517 |
| TTWO@2004-01-02 | TTWO | -0.067% | 8.8% | 2517 |
| LAD@2004-01-02 | LAD | -0.067% | 8.8% | 2517 |
| SLDB@2018-01-26 | SLDB | -0.066% | 8.7% | 191 |
| NOW@2012-06-29 | NOW | -0.066% | 8.6% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00621 | -66.0% | 0.4095% | -5.4% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | -0.00719 | 51.5% | -0.3706% | 4.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00386 | 95.2% | -0.3680% | 4.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00600 | 55.4% | -0.3323% | 4.4% |  |
| 2019-08-16 | SLDB@2018-01-26 | SLDB | -0.00724 | 43.3% | -0.3130% | 4.1% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | -0.00811 | -38.1% | 0.3087% | -4.1% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00723 | -42.5% | 0.3071% | -4.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00469 | 61.9% | -0.2905% | 3.8% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00645 | -44.4% | 0.2868% | -3.8% |  |
| 2016-08-03 | RUBI@2014-04-02 | RUBI | -0.00875 | -32.7% | 0.2861% | -3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.46

- Top 1% of name-days: 368% of the gross P&L (26% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -0.79% against -0.81%).
- Against the market: long side 0.15% a year (Sharpe 0.09), short side -0.97% (Sharpe -0.38; positive = its names lagged the market); long share -18%. Raw: long 8.03%, short -8.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.20% | -0.22 | 0.18 |
| mid | -4% | 0.03% | 0.03 | 0.27 |
| high | 80% | -0.65% | -0.44 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | -0.102% | 12.5% | 2162 |
| ANET@2014-06-06 | ANET | -0.085% | 10.5% | 1660 |
| AMC@2013-12-18 | AMC | -0.082% | 10.1% | 1491 |
| ZM@2019-04-18 | ZM | -0.077% | 9.5% | 442 |
| AMZN@2004-01-02 | AMZN | -0.072% | 8.9% | 2517 |
| RETA@2016-05-26 | RETA | -0.070% | 8.6% | 837 |
| ARIA@2004-01-02 |  | 0.069% | -8.5% | 1250 |
| SCSS@2004-01-02 | SNBR | -0.062% | 7.6% | 2517 |
| TPX@2004-01-02 | TPX | -0.061% | 7.5% | 2517 |
| TTWO@2004-01-02 | TTWO | -0.060% | 7.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00595 | -66.0% | 0.3924% | -4.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00395 | 95.2% | -0.3759% | 4.6% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | -0.00709 | 51.5% | -0.3652% | 4.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00556 | 61.9% | -0.3442% | 4.2% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00598 | 57.0% | -0.3411% | 4.2% |  |
| 2019-08-16 | SLDB@2018-01-26 | SLDB | -0.00734 | 43.3% | -0.3177% | 3.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00563 | 55.4% | -0.3119% | 3.8% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00728 | -42.5% | 0.3095% | -3.8% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | -0.00777 | -38.1% | 0.2958% | -3.6% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00654 | -44.4% | 0.2907% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.64 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **85,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
