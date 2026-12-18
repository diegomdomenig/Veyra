# r2_lc11_passenger_rev__1530_thr1

[1530] with mover threshold |z_j| > 1.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.03 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.09 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 37% / -20% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.52 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0087 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.00 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.36 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -1.54% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / -0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.30 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | -0.00 | -0.04 |
| residual Sharpe after momentum and reversal | -0.03 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.27 |
| rank IC x 100 | 0.12 | -0.15 |
| IC t-stat | 0.52 | -0.84 |
| P&L t-stat, gross, unsmoothed | -0.00 | -0.14 |
| Sharpe, gross, best-net half-life | -0.15 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.49 |
| best-net half-life | 40 | 20 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.13 | **-0.03** | 0.00 | 0.15 | 0.04 |
| unsmoothed (h0) | -0.00 | 0.02 | 0.00 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.10 | -0.02 | 0.06 | -0.09 | -0.03 | -0.12 | -0.09 | 0.02 | -0.07 | 0.05 | 0.07 | 0.07 | 0.07 | -0.02 | 0.05 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.32 | -0.00 | -21.85% | 21.60% | 171.5% |
| 2 | -2.17 | 0.07 | -7.66% | 7.65% | 60.7% |
| 5 | -1.36 | 0.13 | -3.83% | 3.94% | 31.2% |
| 10 | -0.93 | 0.12 | -2.31% | 2.36% | 18.7% |
| 20 | -0.78 | 0.00 | -1.71% | 1.47% | 11.6% |
| 40 | -0.75 | -0.15 | -1.54% | 0.99% | 7.9% |
| 60 | -0.76 | -0.23 | -1.57% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.41 | -0.09 | -0.30 | -0.05 | 0.07 | -0.29 | 0.37 | -0.14 | 0.59 | 0.14 | 0.13 | -0.06 | -0.15 | 0.14 | 0.10 | 0.04 | 0.05 | 0.28 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.16 | -1.69 | -0.79 | -4.73 | 0.08 | -0.71 |
| 2013 | 0.08 | 0.20 | -1.71 | 1.13 | -3.10 | -0.17 | -0.91 |
| 2014 | 0.32 | -0.70 | -2.83 | -0.88 | -5.39 | -0.23 | -0.96 |
| 2015 | 0.02 | -1.32 | -3.13 | -0.56 | -5.13 | -1.59 | -2.28 |
| 2016 | -0.36 | 0.39 | -1.63 | 0.82 | -3.88 | 0.70 | -0.06 |
| 2017 | 0.61 | 1.03 | -0.64 | 0.49 | -1.95 | 1.02 | 0.23 |
| 2018 | 0.17 | 1.29 | -0.24 | 0.48 | -2.43 | 0.27 | -0.51 |
| 2019 | 0.92 | 0.79 | -0.87 | 0.67 | -3.58 | 1.63 | 0.85 |
| 2020 | 0.08 | -0.10 | -1.12 | -0.71 | -2.81 | -0.21 | -0.71 |
| 2021 | -0.72 | -0.25 | -1.23 | -0.38 | -3.74 | -1.27 | -1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.13

- Top 1% of name-days: -58% of the gross P&L (37% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.25% against 0.36%).
- Against the market: long side -0.28% a year (Sharpe -0.12), short side 0.63% (Sharpe 0.24; positive = its names lagged the market); long share -79%. Raw: long 7.57%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.10% | 0.07 | 0.18 |
| mid | 77% | 0.28% | 0.16 | 0.24 |
| high | -5% | -0.02% | -0.01 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.215% | -60.2% | 143 |
| MARA@2014-07-28 | MARA | 0.142% | 39.8% | 251 |
| LCC@2005-09-27 | AAL | -0.137% | -38.5% | 2516 |
| SAVE@2011-05-26 | SAVE | 0.133% | 37.3% | 2412 |
| AMC@2013-12-18 | AMC | -0.132% | -37.0% | 1491 |
| TLRY@2018-07-19 | TLRY | 0.123% | 34.5% | 588 |
| STRP@2013-08-01 |  | 0.113% | 31.8% | 565 |
| AXSM@2015-11-19 | AXSM | 0.108% | 30.4% | 695 |
| SPWRA@2008-09-30 | SPWR | -0.105% | -29.5% | 2331 |
| IPOA@2017-09-29 | SPCE | -0.102% | -28.7% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.03940 | 30.3% | 1.1952% | 33.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01252 | 74.1% | 0.9284% | 26.1% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.01899 | -48.0% | -0.9114% | -25.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01278 | 68.6% | -0.8767% | -24.6% |  |
| 2020-08-05 | LVGO@2019-07-25 | LVGO | -0.07089 | -11.4% | 0.8078% | 22.7% |  |
| 2014-11-05 | ZU@2013-11-15 | ZU | 0.03399 | -21.7% | -0.7373% | -20.7% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.01488 | -46.5% | 0.6918% | 19.4% |  |
| 2020-03-16 | MSFT@2004-01-02 | MSFT | -0.04643 | -14.7% | 0.6844% | 19.2% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.02891 | 21.1% | -0.6100% | -17.1% |  |
| 2020-11-06 | TLRY@2018-07-19 | TLRY | 0.02627 | 23.1% | 0.6080% | 17.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: 2579% of the gross P&L (53% of the absolute contributions); top 10 names: -37819%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.55% against -0.00%).
- Against the market: long side -0.21% a year (Sharpe -0.04), short side 0.22% (Sharpe 0.04; positive = its names lagged the market); long share -7633%. Raw: long 7.94%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -65377% | 1.88% | 0.50 | 0.22 |
| mid | -7770% | 0.22% | 0.05 | 0.25 |
| high | 73247% | -2.10% | -0.45 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.582% | -20236.0% | 1740 |
| ABM@2004-01-02 | ABM | 0.473% | -16469.8% | 2493 |
| ZYNE@2015-08-05 | ZYNE | 0.408% | -14181.3% | 622 |
| PBYI@2012-10-19 | PBYI | -0.370% | 12890.6% | 1929 |
| MGG@2004-01-02 | MGM | 0.343% | -11923.7% | 2493 |
| GOOGL@2014-04-03 | GOOGL | -0.319% | 11110.7% | 1514 |
| ANF@2004-01-02 | ANF | -0.312% | 10853.6% | 2493 |
| LVS@2004-12-15 | LVS | 0.302% | -10499.7% | 2493 |
| LYFT@2019-03-29 | LYFT | -0.298% | 10377.9% | 434 |
| PCS@2007-04-19 | TMUS | 0.280% | -9741.2% | 2493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.08151 | 74.1% | 6.0435% | -21055.0% |  |
| 2020-06-18 | ABM@2004-01-02 | ABM | 0.24318 | 20.0% | 4.8591% | -16928.7% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.07320 | -55.7% | 4.0779% | -14206.9% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.06968 | -48.0% | -3.3452% | 11654.5% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | -0.08987 | 29.8% | -2.6820% | 9343.9% |  |
| 2017-07-12 | NRG@2004-03-25 | NRG | -0.08872 | 29.4% | -2.6072% | 9083.3% |  |
| 2020-03-24 | PENN@2004-01-02 | PENN | -0.06848 | 34.8% | -2.3829% | 8301.8% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | 0.08866 | 25.7% | 2.2747% | -7924.7% |  |
| 2012-07-31 | RLD@2010-07-16 | RLD | 0.09578 | -23.0% | -2.2045% | 7680.2% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.08130 | 25.7% | 2.0887% | -7276.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.04 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **14,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
