# r2_in35_no_sell_into_strength__z1_h60

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; event form: +1 from the first session all hold for H sessions, ending at the first sale known after it; 0 elsewhere; H = 60.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.13 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.15 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1083% / 32% / 6% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.25 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.87 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | -0.27 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.27 | -0.36 |
| residual Sharpe after momentum and reversal | -0.13 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | -0.24 |
| rank IC x 100 | -0.25 | -0.01 |
| IC t-stat | -1.25 | -0.03 |
| P&L t-stat, gross, unsmoothed | -0.87 | -1.17 |
| Sharpe, gross, best-net half-life | -0.14 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.50 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.14 | **-0.13** | 0.05 | -0.04 | 0.02 |
| unsmoothed (h0) | -0.27 | -0.18 | 0.05 | -0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | -0.07 | 0.06 | -0.01 | -0.13 | 0.10 | 0.05 | 0.04 | 0.12 | -0.05 | -0.10 | -0.04 | -0.04 | -0.03 | 0.06 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | -0.27 | -1.97% | 1.21% | 9.6% |
| 2 | -0.70 | -0.22 | -1.47% | 0.80% | 6.3% |
| 5 | -0.71 | -0.29 | -1.46% | 0.65% | 5.1% |
| 10 | -0.68 | -0.31 | -1.39% | 0.55% | 4.4% |
| 20 | -0.49 | -0.14 | -0.93% | 0.44% | 3.5% |
| 40 | -0.59 | -0.23 | -0.96% | 0.36% | 2.8% |
| 60 | -0.57 | -0.20 | -0.86% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.19 | -0.19 | -0.16 | -0.22 | -0.24 | -0.17 | -0.18 | -0.19 | -0.17 | -0.22 | -0.22 | -0.23 | -0.28 | -0.33 | -0.34 | -0.27 | -0.22 | -0.28 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | -1.35 | -1.80 | -0.87 | -1.62 | -1.35 | -1.80 |
| 2013 | -0.16 | -0.49 | -0.87 | -1.54 | -2.31 | -0.49 | -0.87 |
| 2014 | -0.65 | 0.52 | 0.09 | 0.40 | -0.33 | 0.52 | 0.09 |
| 2015 | -0.25 | 0.89 | 0.50 | 0.08 | -0.61 | 0.89 | 0.50 |
| 2016 | -0.83 | 0.41 | 0.04 | -0.18 | -0.80 | 0.41 | 0.04 |
| 2017 | -0.73 | -1.31 | -1.65 | -1.10 | -1.86 | -1.31 | -1.65 |
| 2018 | 0.15 | -0.48 | -0.85 | 0.17 | -0.73 | -0.48 | -0.85 |
| 2019 | -0.41 | -0.20 | -0.56 | -0.21 | -0.87 | -0.20 | -0.56 |
| 2020 | 1.46 | -0.23 | -0.49 | -0.12 | -0.48 | -0.23 | -0.49 |
| 2021 | -1.31 | 1.21 | 0.92 | 1.23 | 0.66 | 1.21 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.14

- Top 1% of name-days: -1083% of the gross P&L (32% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.28% against -0.26%).
- Against the market: long side -0.29% a year (Sharpe -0.13), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 122%. Raw: long 6.06%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -150% | 0.39% | 0.33 | 0.25 |
| mid | 167% | -0.43% | -0.36 | 0.29 |
| high | 84% | -0.22% | -0.19 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRED@2004-01-02 | FRED | -0.107% | 41.0% | 1446 |
| VPHM@2004-01-02 |  | 0.095% | -36.5% | 515 |
| CSGP@2004-01-02 | CSGP | 0.084% | -32.3% | 2304 |
| IMAX@2004-01-02 | IMAX | -0.084% | 32.1% | 2304 |
| PE@2014-05-23 | PE | -0.082% | 31.4% | 1343 |
| EXTR@2004-01-02 | EXTR | 0.079% | -30.4% | 876 |
| BAS@2005-12-09 | BAS | -0.077% | 29.6% | 1374 |
| JBSS@2004-01-02 | JBSS | 0.076% | -29.0% | 1121 |
| CD@2004-01-02 | CAR | -0.070% | 27.0% | 2304 |
| CUBI@2013-05-16 | CUBI | 0.070% | -26.8% | 1267 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-07 | CBM@2004-01-02 | CBM | 0.01490 | 47.1% | 0.7024% | -27.0% |  |
| 2016-11-10 | CAG@2004-01-02 | CAG | 0.01969 | -28.3% | -0.5574% | 21.4% |  |
| 2015-08-26 | CAM@2004-01-02 | CAM | 0.01337 | 41.1% | 0.5498% | -21.1% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.02176 | 25.1% | 0.5470% | -21.0% |  |
| 2013-09-13 | VPHM@2004-01-02 | VPHM | 0.01817 | 28.4% | 0.5164% | -19.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00801 | 60.8% | 0.4870% | -18.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00739 | 65.2% | 0.4819% | -18.5% |  |
| 2017-12-06 | OSIS@2004-01-02 | OSIS | 0.01617 | -29.2% | -0.4721% | 18.1% |  |
| 2013-11-11 | VPHM@2004-01-02 | VPHM | 0.01740 | 25.5% | 0.4435% | -17.1% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.01242 | -35.2% | -0.4378% | 16.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: -736% of the gross P&L (39% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.52% against -0.57%).
- Against the market: long side -0.53% a year (Sharpe -0.22), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 99%. Raw: long 6.01%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | 0.14% | 0.11 | 0.22 |
| mid | 102% | -0.58% | -0.43 | 0.24 |
| high | 23% | -0.13% | -0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KEY@2004-01-02 | KEY | -0.102% | 18.0% | 1959 |
| GPRE@2006-03-15 | GPRE | -0.102% | 17.9% | 1597 |
| VPHM@2004-01-02 |  | 0.097% | -17.1% | 401 |
| PXD@2004-01-02 | PXD | -0.088% | 15.4% | 1959 |
| VRNT@2004-01-02 | VRNT | -0.085% | 15.0% | 1959 |
| EXTR@2004-01-02 | EXTR | 0.084% | -14.8% | 774 |
| GTT@2013-06-17 | GTT | -0.083% | 14.6% | 710 |
| BAS@2005-12-09 | BAS | -0.080% | 14.2% | 1210 |
| FRED@2004-01-02 | FRED | -0.076% | 13.5% | 1275 |
| RGEN@2004-01-02 | RGEN | -0.076% | 13.4% | 1476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-07 | CBM@2004-01-02 | CBM | 0.01624 | 47.1% | 0.7653% | -13.5% |  |
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.01650 | -36.9% | -0.6091% | 10.7% |  |
| 2013-09-13 | VPHM@2004-01-02 | VPHM | 0.02034 | 28.4% | 0.5781% | -10.2% |  |
| 2019-06-03 | MLAB@2004-01-02 | MLAB | 0.02145 | -25.7% | -0.5517% | 9.7% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.02176 | 25.1% | 0.5470% | -9.7% |  |
| 2017-12-06 | OSIS@2004-01-02 | OSIS | 0.01864 | -29.2% | -0.5443% | 9.6% |  |
| 2016-11-10 | CAG@2004-01-02 | CAG | 0.01903 | -28.3% | -0.5386% | 9.5% |  |
| 2014-05-13 | DXPE@2004-01-02 | DXPE | 0.01254 | -39.3% | -0.4925% | 8.7% |  |
| 2016-06-29 | PVTB@2004-01-02 | PVTB | 0.01989 | 23.3% | 0.4627% | -8.2% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.01355 | 32.8% | 0.4447% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.11 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **73,915**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
