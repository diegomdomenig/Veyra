# r2_an34_pt_against_price__up_h63

As up (raise-after-fall leg, ungated z), DECAY 63.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.89 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 275% / 37% / 27% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0033 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.79 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.45% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 0.35% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.78 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.77 |
| residual Sharpe after momentum and reversal | 0.89 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.82 |
| rank IC x 100 | 0.21 | 0.01 |
| IC t-stat | 0.85 | 0.08 |
| P&L t-stat, gross, unsmoothed | 2.79 | 2.42 |
| Sharpe, gross, best-net half-life | 0.87 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.60 |
| best-net half-life | 2 | 5 |
| style R² | 0.06 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.89** | 0.05 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.87 | 0.88 | 0.05 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.16 | 0.05 | 0.03 | 0.02 | 0.02 | 0.06 | 0.00 | 0.06 | 0.01 | -0.10 | -0.11 | -0.09 | -0.10 | 0.11 | 0.06 | 0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.60 | 0.87 | 1.37% | 0.49% | 3.9% |
| 2 | 0.64 | 0.87 | 1.45% | 0.40% | 3.2% |
| 5 | 0.61 | 0.82 | 1.41% | 0.35% | 2.8% |
| 10 | 0.52 | 0.73 | 1.19% | 0.33% | 2.6% |
| 20 | 0.52 | 0.72 | 1.13% | 0.29% | 2.3% |
| 40 | 0.37 | 0.57 | 0.83% | 0.28% | 2.2% |
| 60 | 0.38 | 0.59 | 0.87% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.25 | 0.22 | 0.25 | 0.27 | 0.22 | 0.20 | 0.17 | 0.15 | 0.12 | 0.12 | 0.17 | 0.21 | 0.20 | 0.19 | 0.25 | 0.23 | 0.19 | 0.20 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.67 | 0.64 | 0.47 | 0.83 | 0.64 | 0.64 | 0.47 |
| 2013 | 0.35 | 0.43 | 0.08 | 0.44 | 0.04 | 0.43 | 0.08 |
| 2014 | 0.58 | 1.36 | 1.06 | 1.65 | 1.29 | 1.36 | 1.06 |
| 2015 | 1.41 | 2.53 | 2.29 | 2.40 | 2.12 | 2.53 | 2.29 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.34 | 2.21 | 2.03 | 2.10 | 1.88 | 2.21 | 2.03 |
| 2019 | -0.42 | -1.20 | -1.46 | -1.21 | -1.52 | -1.20 | -1.46 |
| 2020 | -0.30 | 1.73 | 1.47 | 1.73 | 1.42 | 1.73 | 1.47 |
| 2021 | 0.91 | 1.92 | 1.58 | 1.82 | 1.43 | 1.92 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 275% of the gross P&L (37% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.08% against 1.99%).
- Against the market: long side 1.63% a year (Sharpe 0.62), short side 0.35% (Sharpe 0.24; positive = its names lagged the market); long share 82%. Raw: long 7.26%, short -5.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.27% | 0.19 | 0.12 |
| mid | 32% | 0.64% | 0.42 | 0.18 |
| high | 54% | 1.08% | 0.65 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.230% | 11.6% | 1248 |
| AVII@2004-01-02 | SRPT | -0.118% | -5.9% | 1346 |
| TSLA@2010-06-29 | TSLA | 0.116% | 5.8% | 1398 |
| WTW@2004-01-02 | WW | 0.111% | 5.6% | 1354 |
| TRGP@2010-12-07 | TRGP | 0.107% | 5.4% | 1398 |
| BBY@2004-01-02 | BBY | -0.102% | -5.1% | 1398 |
| GDP@2004-01-02 | GDP | -0.101% | -5.1% | 513 |
| MXWL@2004-01-02 | MXWL | 0.099% | 5.0% | 540 |
| ATHN@2007-09-20 |  | 0.099% | 5.0% | 682 |
| WAGE@2012-05-10 |  | 0.096% | 4.8% | 599 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-22 | DPLO@2014-10-10 | DPLO | 0.01684 | -56.4% | -0.9493% | -4.8% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.02579 | 29.6% | 0.7634% | 3.8% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.01777 | 42.6% | 0.7580% | 3.8% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.01496 | 45.4% | 0.6787% | 3.4% |  |
| 2014-10-13 | GDP@2004-01-02 | GDP | 0.02303 | -29.4% | -0.6762% | -3.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01065 | 61.9% | 0.6596% | 3.3% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.01025 | -61.3% | -0.6281% | -3.2% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00933 | 62.4% | 0.5819% | 2.9% |  |
| 2019-08-09 | SIEN@2014-10-29 | SIEN | 0.02051 | 28.1% | 0.5755% | 2.9% |  |
| 2014-07-28 | FDO@2004-01-02 | FDO | 0.02215 | 24.9% | 0.5507% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 272% of the gross P&L (37% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.09% against 2.00%).
- Against the market: long side 1.62% a year (Sharpe 0.61), short side 0.37% (Sharpe 0.25; positive = its names lagged the market); long share 81%. Raw: long 7.15%, short -5.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.29% | 0.21 | 0.12 |
| mid | 30% | 0.61% | 0.39 | 0.17 |
| high | 55% | 1.10% | 0.66 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.227% | 11.4% | 1232 |
| TSLA@2010-06-29 | TSLA | 0.131% | 6.6% | 1378 |
| TRGP@2010-12-07 | TRGP | 0.112% | 5.6% | 1378 |
| WAGE@2012-05-10 |  | 0.108% | 5.4% | 587 |
| AVII@2004-01-02 | SRPT | -0.107% | -5.4% | 1330 |
| BBY@2004-01-02 | BBY | -0.104% | -5.2% | 1378 |
| DPLO@2014-10-10 | DPLO | -0.103% | -5.2% | 179 |
| GDP@2004-01-02 | GDP | -0.102% | -5.1% | 501 |
| ATHN@2007-09-20 |  | 0.097% | 4.9% | 662 |
| WTW@2004-01-02 | WW | 0.093% | 4.7% | 1338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-22 | DPLO@2014-10-10 | DPLO | 0.01732 | -56.4% | -0.9765% | -4.9% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.02651 | 29.6% | 0.7848% | 3.9% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.01768 | 42.6% | 0.7541% | 3.8% |  |
| 2014-10-13 | GDP@2004-01-02 | GDP | 0.02347 | -29.4% | -0.6891% | -3.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01056 | 61.9% | 0.6538% | 3.3% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.01428 | 45.4% | 0.6481% | 3.2% |  |
| 2014-07-28 | FDO@2004-01-02 | FDO | 0.02539 | 24.9% | 0.6311% | 3.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00964 | -61.3% | -0.5903% | -3.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00784 | 74.3% | 0.5827% | 2.9% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.01903 | 30.5% | 0.5809% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.46 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **92,409**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
