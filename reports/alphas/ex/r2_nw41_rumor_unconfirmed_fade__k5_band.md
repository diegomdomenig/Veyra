# r2_nw41_rumor_unconfirmed_fade__k5_band

Post-hoc: band 2-10% and start at row k+5, 15 rows.

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -70% / 41% / -35% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0072 / -1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.60% / 1.95% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.75 |
| residual Sharpe after momentum and reversal | 0.74 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.85 |
| rank IC x 100 | -0.04 | -0.15 |
| IC t-stat | -0.20 | -0.98 |
| P&L t-stat, gross, unsmoothed | 2.35 | 2.45 |
| Sharpe, gross, best-net half-life | 0.50 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.27 |
| best-net half-life | 10 | 10 |
| style R² | 0.07 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.74** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.73 | 0.74 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.12 | -0.04 | 0.05 | -0.10 | -0.15 | -0.01 | -0.06 | 0.00 | 0.01 | 0.06 | 0.07 | 0.08 | 0.00 | -0.02 | 0.07 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.73 | 0.15% | 2.15% | 17.0% |
| 2 | 0.07 | 0.57 | 0.24% | 1.38% | 10.9% |
| 5 | 0.09 | 0.54 | 0.28% | 1.05% | 8.4% |
| 10 | 0.11 | 0.50 | 0.29% | 0.80% | 6.3% |
| 20 | 0.04 | 0.38 | 0.10% | 0.58% | 4.6% |
| 40 | -0.17 | 0.13 | -0.39% | 0.44% | 3.5% |
| 60 | -0.34 | -0.06 | -0.77% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.06 | -0.06 | -0.10 | -0.11 | -0.12 | -0.09 | -0.07 | -0.02 | -0.03 | -0.06 | -0.01 | -0.01 | -0.03 | -0.04 | -0.07 | -0.06 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.73 | 1.85 | 1.22 | 1.85 | 1.22 | 0.97 | 0.63 |
| 2013 | -0.16 | 0.68 | 0.17 | 0.68 | 0.17 | -0.53 | -0.88 |
| 2014 | 0.27 | 1.69 | 0.93 | 1.69 | 0.93 | 1.16 | 0.75 |
| 2015 | 0.14 | 0.44 | -0.35 | 0.44 | -0.35 | 1.90 | 1.41 |
| 2016 | -0.94 | 1.58 | 0.73 | 1.58 | 0.73 | 1.40 | 0.96 |
| 2017 | 0.82 | 1.49 | 0.58 | 1.49 | 0.58 | 2.36 | 1.87 |
| 2018 | 0.58 | -1.79 | -2.62 | -1.79 | -2.62 | -1.07 | -1.53 |
| 2019 | 0.44 | 1.59 | 0.78 | 1.59 | 0.78 | 1.18 | 0.70 |
| 2020 | 0.08 | -0.79 | -1.36 | -0.79 | -1.36 | -1.53 | -1.86 |
| 2021 | -0.89 | 0.84 | 0.27 | 0.84 | 0.27 | 0.43 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -70% of the gross P&L (41% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.80% against 2.54%).
- Against the market: long side -0.54% a year (Sharpe -0.31), short side 3.09% (Sharpe 0.80; positive = its names lagged the market); long share -21%. Raw: long 7.29%, short -4.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -51% | -1.29% | -0.73 | 0.18 |
| mid | 47% | 1.19% | 0.60 | 0.25 |
| high | 104% | 2.64% | 0.91 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.483% | -19.0% | 2515 |
| LEAP@2005-06-29 |  | -0.407% | -16.0% | 564 |
| AAPL@2004-01-02 | AAPL | -0.242% | -9.5% | 2515 |
| SOLR@2008-07-24 |  | 0.218% | 8.6% | 506 |
| NFLX@2004-01-02 | NFLX | -0.213% | -8.4% | 2515 |
| RIMM@2004-01-02 | BB | 0.197% | 7.7% | 2305 |
| TDSC@2004-01-02 | DDD | 0.172% | 6.8% | 2432 |
| BBY@2004-01-02 | BBY | 0.170% | 6.7% | 2515 |
| SNAP@2017-03-02 | SNAP | -0.160% | -6.3% | 965 |
| FB@2012-05-18 | FB | -0.151% | -5.9% | 2160 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02991 | 112.4% | -3.3621% | -13.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01520 | 95.2% | -1.4471% | -5.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01164 | 87.7% | -1.0211% | -4.0% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.01957 | -47.5% | 0.9286% | 3.7% |  |
| 2015-01-14 | RIMM@2004-01-02 | BBRY | -0.02901 | 29.7% | -0.8619% | -3.4% |  |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | -0.03818 | 22.3% | -0.8525% | -3.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.02024 | -41.2% | 0.8339% | 3.3% |  |
| 2021-05-07 | MTW@2004-01-02 | MTW | -0.06379 | 12.4% | -0.7888% | -3.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00969 | 76.6% | -0.7423% | -2.9% |  |
| 2021-05-27 | AMC@2013-12-18 | AMC | -0.02057 | 35.6% | -0.7319% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.38 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **79,949**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
