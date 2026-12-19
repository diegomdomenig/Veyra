# r2_in35_no_sell_into_strength__z0p5

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 0.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere (strength 0.5: the catalogue's 2 leaves no session with 20 live names).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.14 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.06 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2526% / 37% / -247% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.23 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | -0.23 | -0.31 |
| residual Sharpe after momentum and reversal | 0.14 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.20 |
| rank IC x 100 | -0.19 | -0.12 |
| IC t-stat | -0.58 | -0.44 |
| P&L t-stat, gross, unsmoothed | -0.60 | -0.88 |
| Sharpe, gross, best-net half-life | -0.06 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.51 |
| best-net half-life | 10 | 10 |
| style R² | 0.13 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.05 | **0.14** | 0.03 | -0.12 | 0.09 |
| unsmoothed (h0) | -0.23 | 0.03 | 0.02 | -0.15 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.18 | -0.10 | 0.07 | -0.01 | -0.22 | 0.12 | 0.24 | 0.03 | 0.07 | -0.05 | -0.09 | -0.05 | -0.06 | -0.07 | 0.13 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | -0.23 | -2.33% | 1.88% | 14.9% |
| 2 | -0.75 | -0.05 | -1.24% | 1.04% | 8.3% |
| 5 | -0.86 | -0.30 | -1.42% | 0.79% | 6.3% |
| 10 | -0.54 | -0.06 | -0.95% | 0.69% | 5.5% |
| 20 | -0.78 | -0.39 | -1.37% | 0.49% | 3.9% |
| 40 | -0.85 | -0.44 | -1.17% | 0.34% | 2.7% |
| 60 | -1.02 | -0.61 | -1.34% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.10 | -0.23 | -0.30 | 0.21 | 0.13 | 0.26 | 0.18 | 0.16 | -0.03 | 0.03 | -0.30 | -0.24 | -0.33 | -0.22 | -0.11 | -0.27 | -0.25 | -0.37 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | -0.16 | -1.06 | 1.04 | -0.54 | 0.35 | -0.21 |
| 2013 | 1.23 | -0.28 | -1.03 | -0.67 | -2.52 | -0.62 | -1.20 |
| 2014 | 0.78 | 0.89 | -0.08 | 0.30 | -1.37 | 0.32 | -0.26 |
| 2015 | -1.61 | 1.16 | 0.14 | 0.22 | -1.70 | 0.76 | 0.22 |
| 2016 | -0.80 | 0.97 | 0.33 | 1.01 | 0.09 | 0.95 | 0.53 |
| 2017 | -0.27 | -0.59 | -1.40 | 0.44 | -1.23 | -1.07 | -1.65 |
| 2018 | -0.46 | 2.12 | 1.27 | 1.95 | 0.42 | 0.74 | 0.15 |
| 2019 | 0.14 | -2.02 | -2.77 | -1.48 | -2.86 | -0.98 | -1.51 |
| 2020 | 1.06 | -1.21 | -1.52 | -2.31 | -2.76 | -0.41 | -0.63 |
| 2021 | -3.10 | -0.82 | -1.19 | -0.68 | -1.36 | -0.62 | -0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.05

- Top 1% of name-days: -2526% of the gross P&L (37% of the absolute contributions); top 10 names: -247%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.10% against -0.09%).
- Against the market: long side -0.34% a year (Sharpe -0.18), short side 0.28% (Sharpe 0.25; positive = its names lagged the market); long share 593%. Raw: long 2.96%, short -3.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 244% | -0.22% | -0.21 | 0.12 |
| mid | 154% | -0.14% | -0.13 | 0.13 |
| high | -299% | 0.27% | 0.29 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPIC@2016-07-22 | TPIC | -0.104% | 116.5% | 238 |
| CACC@2004-01-02 | CACC | 0.092% | -102.7% | 955 |
| CRMT@2004-01-02 | CRMT | -0.091% | 102.0% | 398 |
| UNS@2004-01-02 |  | 0.086% | -97.0% | 286 |
| FRX@2004-01-02 |  | 0.066% | -74.4% | 274 |
| XNCR@2013-12-03 | XNCR | 0.063% | -70.8% | 401 |
| CMN@2004-01-02 | CMD | 0.057% | -64.4% | 1046 |
| HTZ@2006-11-16 | HTZ | -0.057% | 64.2% | 1010 |
| CXO@2007-08-03 | CXO | 0.054% | -60.3% | 1046 |
| ROLL@2005-08-10 | ROLL | 0.053% | -59.8% | 1076 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.01038 | 81.1% | 0.8415% | -94.6% |  |
| 2013-12-12 | UNS@2004-01-02 | UNS | 0.02350 | 28.6% | 0.6717% | -75.5% |  |
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.01691 | -36.9% | -0.6241% | 70.1% |  |
| 2019-06-03 | MLAB@2004-01-02 | MLAB | 0.02213 | -25.7% | -0.5694% | 64.0% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.01523 | 32.8% | 0.4997% | -56.1% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.02276 | 17.9% | 0.4083% | -45.9% |  |
| 2020-03-12 | GDOT@2010-07-22 | GDOT | 0.01579 | -25.6% | -0.4039% | 45.4% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.01100 | -35.2% | -0.3877% | 43.6% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.01538 | 25.1% | 0.3868% | -43.5% |  |
| 2020-03-10 | PXD@2004-01-02 | PXD | 0.01753 | 20.4% | 0.3582% | -40.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: -634% of the gross P&L (39% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.43% against -0.36%).
- Against the market: long side -0.45% a year (Sharpe -0.23), short side 0.12% (Sharpe 0.10; positive = its names lagged the market); long share 134%. Raw: long 2.76%, short -3.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | -0.42% | -0.41 | 0.09 |
| mid | 28% | -0.10% | -0.10 | 0.10 |
| high | -44% | 0.16% | 0.18 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPIC@2016-07-22 | TPIC | -0.095% | 26.1% | 180 |
| FRED@2004-01-02 | FRED | 0.092% | -25.3% | 579 |
| CMN@2004-01-02 | CMD | 0.087% | -23.9% | 817 |
| HTZ@2006-11-16 | HTZ | -0.083% | 22.8% | 789 |
| CRMT@2004-01-02 | CRMT | -0.082% | 22.5% | 282 |
| MVSN@2004-01-02 | ROVI | 0.072% | -20.0% | 516 |
| XNCR@2013-12-03 | XNCR | 0.065% | -18.0% | 300 |
| HUM@2004-01-02 | HUM | -0.060% | 16.6% | 837 |
| CD@2004-01-02 | CAR | -0.060% | 16.5% | 837 |
| SKYW@2004-01-02 | SKYW | -0.059% | 16.3% | 837 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.01602 | 81.1% | 1.2992% | -35.8% |  |
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.01688 | -36.9% | -0.6232% | 17.2% |  |
| 2019-06-03 | MLAB@2004-01-02 | MLAB | 0.02155 | -25.7% | -0.5544% | 15.3% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.01391 | 32.8% | 0.4564% | -12.6% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.01538 | 25.1% | 0.3868% | -10.7% |  |
| 2020-03-12 | GDOT@2010-07-22 | GDOT | 0.01487 | -25.6% | -0.3804% | 10.5% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | 0.01051 | 35.3% | 0.3708% | -10.2% |  |
| 2020-03-10 | PXD@2004-01-02 | PXD | 0.01810 | 20.4% | 0.3698% | -10.2% |  |
| 2021-12-08 | CORT@2004-04-14 | CORT | 0.02078 | -16.9% | -0.3513% | 9.7% |  |
| 2020-06-11 | SKYW@2004-01-02 | SKYW | 0.01975 | -17.6% | -0.3473% | 9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.01 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **73,439**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
