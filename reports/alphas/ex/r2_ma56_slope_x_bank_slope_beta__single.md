# r2_ma56_slope_x_bank_slope_beta__single

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the main with the single-factor slope exposure (SLP3 alone, not joint with the level).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.22 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.18 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 11% / 140% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.99% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.40 | -0.61 |
| residual Sharpe after momentum and reversal | -0.22 | -0.51 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.46 |
| rank IC x 100 | -0.06 | -0.17 |
| IC t-stat | -1.15 | -2.03 |
| P&L t-stat, gross, unsmoothed | -1.25 | -1.81 |
| Sharpe, gross, best-net half-life | -0.18 | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.18 | **-0.22** | -0.00 | 0.03 | 0.00 |
| unsmoothed (h0) | -0.40 | -0.45 | -0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.01 | -0.10 | 0.08 | -0.00 | -0.02 | -0.04 | -0.06 | 0.04 | 0.03 | -0.02 | 0.03 | -0.06 | -0.07 | 0.03 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.40 | -2.26% | 1.01% | 8.0% |
| 2 | -0.78 | -0.40 | -1.98% | 0.73% | 5.8% |
| 5 | -0.83 | -0.49 | -2.10% | 0.61% | 4.8% |
| 10 | -0.80 | -0.50 | -2.07% | 0.53% | 4.2% |
| 20 | -0.62 | -0.35 | -1.57% | 0.43% | 3.4% |
| 40 | -0.50 | -0.26 | -1.23% | 0.36% | 2.8% |
| 60 | -0.43 | -0.18 | -1.01% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.10 | -0.12 | -0.13 | -0.10 | -0.11 | -0.09 | -0.09 | -0.07 | -0.09 | -0.08 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.42 | -0.67 | -0.73 | -1.10 | -0.42 | -0.67 |
| 2013 | 0.11 | 0.38 | 0.05 | 0.60 | -0.08 | 0.38 | 0.05 |
| 2014 | -0.08 | 0.73 | 0.43 | -0.17 | -1.19 | 0.73 | 0.43 |
| 2015 | -0.22 | -1.18 | -1.50 | -0.90 | -1.84 | -1.18 | -1.50 |
| 2016 | -0.24 | -1.10 | -1.29 | -1.12 | -1.41 | -1.10 | -1.29 |
| 2017 | 0.07 | -1.69 | -2.06 | -0.13 | -0.63 | -1.69 | -2.06 |
| 2018 | 0.22 | 1.34 | 1.11 | 0.93 | 0.41 | 1.34 | 1.11 |
| 2019 | -0.06 | -0.24 | -0.43 | -0.54 | -0.81 | -0.24 | -0.43 |
| 2020 | -0.16 | 0.23 | 0.03 | -1.13 | -1.49 | 0.23 | 0.03 |
| 2021 | -0.24 | 0.01 | -0.21 | 0.25 | -0.07 | 0.01 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.18

- Top 1% of name-days: 14% of the gross P&L (11% of the absolute contributions); top 10 names: 140%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.41% against -0.43%).
- Against the market: long side 0.55% a year (Sharpe 0.11), short side -0.99% (Sharpe -0.21; positive = its names lagged the market); long share -124%. Raw: long 8.42%, short -8.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | 0.12% | 0.08 | 0.38 |
| mid | 77% | -0.34% | -0.25 | 0.33 |
| high | 49% | -0.21% | -0.13 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FII@2004-01-02 | FHI | -0.172% | 39.6% | 2517 |
| COWN@2006-07-13 | COWN | -0.161% | 37.2% | 442 |
| ZION@2004-01-02 | ZION | -0.143% | 33.0% | 2517 |
| HBHC@2004-01-02 | HWC | -0.142% | 32.7% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.132% | -30.4% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.124% | 28.7% | 2412 |
| ANAT@2004-01-02 | ANAT | -0.119% | 27.4% | 2307 |
| CRVL@2004-01-02 | CRVL | 0.118% | -27.2% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.118% | -27.2% | 2517 |
| OFG@2004-01-02 | OFG | -0.117% | 26.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | -0.01142 | 47.9% | -0.5476% | 12.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00704 | -62.8% | -0.4424% | 10.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00868 | 47.8% | 0.4153% | -9.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00677 | 57.0% | 0.3856% | -8.9% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00659 | -54.7% | -0.3603% | 8.3% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00691 | 50.4% | 0.3486% | -8.1% |  |
| 2020-03-17 | PBCT@2007-05-14 | PBCT | 0.01729 | 18.3% | 0.3156% | -7.3% |  |
| 2020-03-19 | WTFC@2004-01-02 | WTFC | -0.01250 | 24.4% | -0.3044% | 7.0% |  |
| 2014-11-12 | SUSQ@2004-01-02 | SUSQ | -0.00920 | 32.5% | -0.2992% | 6.9% |  |
| 2020-04-09 | CPF@2004-01-02 | CPF | -0.02025 | 14.3% | -0.2901% | 6.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -1.04% against -1.00%).
- Against the market: long side 0.16% a year (Sharpe 0.03), short side -1.17% (Sharpe -0.25; positive = its names lagged the market); long share -16%. Raw: long 8.04%, short -9.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | 0.14% | 0.09 | 0.37 |
| mid | 52% | -0.53% | -0.37 | 0.33 |
| high | 62% | -0.62% | -0.35 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FII@2004-01-02 | FHI | -0.190% | 19.0% | 2517 |
| OZRK@2004-01-02 | OZK | 0.157% | -15.7% | 2517 |
| AVZ@2004-01-02 | IVZ | 0.142% | -14.1% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.139% | -13.9% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.139% | -13.8% | 2517 |
| ZION@2004-01-02 | ZION | -0.138% | 13.8% | 2517 |
| FITB@2004-01-02 | FITB | -0.130% | 13.0% | 2517 |
| AMPw@2005-09-15 | AMP | 0.128% | -12.8% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.125% | 12.4% | 2412 |
| COWN@2006-07-13 | COWN | -0.123% | 12.3% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01471 | 47.9% | 0.7053% | -7.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00880 | 47.8% | 0.4207% | -4.2% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00606 | -62.8% | -0.3808% | 3.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00622 | 57.0% | 0.3544% | -3.5% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00674 | 50.4% | 0.3400% | -3.4% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00606 | -54.7% | -0.3318% | 3.3% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | 0.00805 | -38.7% | -0.3116% | 3.1% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | 0.00543 | -53.9% | -0.2928% | 2.9% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00756 | -34.7% | 0.2620% | -2.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00280 | 92.6% | 0.2589% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.05 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **74,111**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
