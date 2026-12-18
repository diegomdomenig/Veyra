# r2_fs90_fourteen_week_quarter__ant_h5

Anticipation leg alone, held 5 more sessions from the release.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 115% / 61% / 39% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0582 / 2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 5.42% |
| daily turnover | 9.6% |
| cost-model cost a year | 13.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 5.71% / 0.97% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.63 |
| residual Sharpe after momentum and reversal | 0.74 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.64 |
| rank IC x 100 | -0.32 | 0.09 |
| IC t-stat | -0.80 | 0.45 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.99 |
| Sharpe, gross, best-net half-life | 0.70 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.54 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.74** | -0.03 | -0.09 | 0.00 |
| unsmoothed (h0) | 0.70 | 0.74 | -0.03 | -0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.02 | 0.00 | -0.02 | 0.01 | 0.06 | -0.01 | 0.06 | 0.00 | -0.02 | 0.03 | -0.03 | 0.01 | -0.03 | -0.01 | 0.02 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.70 | 5.42% | 1.21% | 9.6% |
| 2 | 0.40 | 0.52 | 3.67% | 1.00% | 7.9% |
| 5 | 0.38 | 0.50 | 3.22% | 0.86% | 6.8% |
| 10 | 0.43 | 0.54 | 3.36% | 0.75% | 6.0% |
| 20 | 0.04 | 0.15 | 0.24% | 0.61% | 4.8% |
| 40 | -0.26 | -0.14 | -1.52% | 0.48% | 3.8% |
| 60 | -0.39 | -0.24 | -1.71% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.45 | -0.36 | -0.36 | -0.39 | -0.62 | -0.78 | -0.80 | -1.12 | -1.03 | -1.11 | -1.20 | -1.22 | -1.12 | -1.15 | -0.92 | -0.69 | -0.58 | -0.82 | -0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.05 | 1.68 | 1.44 | 1.68 | 1.44 | 1.68 | 1.44 |
| 2013 | -0.85 | -0.39 | -0.66 | -0.39 | -0.66 | -0.39 | -0.66 |
| 2014 | -0.61 | 0.61 | 0.49 | 0.61 | 0.49 | 0.61 | 0.49 |
| 2015 | 0.48 | 0.30 | 0.09 | 0.30 | 0.09 | 0.30 | 0.09 |
| 2016 | 1.81 | 0.86 | 0.75 | 0.86 | 0.75 | 0.86 | 0.75 |
| 2017 | 0.40 | 2.49 | 2.27 | 2.49 | 2.27 | 2.49 | 2.27 |
| 2018 | 0.21 | 0.06 | -0.06 | 0.06 | -0.06 | 0.06 | -0.06 |
| 2019 | -1.16 | -0.34 | -0.41 | -0.34 | -0.41 | -0.34 | -0.41 |
| 2020 | 2.22 | 1.53 | 1.40 | 1.53 | 1.40 | 1.53 | 1.40 |
| 2021 | -3.85 | 0.99 | 0.86 | 0.99 | 0.86 | 0.99 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 115% of the gross P&L (61% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 6.79% against 6.74%).
- Against the market: long side 5.71% a year (Sharpe 0.58), short side 0.97% (Sharpe 0.32; positive = its names lagged the market); long share 85%. Raw: long 9.60%, short -2.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 3.76% | 0.56 | 0.14 |
| mid | 17% | 1.17% | 0.17 | 0.14 |
| high | 27% | 1.81% | 0.48 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SKY@2004-01-02 | SKY | 1.043% | 15.5% | 302 |
| DBRN@2004-01-02 | ASNA | -1.013% | -15.0% | 634 |
| SVU@2004-01-02 |  | -0.988% | -14.7% | 531 |
| TFM@2010-11-05 | TFM | 0.940% | 13.9% | 523 |
| GMCR@2004-01-02 |  | 0.788% | 11.7% | 523 |
| EAT@2004-01-02 | EAT | 0.772% | 11.5% | 1105 |
| DLTH@2015-11-20 | DLTH | -0.733% | -10.9% | 294 |
| SYNA@2004-01-02 | SYNA | 0.617% | 9.1% | 1105 |
| KORS@2011-12-15 | CPRI | 0.604% | 9.0% | 958 |
| WGO@2004-01-02 | WGO | 0.588% | 8.7% | 831 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -15.6% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.35417 | 23.5% | 8.3380% | 12.4% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 12.0% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.29883 | -25.2% | -7.5405% | -11.2% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 10.1% |  |
| 2020-03-25 | SCS@2004-01-02 | SCS | 0.40680 | 15.2% | 6.1648% | 9.2% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30189 | -18.5% | -5.5704% | -8.3% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.16880 | 29.8% | 5.0373% | 7.5% |  |
| 2016-08-11 | EAT@2004-01-02 | EAT | 0.40518 | 12.2% | 4.9601% | 7.4% |  |
| 2014-07-18 | RECN@2004-01-02 | RECN | 0.29535 | 15.3% | 4.5229% | 6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.56 | -0.55 |

## Trials

Trials in this window, every evaluation counted: **62,624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
