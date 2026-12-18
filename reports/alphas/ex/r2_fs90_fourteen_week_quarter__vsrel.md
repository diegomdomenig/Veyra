# r2_fs90_fourteen_week_quarter__vsrel

As the main score, ranked only among names with an expected release in the same window (other expected releasers 0: the earnings-announcement premium hedged); names outside NaN.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 55% / 12% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.94 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0179 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | 2.18% |
| daily turnover | 13.6% |
| cost-model cost a year | 9.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.64% / 1.47% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.44 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.50 | 0.44 |
| residual Sharpe after momentum and reversal | 0.52 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.49 |
| rank IC x 100 | -0.11 | 0.03 |
| IC t-stat | -0.94 | 0.27 |
| P&L t-stat, gross, unsmoothed | 1.57 | 1.41 |
| Sharpe, gross, best-net half-life | 0.44 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.32 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.52** | -0.07 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.52 | -0.07 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | -0.03 | 0.02 | -0.00 | -0.01 | -0.02 | 0.05 | -0.00 | -0.02 | 0.03 | 0.01 | 0.02 | 0.01 | -0.03 | 0.01 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.50 | 1.72% | 3.89% | 30.8% |
| 2 | 0.12 | 0.36 | 1.39% | 2.48% | 19.7% |
| 5 | 0.24 | 0.44 | 2.18% | 1.71% | 13.6% |
| 10 | 0.09 | 0.28 | 0.63% | 1.16% | 9.2% |
| 20 | 0.02 | 0.21 | 0.13% | 0.75% | 6.0% |
| 40 | -0.28 | -0.08 | -1.10% | 0.53% | 4.2% |
| 60 | -0.41 | -0.21 | -1.47% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.19 | -0.13 | -0.02 | -0.05 | -0.05 | -0.09 | 0.05 | -0.03 | 0.07 | 0.05 | -0.01 | -0.05 | -0.08 | -0.02 | 0.07 | -0.03 | -0.08 | -0.15 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.86 | 1.39 | 1.86 | 1.39 | 1.44 | 1.18 |
| 2013 | -0.24 | 0.80 | 0.33 | 0.80 | 0.33 | 1.52 | 1.26 |
| 2014 | -0.34 | -0.47 | -0.68 | -0.47 | -0.68 | -0.99 | -1.12 |
| 2015 | 0.54 | 1.27 | 0.72 | 1.27 | 0.72 | 1.61 | 1.30 |
| 2016 | -0.49 | 0.05 | -0.30 | 0.05 | -0.30 | 0.77 | 0.52 |
| 2017 | 0.01 | 0.05 | -0.31 | 0.05 | -0.31 | 0.73 | 0.46 |
| 2018 | 0.54 | 0.36 | 0.01 | 0.36 | 0.01 | -0.57 | -0.73 |
| 2019 | -0.14 | -0.03 | -0.34 | -0.03 | -0.34 | -1.01 | -1.19 |
| 2020 | 0.07 | 1.31 | 0.99 | 1.31 | 0.99 | 1.11 | 0.93 |
| 2021 | -0.81 | 0.98 | 0.57 | 0.98 | 0.57 | 1.24 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 84% of the gross P&L (55% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 6.13% against 5.77%).
- Against the market: long side 6.39% a year (Sharpe 0.82), short side -0.66% (Sharpe -0.07; positive = its names lagged the market); long share 112%. Raw: long 13.40%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.64% | 0.20 | 0.20 |
| mid | 36% | 2.09% | 0.30 | 0.20 |
| high | 35% | 2.04% | 0.35 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.644% | -28.5% | 123 |
| SKY@2004-01-02 | SKY | 1.018% | 17.6% | 83 |
| WGO@2004-01-02 | WGO | 0.756% | 13.1% | 216 |
| SONO@2018-08-02 | SONO | 0.724% | 12.6% | 79 |
| DBRN@2004-01-02 | ASNA | -0.697% | -12.1% | 206 |
| FSLR@2006-11-17 | FSLR | 0.630% | 10.9% | 375 |
| LZB@2004-01-02 | LZB | -0.611% | -10.6% | 160 |
| SCS@2004-01-02 | SCS | 0.572% | 9.9% | 217 |
| NTAP@2004-01-02 | NTAP | -0.572% | -9.9% | 351 |
| WDC@2004-01-02 | WDC | 0.538% | 9.3% | 381 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.33424 | 47.2% | -15.7809% | -27.4% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.37077 | 22.1% | -8.2079% | -14.3% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.41183 | 18.9% | 7.7700% | 13.5% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.22407 | -29.9% | -6.7055% | -11.6% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.18370 | 29.8% | 5.4820% | 9.5% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.19500 | 25.7% | 5.0097% | 8.7% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.28232 | -15.6% | -4.4075% | -7.7% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.32109 | -13.5% | 4.3428% | 7.5% |  |
| 2013-11-12 | HOLX@2004-01-02 | HOLX | -0.41303 | -10.4% | 4.3091% | 7.5% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.15776 | 23.5% | 3.7140% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.20 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **62,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
