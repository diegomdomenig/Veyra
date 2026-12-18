# r2_al48_pat_grant_window_return__diff_often

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 26 weeks; E_pat names with more than 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.11 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 265% / 13% / 87% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 33% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.64% / -2.95% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 11% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.35 | -0.23 |
| residual Sharpe after momentum and reversal | -0.09 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | 0.07 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 0.70 | 0.66 |
| P&L t-stat, gross, unsmoothed | -1.18 | -0.76 |
| Sharpe, gross, best-net half-life | -0.12 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.12 | **-0.09** | -0.05 | 0.00 | 0.01 |
| unsmoothed (h0) | -0.35 | -0.37 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.07 | -0.01 | -0.02 | -0.04 | -0.08 | 0.03 | -0.02 | 0.01 | 0.06 | 0.06 | 0.06 | 0.07 | -0.03 | 0.02 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.35 | -2.19% | 1.13% | 9.0% |
| 2 | -0.84 | -0.42 | -1.96% | 0.73% | 5.8% |
| 5 | -0.73 | -0.38 | -1.71% | 0.57% | 4.5% |
| 10 | -0.64 | -0.33 | -1.51% | 0.48% | 3.8% |
| 20 | -0.52 | -0.24 | -1.25% | 0.42% | 3.3% |
| 40 | -0.40 | -0.15 | -1.01% | 0.38% | 3.0% |
| 60 | -0.36 | -0.12 | -0.91% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.02 | 0.05 | 0.01 | 0.01 | -0.02 | -0.02 | -0.05 | -0.00 | -0.04 | -0.01 | -0.02 | 0.00 | -0.04 | -0.00 | 0.02 | 0.02 | 0.06 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.26 | -0.53 | -0.77 | -1.52 | -0.26 | -0.53 |
| 2013 | 0.58 | 0.11 | -0.12 | 0.29 | -0.30 | 0.11 | -0.12 |
| 2014 | 0.82 | 1.53 | 1.23 | 1.86 | 1.16 | 1.53 | 1.23 |
| 2015 | -0.35 | -1.62 | -1.91 | -1.24 | -1.93 | -1.62 | -1.91 |
| 2016 | 0.13 | 0.30 | 0.08 | -0.89 | -1.49 | 0.30 | 0.08 |
| 2017 | 0.01 | 0.92 | 0.63 | -0.10 | -0.76 | 0.92 | 0.63 |
| 2018 | -0.16 | -1.27 | -1.49 | -1.11 | -1.67 | -1.27 | -1.49 |
| 2019 | 0.26 | -0.03 | -0.28 | -0.10 | -0.70 | -0.03 | -0.28 |
| 2020 | -0.54 | -1.37 | -1.57 | -1.29 | -1.78 | -1.37 | -1.57 |
| 2021 | 0.14 | 1.28 | 1.06 | 0.29 | -0.25 | 1.28 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.12

- Top 1% of name-days: 265% of the gross P&L (13% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.28% against -0.30%).
- Against the market: long side 2.64% a year (Sharpe 0.83), short side -2.95% (Sharpe -0.88; positive = its names lagged the market); long share -860%. Raw: long 10.50%, short -10.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -78% | 0.23% | 0.20 | 0.10 |
| mid | -7% | 0.02% | 0.01 | 0.26 |
| high | 185% | -0.55% | -0.29 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.370% | -124.6% | 1544 |
| SNAP@2017-03-02 | SNAP | -0.200% | 67.5% | 967 |
| DXCM@2005-04-14 | DXCM | -0.195% | 65.7% | 2458 |
| AVGO@2009-08-06 | AVGO | -0.190% | 64.0% | 2517 |
| FTNT@2009-11-18 | FTNT | -0.164% | 55.3% | 2041 |
| PLT@2004-01-02 | POLY | -0.162% | 54.5% | 573 |
| SQ@2015-11-19 | SQ | 0.146% | -49.3% | 1279 |
| THRX@2004-10-05 | THRX | 0.144% | -48.4% | 772 |
| HAR@2004-01-02 |  | -0.142% | 48.0% | 1321 |
| NDSN@2004-01-02 | NDSN | 0.137% | -46.1% | 2415 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-04 | NUVA@2004-05-13 | NUVA | -0.01669 | -32.8% | 0.5483% | -18.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.01224 | -44.4% | -0.5440% | 18.3% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00999 | 48.9% | 0.4883% | -16.5% |  |
| 2021-07-23 | VNE@2018-07-02 | VNE | 0.00854 | 56.4% | 0.4814% | -16.2% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | 0.00975 | -48.5% | -0.4727% | 15.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00729 | 61.9% | -0.4512% | 15.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00806 | 55.4% | 0.4461% | -15.0% |  |
| 2012-05-01 | NUVA@2004-05-13 | NUVA | -0.01790 | 23.1% | -0.4126% | 13.9% |  |
| 2018-02-08 | IRBT@2005-11-09 | IRBT | 0.01284 | -32.1% | -0.4118% | 13.9% |  |
| 2019-01-02 | NTGR@2004-01-02 | NTGR | 0.01150 | -35.7% | -0.4113% | 13.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 124% of the gross P&L (11% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.72% against -0.81%).
- Against the market: long side 2.01% a year (Sharpe 0.63), short side -2.83% (Sharpe -0.87; positive = its names lagged the market); long share -246%. Raw: long 9.87%, short -10.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | -0.06% | -0.06 | 0.09 |
| mid | 11% | -0.09% | -0.06 | 0.25 |
| high | 82% | -0.66% | -0.38 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.254% | -31.4% | 1341 |
| NDSN@2004-01-02 | NDSN | 0.190% | -23.5% | 2362 |
| AVGO@2009-08-06 | AVGO | -0.176% | 21.8% | 2517 |
| PANL@2004-01-02 | OLED | 0.174% | -21.5% | 2371 |
| SPB@2010-03-18 | SPB | -0.123% | 15.2% | 1125 |
| PLT@2004-01-02 | POLY | -0.120% | 14.8% | 489 |
| VMW@2007-08-14 | VMW | -0.119% | 14.7% | 2517 |
| OVTI@2004-01-02 |  | 0.118% | -14.6% | 1026 |
| REGN@2004-01-02 | REGN | 0.117% | -14.5% | 1658 |
| GRPN@2011-11-04 | GRPN | -0.106% | 13.1% | 365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.01140 | -44.4% | -0.5064% | 6.3% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | -0.01152 | 40.4% | -0.4655% | 5.8% |  |
| 2020-03-13 | AVYA@2018-01-17 | AVYA | -0.01143 | 39.2% | -0.4482% | 5.6% |  |
| 2016-01-11 | AFFX@2004-01-02 | AFFX | -0.00803 | 51.6% | -0.4139% | 5.1% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | 0.00947 | -40.2% | -0.3811% | 4.7% |  |
| 2018-11-07 | INFN@2007-06-07 | INFN | 0.01139 | -33.4% | -0.3802% | 4.7% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00677 | 55.4% | 0.3748% | -4.6% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.00666 | 53.7% | -0.3575% | 4.4% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | 0.01104 | 31.7% | 0.3495% | -4.3% |  |
| 2018-02-08 | INFN@2007-06-07 | INFN | -0.01120 | 29.9% | -0.3344% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.77 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **44,858**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
