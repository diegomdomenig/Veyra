# r2_fs90_fourteen_week_quarter__h21

As the main score, held 21 more sessions from the release.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.60 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.58 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 58% / 15% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0036 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 2.18% |
| daily turnover | 8.2% |
| cost-model cost a year | 4.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.26% / 1.20% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.61 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.42 | 0.43 |
| residual Sharpe after momentum and reversal | 0.60 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.63 |
| rank IC x 100 | -0.10 | -0.12 |
| IC t-stat | -0.46 | -0.84 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.51 |
| Sharpe, gross, best-net half-life | 0.53 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.47 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.55 | **0.60** | -0.05 | -0.10 | 0.00 |
| unsmoothed (h0) | 0.42 | 0.46 | -0.06 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.02 | -0.01 | 0.04 | -0.02 | 0.00 | -0.02 | 0.08 | 0.01 | -0.01 | 0.03 | -0.01 | 0.00 | -0.00 | -0.05 | 0.02 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.42 | 1.10% | 1.88% | 14.9% |
| 2 | 0.33 | 0.55 | 2.32% | 1.35% | 10.7% |
| 5 | 0.34 | 0.53 | 2.18% | 1.03% | 8.2% |
| 10 | 0.02 | 0.20 | 0.14% | 0.81% | 6.4% |
| 20 | -0.28 | -0.09 | -1.27% | 0.62% | 4.9% |
| 40 | -0.61 | -0.42 | -2.34% | 0.47% | 3.7% |
| 60 | -0.70 | -0.52 | -2.52% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.14 | -0.27 | -0.33 | -0.37 | -0.22 | -0.20 | -0.22 | -0.24 | -0.14 | -0.27 | -0.20 | -0.22 | -0.32 | -0.26 | -0.17 | -0.17 | -0.28 | -0.32 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.60 | 2.03 | 1.68 | 2.13 | 1.67 | 1.68 | 1.39 |
| 2013 | -0.27 | 0.68 | 0.41 | 0.43 | 0.06 | 0.99 | 0.75 |
| 2014 | -0.28 | -1.06 | -1.25 | -0.99 | -1.17 | -1.15 | -1.34 |
| 2015 | 0.15 | 1.68 | 1.43 | 1.69 | 1.39 | 1.75 | 1.54 |
| 2016 | -0.40 | 0.42 | 0.13 | 0.20 | -0.18 | 0.38 | 0.13 |
| 2017 | 0.61 | 0.97 | 0.67 | 0.62 | 0.23 | 1.08 | 0.81 |
| 2018 | 0.50 | 0.96 | 0.85 | 0.73 | 0.58 | 0.96 | 0.86 |
| 2019 | -0.37 | -1.06 | -1.34 | -1.05 | -1.41 | -0.99 | -1.24 |
| 2020 | 0.46 | 1.27 | 1.09 | 1.28 | 1.07 | 0.94 | 0.78 |
| 2021 | -0.72 | -0.48 | -0.75 | -0.40 | -0.75 | -0.48 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.55

- Top 1% of name-days: 83% of the gross P&L (58% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 3.97% against 3.90%).
- Against the market: long side 2.80% a year (Sharpe 0.55), short side 1.12% (Sharpe 0.18; positive = its names lagged the market); long share 71%. Raw: long 10.42%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.69% | 0.35 | 0.29 |
| mid | -2% | -0.10% | -0.02 | 0.29 |
| high | 59% | 2.31% | 0.58 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -0.589% | -15.1% | 767 |
| LIZ@2004-01-02 |  | 0.479% | 12.3% | 1396 |
| RI@2004-01-02 | RT | 0.454% | 11.6% | 1081 |
| SVU@2004-01-02 |  | -0.442% | -11.3% | 1148 |
| NCLH@2013-01-18 | NCLH | -0.434% | -11.1% | 1867 |
| DENN@2005-05-10 | DENN | 0.388% | 9.9% | 1615 |
| DBRN@2004-01-02 | ASNA | -0.381% | -9.8% | 1250 |
| SONO@2018-08-02 | SONO | 0.366% | 9.4% | 580 |
| RECN@2004-01-02 | RGP | 0.365% | 9.3% | 2173 |
| CAG@2004-01-02 | CAG | 0.360% | 9.2% | 2363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26501 | 25.7% | 6.8082% | 17.5% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.12793 | 47.2% | -6.0401% | -15.5% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.06097 | -60.6% | 3.6936% | 9.5% |  |
| 2018-10-08 | SGH@2017-05-24 | SGH | 0.26256 | -10.1% | -2.6448% | -6.8% |  |
| 2013-07-25 | RI@2004-01-02 | RT | -0.18954 | -13.7% | 2.5884% | 6.6% |  |
| 2018-10-09 | SGH@2017-05-24 | SGH | 0.29460 | -8.1% | -2.3791% | -6.1% |  |
| 2020-05-14 | LRCX@2004-01-02 | LRCX | -0.27281 | 8.4% | -2.2875% | -5.9% |  |
| 2014-07-18 | RECN@2004-01-02 | RECN | 0.14716 | 15.3% | 2.2537% | 5.8% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | -0.10958 | -20.3% | 2.2213% | 5.7% |  |
| 2015-05-07 | LIZ@2004-01-02 | KATE | -0.20746 | -10.4% | 2.1664% | 5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 64% of the gross P&L (59% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 3.35% against 3.20%).
- Against the market: long side 2.26% a year (Sharpe 0.43), short side 0.97% (Sharpe 0.14; positive = its names lagged the market); long share 70%. Raw: long 9.62%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.36% | 0.25 | 0.29 |
| mid | -4% | -0.14% | -0.03 | 0.29 |
| high | 62% | 1.99% | 0.48 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -0.915% | -28.6% | 759 |
| KORS@2011-12-15 | CPRI | 0.537% | 16.8% | 2107 |
| SVU@2004-01-02 |  | -0.530% | -16.5% | 1136 |
| DBRN@2004-01-02 | ASNA | -0.461% | -14.4% | 1242 |
| SONO@2018-08-02 | SONO | 0.461% | 14.4% | 572 |
| LIZ@2004-01-02 |  | 0.452% | 14.1% | 1388 |
| RI@2004-01-02 | RT | 0.450% | 14.1% | 1073 |
| NCLH@2013-01-18 | NCLH | -0.426% | -13.3% | 1846 |
| NTAP@2004-01-02 | NTAP | -0.389% | -12.1% | 2338 |
| DENN@2005-05-10 | DENN | 0.376% | 11.7% | 1598 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.19246 | 47.2% | -9.0868% | -28.4% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 21.3% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.06385 | -60.6% | 3.8679% | 12.1% |  |
| 2018-10-08 | SGH@2017-05-24 | SGH | 0.26312 | -10.1% | -2.6504% | -8.3% |  |
| 2013-07-25 | RI@2004-01-02 | RT | -0.18083 | -13.7% | 2.4695% | 7.7% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | -0.27812 | -8.8% | 2.4545% | 7.7% |  |
| 2018-10-09 | SGH@2017-05-24 | SGH | 0.29503 | -8.1% | -2.3825% | -7.4% |  |
| 2020-05-14 | LRCX@2004-01-02 | LRCX | -0.27593 | 8.4% | -2.3136% | -7.2% |  |
| 2014-07-18 | RECN@2004-01-02 | RECN | 0.14753 | 15.3% | 2.2593% | 7.1% |  |
| 2015-05-07 | LIZ@2004-01-02 | KATE | -0.21226 | -10.4% | 2.2165% | 6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.39 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **61,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
