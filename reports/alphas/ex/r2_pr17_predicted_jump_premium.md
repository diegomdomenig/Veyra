# r2_pr17_predicted_jump_premium

P (quarters 1-4 with a past event 91q days back, window -9..+3) if >= 0.5, else 0.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 263% / 31% / 42% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.28 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.37 |
| residual Sharpe after momentum and reversal | 0.49 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.31 |
| rank IC x 100 | 0.21 | 0.01 |
| IC t-stat | 1.31 | 0.05 |
| P&L t-stat, gross, unsmoothed | 1.45 | 1.13 |
| Sharpe, gross, best-net half-life | -0.11 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.49** | 0.02 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.46 | 0.49 | 0.02 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | -0.13 | 0.10 | -0.05 | 0.07 | -0.04 | -0.03 | -0.09 | 0.11 | 0.03 | 0.02 | 0.18 | 0.09 | -0.06 | 0.09 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | 0.46 | -3.35% | 4.29% | 34.1% |
| 2 | -1.06 | 0.18 | -2.47% | 2.64% | 20.9% |
| 5 | -1.12 | -0.03 | -2.13% | 1.83% | 14.5% |
| 10 | -1.21 | -0.21 | -1.87% | 1.29% | 10.2% |
| 20 | -1.10 | -0.23 | -1.44% | 0.89% | 7.1% |
| 40 | -0.85 | -0.15 | -1.05% | 0.62% | 4.9% |
| 60 | -0.72 | -0.11 | -0.91% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.15 | 0.11 | 0.08 | 0.13 | 0.02 | -0.05 | -0.14 | -0.14 | -0.08 | -0.01 | -0.12 | 0.00 | 0.03 | 0.03 | 0.10 | 0.04 | 0.05 | 0.06 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 1.05 | -0.93 | 1.05 | -0.93 | -0.37 | -0.99 |
| 2013 | 0.12 | 0.81 | -1.43 | 0.81 | -1.43 | -0.13 | -0.84 |
| 2014 | 0.67 | 2.67 | 0.25 | 2.67 | 0.25 | 0.37 | -0.30 |
| 2015 | 1.03 | 1.15 | -0.81 | 1.15 | -0.81 | 0.92 | 0.34 |
| 2016 | 0.28 | 1.78 | 0.05 | 1.78 | 0.05 | 1.24 | 0.62 |
| 2017 | 0.12 | 0.03 | -1.86 | 0.03 | -1.86 | -0.25 | -0.97 |
| 2018 | -0.70 | 0.09 | -1.95 | 0.09 | -1.95 | -1.45 | -2.17 |
| 2019 | 0.29 | 0.13 | -1.67 | 0.13 | -1.67 | -0.73 | -1.48 |
| 2020 | -0.47 | 0.75 | -0.51 | 0.75 | -0.51 | -1.06 | -1.57 |
| 2021 | 0.30 | -2.18 | -3.54 | -2.18 | -3.54 | 0.31 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 263% of the gross P&L (31% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.06% against 1.20%).
- Against the market: long side 0.82% a year (Sharpe 0.28), short side 0.40% (Sharpe 0.28; positive = its names lagged the market); long share 67%. Raw: long 8.67%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.13% | -0.07 | 0.31 |
| mid | 63% | 0.75% | 0.46 | 0.33 |
| high | 48% | 0.58% | 0.37 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.146% | 12.2% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.136% | 11.4% | 405 |
| ATU@2004-01-02 | EPAC | -0.131% | -10.9% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.130% | 10.8% | 379 |
| FSLR@2006-11-17 | FSLR | 0.125% | 10.5% | 2517 |
| WVE@2015-11-11 | WVE | 0.119% | 10.0% | 449 |
| RAD@2004-01-02 | RAD | -0.114% | -9.5% | 1305 |
| PLAY@2014-10-10 | PLAY | -0.096% | -8.1% | 1391 |
| SGH@2017-05-24 | SGH | 0.092% | 7.7% | 720 |
| STZ@2004-01-02 | STZ | 0.091% | 7.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00868 | 121.7% | 1.0561% | 8.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00785 | 124.5% | 0.9769% | 8.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01599 | 58.7% | 0.9377% | 7.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00944 | 84.4% | 0.7961% | 6.7% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01084 | -69.2% | -0.7497% | -6.3% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.01136 | -58.3% | -0.6622% | -5.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01158 | 52.7% | 0.6100% | 5.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00751 | 72.9% | 0.5472% | 4.6% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.01346 | 40.7% | 0.5471% | 4.6% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.01031 | 52.8% | 0.5444% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.15 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **6,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
