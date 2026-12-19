# r2_an1_rc_quiet_signed__unabs

Quiet rating changes weighted by clip(1 - sign(x) * z1530[k] / 2, 0, 2) (more weight the less the stock moved with the change), DECAY 10.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 21% / -15% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.85% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.75 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.13 | 0.13 |
| residual Sharpe after momentum and reversal | 0.40 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.80 |
| rank IC x 100 | 0.04 | 0.10 |
| IC t-stat | 1.05 | 2.29 |
| P&L t-stat, gross, unsmoothed | -0.40 | 0.39 |
| Sharpe, gross, best-net half-life | 0.59 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.40** | 0.03 | 0.10 | 0.05 |
| unsmoothed (h0) | -0.13 | -0.25 | 0.10 | 0.14 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.14 | 0.04 | 0.00 | 0.05 | 0.04 | 0.09 | -0.23 | 0.02 | -0.09 | -0.09 | -0.00 | 0.00 | 0.05 | 0.04 | 0.09 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | -0.13 | -7.25% | 6.30% | 50.0% |
| 2 | -1.00 | -0.14 | -4.24% | 3.38% | 26.8% |
| 5 | -0.67 | 0.05 | -2.23% | 2.14% | 17.0% |
| 10 | -0.35 | 0.26 | -0.95% | 1.40% | 11.1% |
| 20 | -0.04 | 0.48 | -0.09% | 0.90% | 7.1% |
| 40 | 0.11 | 0.58 | 0.21% | 0.61% | 4.8% |
| 60 | 0.15 | 0.59 | 0.25% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.01 | 0.00 | -0.00 | -0.02 | 0.05 | 0.06 | 0.04 | 0.07 | 0.07 | 0.05 | 0.04 | 0.05 | 0.04 | 0.01 | -0.02 | 0.02 | -0.01 | -0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.16 | 0.67 | -0.52 | -1.83 | 1.16 | 0.67 |
| 2013 | 0.14 | 0.72 | 0.19 | 0.27 | -1.43 | 0.72 | 0.19 |
| 2014 | -0.16 | 1.25 | 0.77 | -1.29 | -2.80 | 1.25 | 0.77 |
| 2015 | 0.03 | 1.38 | 0.95 | 0.43 | -0.91 | 1.38 | 0.95 |
| 2016 | -0.05 | -1.26 | -1.68 | 1.28 | -0.10 | -1.26 | -1.68 |
| 2017 | 0.23 | 1.11 | 0.58 | 0.87 | -0.69 | 1.11 | 0.58 |
| 2018 | -0.06 | 0.39 | -0.07 | 0.31 | -1.04 | 0.39 | -0.07 |
| 2019 | -0.09 | 0.88 | 0.38 | -0.67 | -1.84 | 0.88 | 0.38 |
| 2020 | 0.25 | -0.63 | -0.98 | -0.36 | -1.22 | -0.63 | -0.98 |
| 2021 | -0.09 | 1.96 | 1.55 | -1.05 | -2.12 | 1.96 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: -17% of the gross P&L (21% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.06% against 1.02%).
- Against the market: long side 0.14% a year (Sharpe 0.08), short side 0.85% (Sharpe 0.45; positive = its names lagged the market); long share 15%. Raw: long 8.02%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.13% | 0.17 | 0.13 |
| mid | 48% | 0.49% | 0.42 | 0.31 |
| high | 39% | 0.39% | 0.30 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRY@2018-07-26 | BRY | -0.156% | -15.4% | 37 |
| ESPR@2013-06-26 | ESPR | 0.113% | 11.1% | 1750 |
| HP@2004-01-02 | HP | -0.093% | -9.1% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.082% | 8.1% | 2487 |
| WLL@2004-01-02 | WLL | 0.082% | 8.1% | 1971 |
| SM@2004-01-02 | SM | 0.072% | 7.1% | 2305 |
| FVRR@2019-06-13 | FVRR | -0.072% | -7.0% | 368 |
| RRC@2004-01-02 | RRC | -0.062% | -6.1% | 2303 |
| HAL@2004-01-02 | HAL | -0.062% | -6.1% | 2462 |
| REXX@2007-07-25 | REXX | -0.061% | -6.0% | 763 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.02051 | -23.7% | -0.4849% | -4.8% |  |
| 2021-12-03 | DASH@2020-12-09 | DASH | 0.08065 | -5.1% | -0.4083% | -4.0% |  |
| 2013-07-09 | YELL@2004-01-02 | YRCW | 0.02963 | 13.7% | 0.4057% | 4.0% |  |
| 2021-07-06 | MFS@2016-03-04 | WBT | -0.05006 | 7.9% | -0.3974% | -3.9% |  |
| 2012-06-11 | FIO@2011-06-09 | FIO | 0.04927 | -7.8% | -0.3844% | -3.8% |  |
| 2020-08-05 | NBR@2004-01-02 | NBR | 0.02952 | 13.0% | 0.3837% | 3.8% |  |
| 2021-07-13 | MFS@2016-03-04 | WBT | -0.05582 | -6.7% | 0.3719% | 3.7% |  |
| 2021-12-16 | DASH@2020-12-09 | DASH | 0.04904 | -7.6% | -0.3704% | -3.6% |  |
| 2020-08-13 | NBR@2004-01-02 | NBR | 0.02180 | -16.7% | -0.3644% | -3.6% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00715 | 48.9% | -0.3497% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 409% of the gross P&L (15% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.39% against -0.70%).
- Against the market: long side -0.19% a year (Sharpe -0.04), short side -0.51% (Sharpe -0.12; positive = its names lagged the market); long share 27%. Raw: long 7.70%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | 0.28% | 0.12 | 0.11 |
| mid | 48% | -0.34% | -0.10 | 0.30 |
| high | 92% | -0.64% | -0.16 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | 0.280% | -40.0% | 346 |
| MRO@2004-01-02 | MRO | 0.263% | -37.6% | 452 |
| REXX@2007-07-25 | REXX | -0.233% | 33.3% | 70 |
| PDC@2004-01-05 | PES | 0.221% | -31.6% | 50 |
| MGNX@2013-10-10 | MGNX | -0.217% | 31.0% | 40 |
| ROKU@2017-09-28 | ROKU | -0.213% | 30.4% | 79 |
| NET@2019-09-13 | NET | -0.210% | 30.1% | 40 |
| EQT@2004-01-02 | EQT | -0.201% | 28.7% | 215 |
| EV@2004-01-02 | EV | 0.196% | -28.1% | 198 |
| NYB@2004-01-02 | NYCB | 0.189% | -27.0% | 90 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01879 | 130.4% | -2.4507% | 35.1% |  |
| 2020-03-10 | TNK@2007-12-13 | TNK | -0.05980 | 35.6% | -2.1316% | 30.5% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | -0.04392 | 37.3% | -1.6392% | 23.5% |  |
| 2020-11-09 | NYB@2004-01-02 | NYCB | 0.11011 | 14.7% | 1.6214% | -23.2% |  |
| 2021-08-05 | VNE@2018-07-02 | VNE | 0.05655 | 28.5% | 1.6106% | -23.0% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.04324 | 35.4% | -1.5312% | 21.9% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.03019 | 48.1% | 1.4536% | -20.8% |  |
| 2020-03-13 | CXO@2007-08-03 | CXO | 0.07241 | 18.6% | 1.3445% | -19.2% |  |
| 2020-11-09 | FMBI@2004-01-02 | FMBI | -0.08100 | 16.2% | -1.3153% | 18.8% |  |
| 2021-11-09 | FIVN@2014-04-04 | FIVN | -0.09050 | 14.5% | -1.3097% | 18.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.07 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **87,425**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
