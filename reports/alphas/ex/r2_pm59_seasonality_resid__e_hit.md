# r2_pm59_seasonality_resid__e_hit

Hit rate of the catalogue residual e over years 1-3 (at least 2).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -112% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.54 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.21 |
| residual Sharpe after momentum and reversal | 0.26 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.28 |
| rank IC x 100 | 0.27 | 0.39 |
| IC t-stat | 3.64 | 4.18 |
| P&L t-stat, gross, unsmoothed | 1.17 | 0.64 |
| Sharpe, gross, best-net half-life | 0.16 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.26** | 0.10 | 0.01 | 0.09 |
| unsmoothed (h0) | 0.37 | 0.26 | 0.10 | 0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.11 | 0.07 | -0.01 | -0.03 | 0.45 | -0.05 | 0.69 | -0.02 | -0.39 | -0.42 | -0.26 | -0.35 | 0.31 | 0.63 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.54 | 0.37 | -5.19% | 5.49% | 43.6% |
| 2 | -1.38 | 0.33 | -2.24% | 2.53% | 20.1% |
| 5 | -0.88 | 0.22 | -1.53% | 1.67% | 13.2% |
| 10 | -0.71 | 0.08 | -1.35% | 1.24% | 9.8% |
| 20 | -0.57 | 0.00 | -1.18% | 0.94% | 7.4% |
| 40 | -0.35 | 0.07 | -0.81% | 0.72% | 5.7% |
| 60 | -0.20 | 0.16 | -0.49% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.23 | 0.23 | 0.16 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.08 | 0.08 | 0.11 | 0.11 | 0.09 | 0.04 | -0.01 | -0.00 | -0.04 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 3.30 | -2.26 | 3.30 | -2.26 | 0.91 | 0.42 |
| 2013 | 0.23 | 1.04 | -4.35 | 1.04 | -4.35 | -1.02 | -1.61 |
| 2014 | 0.31 | 1.26 | -3.52 | 1.26 | -3.52 | 0.64 | 0.11 |
| 2015 | 0.99 | 3.47 | -0.70 | 3.47 | -0.70 | 2.17 | 1.81 |
| 2016 | 0.32 | 0.05 | -3.23 | 0.05 | -3.23 | -1.54 | -1.84 |
| 2017 | 1.05 | 3.14 | -1.51 | 3.14 | -1.51 | -0.51 | -0.99 |
| 2018 | 0.00 | -0.39 | -4.80 | -0.39 | -4.80 | -0.53 | -0.94 |
| 2019 | -0.43 | -2.37 | -6.91 | -2.37 | -6.91 | 0.13 | -0.24 |
| 2020 | -0.16 | -1.37 | -4.25 | -1.37 | -4.25 | 1.71 | 1.41 |
| 2021 | -0.26 | -1.41 | -4.39 | -1.41 | -4.39 | -0.51 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: -112% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.65% against 0.55%).
- Against the market: long side 0.23% a year (Sharpe 0.30), short side 0.31% (Sharpe 0.35; positive = its names lagged the market); long share 43%. Raw: long 8.10%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.24% | 0.29 | 0.34 |
| mid | 51% | 0.28% | 0.34 | 0.33 |
| high | 5% | 0.03% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -12.6% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.032% | -5.9% | 1571 |
| AMC@2013-12-18 | AMC | -0.032% | -5.9% | 1313 |
| SDRL@2010-04-15 | SDRL | 0.030% | 5.5% | 1084 |
| W@2014-10-02 | W | 0.028% | 5.2% | 1325 |
| IMGN@2004-01-02 | IMGN | -0.026% | -4.7% | 1508 |
| AIMT@2015-08-06 |  | 0.026% | 4.7% | 820 |
| DXCM@2005-04-14 | DXCM | 0.026% | 4.7% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.025% | 4.5% | 1649 |
| EXAS@2004-01-02 | EXAS | 0.023% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 230.9% | -0.2431% | -4.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1522% | 2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00123 | 112.4% | -0.1385% | -2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00139 | 98.0% | -0.1362% | -2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00142 | 95.2% | -0.1356% | -2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00107 | 121.7% | 0.1306% | 2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00093 | 134.8% | -0.1256% | -2.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00134 | 92.4% | 0.1237% | 2.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00121 | 101.1% | -0.1227% | -2.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00107 | 106.0% | 0.1129% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.30 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **45,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
