# r2_fc8_profit_trend__t12

t statistic of the 12-quarter seasonal slope of gross profit / assets[1] (7 degrees of freedom).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 16% / 26% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.21 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | 0.18 |
| residual Sharpe after momentum and reversal | 0.30 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.23 |
| rank IC x 100 | 0.27 | 0.25 |
| IC t-stat | 2.49 | 2.16 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.55 |
| Sharpe, gross, best-net half-life | 0.44 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.30** | 0.14 | 0.04 | 0.08 |
| unsmoothed (h0) | 0.45 | 0.30 | 0.14 | 0.04 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.01 | 0.06 | 0.02 | 0.00 | 0.04 | 0.22 | -0.09 | 0.24 | -0.03 | -0.04 | -0.09 | -0.08 | -0.09 | 0.17 | 0.10 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.45 | 0.33% | 0.44% | 3.5% |
| 2 | 0.17 | 0.45 | 0.39% | 0.37% | 2.9% |
| 5 | 0.16 | 0.43 | 0.35% | 0.35% | 2.8% |
| 10 | 0.13 | 0.40 | 0.29% | 0.34% | 2.7% |
| 20 | 0.14 | 0.41 | 0.30% | 0.33% | 2.6% |
| 40 | 0.16 | 0.43 | 0.33% | 0.33% | 2.6% |
| 60 | 0.18 | 0.44 | 0.37% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.27 | 0.28 | 0.28 | 0.28 | 0.28 | 0.29 | 0.29 | 0.28 | 0.27 | 0.30 | 0.28 | 0.28 | 0.27 | 0.29 | 0.27 | 0.29 | 0.27 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.52 | 0.24 | 0.52 | 0.24 | 0.30 | 0.06 |
| 2013 | 0.26 | 0.38 | -0.01 | 0.38 | -0.01 | 0.28 | -0.04 |
| 2014 | 0.74 | 2.84 | 2.37 | 2.84 | 2.37 | 2.30 | 1.90 |
| 2015 | 1.07 | 1.97 | 1.62 | 1.97 | 1.62 | 2.52 | 2.21 |
| 2016 | -0.10 | -0.78 | -1.10 | -0.78 | -1.10 | -0.63 | -0.92 |
| 2017 | 0.43 | 0.45 | 0.13 | 0.45 | 0.13 | 0.51 | 0.22 |
| 2018 | 0.07 | 0.28 | -0.09 | 0.28 | -0.09 | 0.44 | 0.13 |
| 2019 | 0.04 | 0.11 | -0.34 | 0.11 | -0.34 | 0.79 | 0.41 |
| 2020 | -0.51 | -1.64 | -1.95 | -1.64 | -1.95 | -1.42 | -1.71 |
| 2021 | 0.55 | 1.98 | 1.66 | 1.98 | 1.66 | 1.26 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 12% of the gross P&L (16% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.06% against 1.01%).
- Against the market: long side 1.10% a year (Sharpe 0.52), short side -0.08% (Sharpe -0.04; positive = its names lagged the market); long share 108%. Raw: long 8.97%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.03% | -0.04 | 0.27 |
| mid | 34% | 0.35% | 0.29 | 0.29 |
| high | 69% | 0.70% | 0.43 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPS@2004-01-02 | GPS | -0.359% | -35.5% | 2517 |
| TGT@2004-01-02 | TGT | 0.242% | 23.9% | 1602 |
| JCP@2004-01-02 | JCP | 0.218% | 21.6% | 1385 |
| VFC@2004-01-02 | VFC | 0.199% | 19.6% | 2517 |
| BBY@2004-01-02 | BBY | 0.198% | 19.6% | 1871 |
| SHW@2004-01-02 | SHW | -0.193% | -19.0% | 2517 |
| JNY@2004-01-02 |  | -0.165% | -16.3% | 585 |
| NFLX@2004-01-02 | NFLX | -0.156% | -15.4% | 1395 |
| LTD@2004-01-02 |  | 0.153% | 15.1% | 2433 |
| FD@2004-01-02 | M | 0.127% | 12.6% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.05530 | -19.7% | 1.0905% | 10.8% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | -0.07588 | 10.6% | -0.8075% | -8.0% |  |
| 2012-02-03 | JNY@2004-01-02 | JNY | -0.08295 | 8.5% | -0.7058% | -7.0% |  |
| 2012-04-23 | WMT@2004-01-02 | WMT | -0.14871 | -4.7% | 0.6930% | 6.9% |  |
| 2012-03-29 | BBY@2004-01-02 | BBY | -0.09872 | -6.9% | 0.6860% | 6.8% |  |
| 2012-02-21 | WMT@2004-01-02 | WMT | -0.17326 | -3.9% | 0.6683% | 6.6% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.03334 | 18.8% | -0.6264% | -6.2% |  |
| 2012-02-08 | JNY@2004-01-02 | JNY | -0.09368 | 6.6% | -0.6187% | -6.1% |  |
| 2012-04-25 | JNY@2004-01-02 | JNY | -0.07098 | -8.1% | 0.5741% | 5.7% |  |
| 2012-03-30 | JNY@2004-01-02 | JNY | -0.06742 | 8.2% | -0.5517% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.45 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **38,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
