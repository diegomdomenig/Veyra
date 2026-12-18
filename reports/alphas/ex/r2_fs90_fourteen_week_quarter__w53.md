# r2_fs90_fourteen_week_quarter__w53

As the main score, anniversary events only where the long quarter's fiscal year is 53 weeks (formed once that annual period is known).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.63 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.69 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 59% / -0% |
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.68 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 4.41% |
| daily turnover | 11.1% |
| cost-model cost a year | 7.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.21% / 2.81% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.58 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.49 | 0.52 |
| residual Sharpe after momentum and reversal | 0.63 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.65 |
| rank IC x 100 | -0.45 | 0.02 |
| IC t-stat | -1.68 | 0.16 |
| P&L t-stat, gross, unsmoothed | 1.56 | 1.65 |
| Sharpe, gross, best-net half-life | 0.60 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.47 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.60 | **0.63** | -0.02 | -0.09 | 0.00 |
| unsmoothed (h0) | 0.49 | 0.49 | -0.04 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | -0.01 | 0.01 | -0.00 | -0.01 | 0.00 | 0.05 | -0.00 | -0.01 | 0.02 | -0.02 | 0.01 | -0.01 | -0.03 | 0.01 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.49 | 3.45% | 2.30% | 18.3% |
| 2 | 0.32 | 0.49 | 3.83% | 1.81% | 14.4% |
| 5 | 0.44 | 0.60 | 4.41% | 1.40% | 11.1% |
| 10 | 0.38 | 0.54 | 2.97% | 1.00% | 7.9% |
| 20 | 0.18 | 0.34 | 1.06% | 0.69% | 5.5% |
| 40 | -0.17 | 0.02 | -0.68% | 0.50% | 4.0% |
| 60 | -0.30 | -0.11 | -1.11% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.43 | -0.30 | -0.26 | -0.08 | -0.06 | -0.32 | -0.27 | -0.36 | -0.36 | -0.44 | -0.55 | -0.38 | -0.37 | -0.42 | -0.30 | -0.15 | -0.24 | -0.33 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.50 | 1.29 | 2.11 | 1.83 | 1.50 | 1.29 |
| 2013 | -0.47 | 1.50 | 1.28 | 0.57 | 0.26 | 1.50 | 1.28 |
| 2014 | -0.46 | -1.08 | -1.17 | -0.98 | -1.08 | -1.08 | -1.17 |
| 2015 | 0.13 | 2.27 | 2.06 | 1.51 | 1.21 | 2.27 | 2.06 |
| 2016 | 0.32 | 1.14 | 0.94 | 0.42 | 0.21 | 1.14 | 0.94 |
| 2017 | -0.70 | 0.87 | 0.64 | 0.20 | -0.03 | 0.87 | 0.64 |
| 2018 | -0.31 | 0.00 | -0.10 | 0.50 | 0.31 | 0.00 | -0.10 |
| 2019 | -1.67 | -0.96 | -1.14 | -0.67 | -0.87 | -0.96 | -1.14 |
| 2020 | 1.06 | 1.69 | 1.55 | 1.88 | 1.68 | 1.69 | 1.55 |
| 2021 | -2.21 | 0.86 | 0.66 | 1.27 | 0.99 | 0.86 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.60

- Top 1% of name-days: 93% of the gross P&L (59% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 6.49% against 6.02%).
- Against the market: long side 3.21% a year (Sharpe 0.47), short side 2.81% (Sharpe 0.33; positive = its names lagged the market); long share 53%. Raw: long 8.59%, short -2.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 2.25% | 0.30 | 0.26 |
| mid | 20% | 1.23% | 0.21 | 0.26 |
| high | 42% | 2.55% | 0.50 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.589% | -26.4% | 691 |
| SKY@2004-01-02 | SKY | 0.640% | 10.6% | 657 |
| KORS@2011-12-15 | CPRI | 0.634% | 10.5% | 1928 |
| SVU@2004-01-02 |  | -0.621% | -10.3% | 1008 |
| NTAP@2004-01-02 | NTAP | -0.529% | -8.8% | 2129 |
| LIZ@2004-01-02 |  | 0.527% | 8.8% | 1258 |
| DBRN@2004-01-02 | ASNA | -0.519% | -8.6% | 1115 |
| WGO@2004-01-02 | WGO | 0.503% | 8.4% | 1678 |
| STX@2004-01-02 | STX | 0.495% | 8.2% | 2129 |
| RI@2004-01-02 | RT | 0.451% | 7.5% | 973 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.30781 | 47.2% | -14.5328% | -24.2% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26466 | 25.7% | 6.7990% | 11.3% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.30167 | 18.9% | 5.6917% | 9.5% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30156 | -18.5% | -5.5643% | -9.2% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.15593 | -29.9% | -4.6664% | -7.8% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | -0.20501 | -20.3% | 4.1558% | 6.9% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.23369 | -15.6% | -3.6483% | -6.1% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.11841 | 29.8% | 3.5335% | 5.9% |  |
| 2012-11-28 | GMCR@2004-01-02 | GMCR | 0.12666 | 27.3% | 3.4607% | 5.8% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.25315 | -13.5% | 3.4239% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 102% of the gross P&L (62% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 6.39% against 5.92%).
- Against the market: long side 4.17% a year (Sharpe 0.52), short side 1.71% (Sharpe 0.17; positive = its names lagged the market); long share 71%. Raw: long 10.24%, short -4.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.75% | 0.19 | 0.20 |
| mid | 36% | 2.14% | 0.30 | 0.20 |
| high | 34% | 2.03% | 0.36 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.846% | -31.2% | 518 |
| SKY@2004-01-02 | SKY | 1.060% | 17.9% | 522 |
| DBRN@2004-01-02 | ASNA | -0.976% | -16.5% | 846 |
| WGO@2004-01-02 | WGO | 0.694% | 11.7% | 1310 |
| LZB@2004-01-02 | LZB | -0.692% | -11.7% | 1656 |
| SONO@2018-08-02 | SONO | 0.629% | 10.6% | 417 |
| FSLR@2006-11-17 | FSLR | 0.609% | 10.3% | 1656 |
| SGH@2017-05-24 | SGH | 0.581% | 9.8% | 541 |
| WDC@2004-01-02 | WDC | 0.547% | 9.2% | 1656 |
| VSAT@2004-01-02 | VSAT | -0.493% | -8.3% | 1656 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37692 | 47.2% | -17.7957% | -30.1% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -17.8% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.41235 | 22.1% | -9.1284% | -15.4% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 13.7% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 11.5% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30189 | -18.5% | -5.5704% | -9.4% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.16710 | 29.8% | 4.9865% | 8.4% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.19137 | 23.5% | 4.5053% | 7.6% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.28487 | -15.6% | -4.4474% | -7.5% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.32481 | -13.5% | 4.3931% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.49 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **61,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
