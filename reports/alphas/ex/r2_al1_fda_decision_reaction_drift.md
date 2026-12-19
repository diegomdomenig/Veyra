# r2_al1_fda_decision_reaction_drift

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; x = clip(RZ, +-4) where |RZ| >= 1, decayed linearly over 20 sessions (catalogue main, variant a).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.19 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.20 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 30% / 328% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.63 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.13 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.20 | -0.15 |
| residual Sharpe after momentum and reversal | 0.19 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.13 |
| rank IC x 100 | -0.14 | -1.07 |
| IC t-stat | -0.28 | -1.85 |
| P&L t-stat, gross, unsmoothed | -0.63 | -0.49 |
| Sharpe, gross, best-net half-life | 0.20 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.20 | **0.19** | 0.07 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.20 | -0.23 | 0.05 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00 | -0.09 | 0.05 | 0.00 | -0.06 | 0.04 | 0.01 | -0.01 | 0.05 | -0.00 | -0.01 | 0.05 | 0.02 | 0.01 | 0.02 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.20 | -2.48% | 1.26% | 10.0% |
| 2 | -0.48 | -0.30 | -2.99% | 1.02% | 8.1% |
| 5 | -0.60 | -0.44 | -3.80% | 0.86% | 6.8% |
| 10 | -0.42 | -0.28 | -2.68% | 0.72% | 5.7% |
| 20 | -0.19 | -0.07 | -1.30% | 0.63% | 5.0% |
| 40 | 0.09 | 0.20 | 0.60% | 0.56% | 4.5% |
| 60 | 0.02 | 0.14 | 0.14% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | 0.18 | -0.00 | -0.50 | -0.32 | -0.05 | -0.06 | -0.12 | -0.27 | -0.15 | 0.13 | 0.18 | 0.44 | 0.54 | 1.10 | 0.90 | 0.68 | 1.24 | 1.22 | 0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 7.95 | 1.12 | 1.01 | 1.34 | 1.16 | 1.12 | 1.01 |
| 2013 | -1.18 | -0.86 | -1.00 | 0.10 | -0.17 | -0.86 | -1.00 |
| 2014 | -3.72 | -0.36 | -0.48 | -1.13 | -1.38 | -0.36 | -0.48 |
| 2015 | 0.24 | 0.66 | 0.53 | 0.35 | 0.05 | 0.66 | 0.53 |
| 2016 | 3.52 | 1.48 | 1.37 | 2.32 | 2.13 | 1.48 | 1.37 |
| 2017 | -0.62 | -0.80 | -0.93 | 0.21 | -0.03 | -0.80 | -0.93 |
| 2018 | 1.23 | -1.11 | -1.24 | -0.76 | -1.07 | -1.11 | -1.24 |
| 2019 | -0.47 | -0.42 | -0.54 | 1.73 | 1.37 | -0.42 | -0.54 |
| 2020 | -1.19 | 1.34 | 1.24 | -0.94 | -1.16 | 1.34 | 1.24 |
| 2021 | -0.12 | 0.26 | 0.14 | -1.92 | -2.20 | 0.26 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.20

- Top 1% of name-days: 4% of the gross P&L (30% of the absolute contributions); top 10 names: 328%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 1.28% against 1.39%).
- Against the market: long side 0.73% a year (Sharpe 0.09), short side 0.65% (Sharpe 0.08; positive = its names lagged the market); long share 53%. Raw: long 7.55%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.28% | 0.08 | 0.14 |
| mid | 8% | 0.11% | 0.02 | 0.18 |
| high | 72% | 1.00% | 0.19 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 0.787% | 56.6% | 2006 |
| EXEL@2004-01-02 | EXEL | 0.615% | 44.3% | 1604 |
| KERX@2004-01-02 | KERX | 0.602% | 43.3% | 872 |
| REGN@2004-01-02 | REGN | 0.579% | 41.7% | 2338 |
| VRTX@2004-01-02 | VRTX | 0.578% | 41.6% | 2338 |
| LLY@2004-01-02 | LLY | 0.497% | 35.8% | 2338 |
| SGEN@2004-01-02 | SGEN | 0.492% | 35.4% | 2338 |
| BMRN@2004-01-02 | BMRN | -0.485% | -34.9% | 2338 |
| GILD@2004-01-02 | GILD | 0.485% | 34.9% | 2338 |
| VNDA@2006-04-12 | VNDA | 0.413% | 29.7% | 2006 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07761 | 55.4% | 4.2967% | 31.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.07978 | -44.4% | -3.5448% | -25.5% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.17006 | -17.2% | 2.9305% | 21.1% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.18150 | -12.0% | -2.1696% | -15.6% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.18110 | 11.4% | 2.0653% | 14.9% |  |
| 2019-06-25 | ABBVw@2012-12-10 | ABBV | -0.12349 | -16.3% | 2.0071% | 14.5% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.04348 | -44.3% | 1.9262% | 13.9% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10515 | 17.9% | 1.8812% | 13.6% |  |
| 2017-03-15 | AMPH@2014-06-25 | AMPH | -0.17367 | 10.1% | -1.7509% | -12.6% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.10387 | 15.7% | 1.6286% | 11.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -77% of the gross P&L (40% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -1.04% against -1.12%).
- Against the market: long side -0.27% a year (Sharpe -0.05), short side -0.84% (Sharpe -0.14; positive = its names lagged the market); long share 24%. Raw: long 2.83%, short -3.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.02% | -0.01 | 0.07 |
| mid | 71% | -0.79% | -0.21 | 0.08 |
| high | 27% | -0.30% | -0.07 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.555% | 49.7% | 901 |
| BIIB@2004-01-02 | BIIB | -0.511% | 45.8% | 1034 |
| VRX@2004-01-02 | BHC | -0.485% | 43.5% | 1034 |
| RDUS@2014-06-06 | RDUS | -0.459% | 41.1% | 882 |
| SUPN@2012-05-01 | SUPN | 0.411% | -36.8% | 882 |
| VRTX@2004-01-02 | VRTX | 0.354% | -31.7% | 1034 |
| AMGN@2004-01-02 | AMGN | -0.331% | 29.7% | 1034 |
| ABBVw@2012-12-10 | ABBV | 0.305% | -27.3% | 982 |
| ESPR@2013-06-26 | ESPR | 0.304% | -27.2% | 901 |
| PTLA@2013-05-22 |  | 0.300% | -26.9% | 679 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.14145 | -23.4% | 3.3048% | -29.6% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22167 | -13.0% | 2.8867% | -25.9% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.15089 | 17.1% | -2.5817% | 23.2% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17877 | 14.3% | 2.5583% | -22.9% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16586 | -14.6% | -2.4211% | 21.7% |  |
| 2021-11-01 | OMER@2009-10-08 | OMER | -0.22699 | 9.7% | -2.2083% | 19.8% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19812 | 10.6% | 2.1089% | -18.9% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.12160 | -17.2% | 2.0954% | -18.8% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.21982 | 9.1% | -2.0073% | 18.0% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20094 | -9.9% | 1.9819% | -17.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | -0.71 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **74,930**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
