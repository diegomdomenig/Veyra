# r2_nw3_bad_news_drift_asymmetry__ctrl_1530_vsall_sym

[1530] symmetric control in the vs-all book: x = z on both signs (long good-news movers, short bad-news movers), against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 289% / 35% / 32% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.93 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.09 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / 0.49% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.35 |
| residual Sharpe after momentum and reversal | 0.66 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.34 |
| rank IC x 100 | -0.28 | -0.29 |
| IC t-stat | -1.93 | -2.33 |
| P&L t-stat, gross, unsmoothed | 0.98 | 1.14 |
| Sharpe, gross, best-net half-life | 0.02 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.66** | 0.03 | -0.30 | 0.16 |
| unsmoothed (h0) | 0.31 | 0.66 | 0.03 | -0.30 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.28 | -0.05 | 0.11 | -0.05 | -0.05 | 0.40 | 0.12 | 0.17 | 0.18 | -0.16 | -0.18 | -0.11 | -0.11 | 0.14 | 0.26 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 0.31 | -3.11% | 3.74% | 29.7% |
| 2 | -1.01 | 0.14 | -2.45% | 2.55% | 20.2% |
| 5 | -1.08 | -0.07 | -2.32% | 1.91% | 15.2% |
| 10 | -1.04 | -0.20 | -1.98% | 1.35% | 10.8% |
| 20 | -0.85 | -0.17 | -1.46% | 0.91% | 7.2% |
| 40 | -0.57 | -0.03 | -0.93% | 0.64% | 5.1% |
| 60 | -0.46 | 0.02 | -0.77% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.17 | -0.11 | -0.26 | -0.25 | -0.27 | -0.20 | -0.24 | -0.18 | -0.10 | -0.08 | 0.16 | 0.10 | 0.16 | 0.11 | 0.13 | 0.11 | 0.12 | 0.13 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -1.15 | -2.85 | -1.15 | -2.85 | 0.20 | -0.37 |
| 2013 | 0.32 | 0.66 | -1.33 | 0.66 | -1.33 | 0.02 | -0.59 |
| 2014 | -0.46 | -1.92 | -3.78 | -1.92 | -3.78 | 0.05 | -0.50 |
| 2015 | 0.24 | 0.60 | -1.02 | 0.60 | -1.02 | -0.03 | -0.49 |
| 2016 | -1.41 | -1.42 | -2.76 | -1.42 | -2.76 | -2.12 | -2.59 |
| 2017 | -0.44 | 0.94 | -0.77 | 0.94 | -0.77 | 1.81 | 1.27 |
| 2018 | -0.12 | 0.60 | -1.05 | 0.60 | -1.05 | 0.72 | 0.22 |
| 2019 | -0.14 | 0.96 | -0.54 | 0.96 | -0.54 | 0.72 | 0.19 |
| 2020 | 0.11 | 1.26 | 0.40 | 1.26 | 0.40 | -1.14 | -1.53 |
| 2021 | -0.62 | 1.40 | 0.19 | 1.40 | 0.19 | 0.78 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 289% of the gross P&L (35% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.79% against 0.88%).
- Against the market: long side -0.30% a year (Sharpe -0.13), short side 1.19% (Sharpe 0.55; positive = its names lagged the market); long share -34%. Raw: long 7.55%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.69% | 0.47 | 0.24 |
| mid | -17% | -0.15% | -0.09 | 0.30 |
| high | 38% | 0.34% | 0.19 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.164% | 18.6% | 838 |
| AMC@2013-12-18 | AMC | 0.136% | 15.5% | 1491 |
| AVII@2004-01-02 | SRPT | -0.123% | -14.0% | 2328 |
| ARQL@2004-01-02 |  | 0.090% | 10.2% | 169 |
| MNK@2013-07-01 | MNK | 0.087% | 9.9% | 1302 |
| CLVS@2011-11-16 | CLVS | 0.086% | 9.8% | 1913 |
| CODX@2017-07-12 | CODX | -0.083% | -9.4% | 442 |
| PTCT@2013-06-20 | PTCT | -0.082% | -9.3% | 1826 |
| TSLA@2010-06-29 | TSLA | 0.081% | 9.3% | 2517 |
| VVUS@2004-01-02 | VVUS | -0.079% | -9.0% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00793 | 103.9% | 0.8233% | 9.4% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.01153 | 62.5% | 0.7211% | 8.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00541 | 121.7% | 0.6587% | 7.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00468 | 134.8% | 0.6314% | 7.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00554 | 95.2% | 0.5272% | 6.0% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00835 | -62.3% | 0.5200% | 5.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00521 | 99.8% | -0.5199% | -5.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00912 | 57.0% | 0.5198% | 5.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00591 | 87.0% | -0.5141% | -5.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.00735 | 68.1% | 0.5004% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.26 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **34,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
