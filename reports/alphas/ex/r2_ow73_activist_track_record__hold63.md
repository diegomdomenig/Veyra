# r2_ow73_activist_track_record__hold63

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; HOLD 63 (d).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.18 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.12 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -134% / 55% / -184% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0443 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.91 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / -0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | -0.13 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.28 | -0.34 |
| residual Sharpe after momentum and reversal | -0.18 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.12 |
| rank IC x 100 | -0.12 | -0.32 |
| IC t-stat | -0.59 | -1.93 |
| P&L t-stat, gross, unsmoothed | -0.91 | -1.10 |
| Sharpe, gross, best-net half-life | -0.14 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.14 | **-0.18** | -0.01 | 0.07 | 0.00 |
| unsmoothed (h0) | -0.28 | -0.33 | -0.01 | 0.12 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.04 | 0.01 | 0.01 | 0.05 | -0.01 | -0.06 | -0.03 | 0.04 | -0.01 | 0.07 | -0.00 | 0.06 | -0.05 | 0.02 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.28 | -3.36% | 1.11% | 8.8% |
| 2 | -0.38 | -0.22 | -2.60% | 0.85% | 6.8% |
| 5 | -0.37 | -0.22 | -2.44% | 0.73% | 5.8% |
| 10 | -0.35 | -0.21 | -2.25% | 0.64% | 5.1% |
| 20 | -0.30 | -0.16 | -1.77% | 0.56% | 4.4% |
| 40 | -0.29 | -0.14 | -1.45% | 0.48% | 3.8% |
| 60 | -0.31 | -0.16 | -1.40% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.09 | -0.12 | -0.17 | -0.26 | -0.20 | -0.14 | -0.15 | -0.14 | -0.15 | -0.18 | -0.16 | -0.17 | -0.18 | -0.18 | -0.20 | -0.29 | -0.27 | -0.27 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.50 | 0.37 | -1.02 | -1.20 | 0.50 | 0.37 |
| 2013 | -0.64 | -1.73 | -1.87 | -0.32 | -0.56 | -1.73 | -1.87 |
| 2014 | 0.19 | 0.32 | 0.13 | -0.00 | -0.25 | 0.32 | 0.13 |
| 2015 | -0.78 | -0.35 | -0.52 | 0.19 | -0.08 | -0.35 | -0.52 |
| 2016 | 0.37 | -0.87 | -1.05 | 0.31 | 0.13 | -0.87 | -1.05 |
| 2017 | -0.29 | -0.01 | -0.14 | -0.21 | -0.41 | -0.01 | -0.14 |
| 2018 | -0.73 | 0.09 | -0.08 | 0.54 | 0.31 | 0.09 | -0.08 |
| 2019 | 0.90 | 0.04 | -0.09 | -0.91 | -1.11 | 0.04 | -0.09 |
| 2020 | -1.01 | 0.22 | 0.10 | -1.44 | -1.56 | 0.22 | 0.10 |
| 2021 | 0.70 | 0.13 | -0.03 | 1.36 | 1.13 | 0.13 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.14

- Top 1% of name-days: -134% of the gross P&L (55% of the absolute contributions); top 10 names: -184%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.61% against -0.73%).
- Against the market: long side -0.26% a year (Sharpe -0.06), short side -0.48% (Sharpe -0.13; positive = its names lagged the market); long share 35%. Raw: long 7.57%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | -0.31% | -0.09 | 0.28 |
| mid | -103% | 0.75% | 0.18 | 0.38 |
| high | 161% | -1.17% | -0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REZI@2018-10-29 | REZI | 0.677% | -93.3% | 103 |
| NFLX@2004-01-02 | NFLX | -0.601% | 82.8% | 2517 |
| EVH@2015-06-05 | EVH | 0.398% | -54.9% | 1300 |
| EHTH@2006-10-13 | EHTH | -0.381% | 52.5% | 1824 |
| WBMD@2005-09-29 |  | 0.329% | -45.3% | 1447 |
| GMS@2016-05-26 | GMS | -0.316% | 43.5% | 1090 |
| GDOT@2010-07-22 | GDOT | 0.311% | -42.8% | 2517 |
| AOL@2009-12-10 |  | 0.310% | -42.6% | 879 |
| SWIR@2004-01-02 | SWIR | 0.309% | -42.6% | 1887 |
| BETR@2015-08-05 |  | 0.299% | -41.2% | 356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.04072 | 71.6% | 2.9145% | -40.2% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.06127 | 42.2% | -2.5872% | 35.7% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.04988 | -45.5% | -2.2689% | 31.3% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.05970 | -37.6% | -2.2446% | 30.9% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.07408 | 26.5% | -1.9620% | 27.1% |  |
| 2020-03-24 | AMHC@2004-01-02 | TVTY | 0.05550 | 32.2% | 1.7857% | -24.6% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.04066 | 43.3% | 1.7613% | -24.3% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.08542 | 20.5% | -1.7551% | 24.2% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.05152 | 33.7% | -1.7359% | 23.9% |  |
| 2020-02-27 | REZI@2018-10-29 | REZI | -0.07753 | 20.6% | -1.5942% | 22.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 9% of the gross P&L (57% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -1.81% against -2.00%).
- Against the market: long side -1.78% a year (Sharpe -0.30), short side -0.22% (Sharpe -0.04; positive = its names lagged the market); long share 89%. Raw: long 6.07%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.22% | -0.05 | 0.28 |
| mid | 70% | -1.39% | -0.24 | 0.37 |
| high | 19% | -0.39% | -0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRZO@2004-01-02 |  | -0.817% | 40.8% | 2013 |
| GCP@2016-02-04 | GCP | -0.540% | 27.0% | 1238 |
| REZI@2018-10-29 | REZI | 0.526% | -26.3% | 103 |
| AMHC@2004-01-02 | TVTY | -0.523% | 26.2% | 2517 |
| PRSP@2018-06-01 |  | -0.494% | 24.7% | 503 |
| NFLX@2004-01-02 | NFLX | -0.485% | 24.3% | 2517 |
| FMI@2013-09-25 |  | -0.475% | 23.7% | 862 |
| OXY@2004-01-02 | OXY | -0.420% | 21.0% | 2517 |
| CLDR@2017-04-28 |  | -0.412% | 20.6% | 883 |
| AOL@2009-12-10 |  | 0.410% | -20.5% | 879 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.09660 | 43.3% | 4.1848% | -21.0% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.13905 | 24.4% | 3.3878% | -17.0% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.12588 | 26.5% | -3.3340% | 16.7% |  |
| 2019-05-23 | CRZO@2004-01-02 | CRZO | 0.32258 | -9.7% | -3.1445% | 15.7% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.06484 | -45.5% | -2.9493% | 14.8% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.08222 | 33.7% | -2.7708% | 13.9% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.05593 | 42.2% | -2.3614% | 11.8% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.06248 | -37.6% | -2.3490% | 11.8% |  |
| 2019-06-05 | CRZO@2004-01-02 | CRZO | 0.31690 | -7.3% | -2.3288% | 11.7% |  |
| 2017-06-16 | WFMI@2004-01-02 | WFM | -0.07462 | 29.1% | -2.1714% | 10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.33 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **64,213**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
