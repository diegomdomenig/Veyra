# r2_nw3_bad_news_drift_asymmetry__neg

Negative leg only (catalogue variant b, lambda 0): z[k] of negative HARD non-earnings days with z <= -1 held 10 sessions, against every other name at 0 (a short of the bad-news names).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -123% / 34% / -0% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0043 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.68 |
| residual Sharpe after momentum and reversal | 0.80 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.68 |
| rank IC x 100 | 0.04 | -0.05 |
| IC t-stat | 0.26 | -0.35 |
| P&L t-stat, gross, unsmoothed | 2.02 | 2.29 |
| Sharpe, gross, best-net half-life | 0.27 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.80** | 0.03 | -0.17 | 0.06 |
| unsmoothed (h0) | 0.60 | 0.80 | 0.03 | -0.17 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | -0.03 | 0.25 | -0.29 | -0.11 | 0.37 | 0.03 | 0.16 | 0.08 | -0.14 | -0.11 | -0.01 | -0.06 | 0.07 | 0.27 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.60 | -1.65% | 2.89% | 22.9% |
| 2 | -0.46 | 0.51 | -1.02% | 1.91% | 15.2% |
| 5 | -0.52 | 0.33 | -1.02% | 1.42% | 11.2% |
| 10 | -0.44 | 0.27 | -0.79% | 1.02% | 8.1% |
| 20 | -0.30 | 0.27 | -0.51% | 0.71% | 5.6% |
| 40 | -0.17 | 0.30 | -0.27% | 0.52% | 4.1% |
| 60 | -0.15 | 0.27 | -0.25% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.00 | -0.01 | 0.00 | 0.01 | -0.05 | -0.05 | 0.01 | 0.08 | 0.10 | 0.15 | 0.14 | 0.27 | 0.23 | 0.31 | 0.30 | 0.37 | 0.37 | 0.32 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.20 | -1.53 | -0.20 | -1.53 | -0.60 | -1.09 |
| 2013 | -0.16 | 0.91 | -0.77 | 0.91 | -0.77 | -1.92 | -2.51 |
| 2014 | 0.84 | -0.23 | -2.01 | -0.23 | -2.01 | 0.48 | -0.10 |
| 2015 | 0.72 | 1.21 | -0.20 | 1.21 | -0.20 | 0.37 | -0.11 |
| 2016 | -1.47 | -0.63 | -1.93 | -0.63 | -1.93 | -0.81 | -1.23 |
| 2017 | 0.58 | 0.86 | -0.50 | 0.86 | -0.50 | 2.39 | 1.95 |
| 2018 | 0.29 | 1.15 | -0.17 | 1.15 | -0.17 | 1.13 | 0.69 |
| 2019 | 0.35 | -0.64 | -1.82 | -0.64 | -1.82 | 0.87 | 0.40 |
| 2020 | 0.11 | 1.82 | 0.92 | 1.82 | 0.92 | 0.42 | 0.10 |
| 2021 | -0.92 | 1.17 | 0.00 | 1.17 | 0.00 | -0.01 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -123% of the gross P&L (34% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.45% against 1.49%).
- Against the market: long side -0.41% a year (Sharpe -0.27), short side 1.88% (Sharpe 0.65; positive = its names lagged the market); long share -28%. Raw: long 6.93%, short -5.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.22 |
| mid | 69% | 1.02% | 0.66 | 0.29 |
| high | 31% | 0.46% | 0.28 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.150% | -10.1% | 510 |
| NKTR@2004-01-02 | NKTR | 0.132% | 8.9% | 2497 |
| ALNY@2004-05-28 | ALNY | -0.113% | -7.6% | 2497 |
| VRX@2004-01-02 | BHC | 0.109% | 7.3% | 2497 |
| GME@2004-01-02 | GME | 0.098% | 6.6% | 2282 |
| CCXI@2012-02-08 | CCXI | 0.098% | 6.6% | 471 |
| GES@2004-01-02 | GES | -0.093% | -6.3% | 2497 |
| AAPL@2004-01-02 | AAPL | -0.088% | -5.9% | 2497 |
| PTCT@2013-06-20 | PTCT | 0.079% | 5.3% | 1806 |
| CBI@2004-01-02 |  | -0.078% | -5.2% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01166 | -62.3% | 0.7266% | 4.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00573 | 124.5% | -0.7130% | -4.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00873 | 77.5% | -0.6767% | -4.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01037 | -61.9% | 0.6424% | 4.3% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01033 | 57.0% | -0.5886% | -4.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00783 | 73.9% | -0.5784% | -3.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00626 | 87.0% | -0.5450% | -3.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00719 | 74.6% | -0.5361% | -3.6% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00884 | -59.5% | 0.5259% | 3.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00574 | 83.9% | -0.4820% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.11 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **33,126**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
