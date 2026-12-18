# r2_ma25_release_day_return_seasonality__sep

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: FOMC meetings with projections only: the last 12 of them within 750 sessions (at least 8), on their eves.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 10% / 200% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.07 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.18 |
| residual Sharpe after momentum and reversal | 0.09 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.21 |
| rank IC x 100 | 0.08 | 0.28 |
| IC t-stat | 0.18 | 0.65 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.58 |
| Sharpe, gross, best-net half-life | -0.01 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.09** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.13 | 0.09 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.02 | 0.21 | 0.05 | -0.10 | 0.16 | 0.17 | -0.05 | 0.14 | 0.02 | -0.16 | -0.14 | -0.15 | -0.17 | 0.19 | 0.14 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | 0.13 | -0.39% | 0.40% | 3.2% |
| 2 | -1.42 | -0.07 | -0.45% | 0.41% | 3.3% |
| 5 | -1.31 | -0.19 | -0.55% | 0.43% | 3.4% |
| 10 | -1.12 | -0.20 | -0.66% | 0.46% | 3.6% |
| 20 | -1.22 | -0.49 | -1.14% | 0.52% | 4.1% |
| 40 | -0.51 | -0.07 | -0.57% | 0.24% | 1.9% |
| 60 | -0.45 | -0.01 | -0.51% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.35 | 0.11 | 0.51 | -0.02 | -0.37 | 0.16 | 0.13 | -0.26 | 0.28 | 0.07 | 0.08 | 0.52 | -0.21 | -0.08 | 0.48 | -0.17 | -0.94 | -0.27 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.59 | -0.08 | -2.66 | -0.08 | -2.66 | 0.03 | -0.46 |
| 2013 | -2.75 | -1.29 | -2.48 | -1.29 | -2.48 | -0.29 | -0.80 |
| 2014 | 1.53 | 0.32 | -1.92 | 0.32 | -1.92 | -0.43 | -0.94 |
| 2015 | -0.47 | 0.50 | -2.03 | 0.50 | -2.03 | -0.34 | -0.86 |
| 2016 | 1.46 | 1.18 | -1.64 | 1.18 | -1.64 | 0.68 | 0.22 |
| 2017 | 3.00 | 1.40 | -1.57 | 1.40 | -1.57 | -0.64 | -1.07 |
| 2018 | -1.32 | -1.40 | -2.47 | -1.40 | -2.47 | -0.84 | -1.28 |
| 2019 | 0.90 | 0.24 | -2.09 | 0.24 | -2.09 | 1.42 | 1.00 |
| 2020 | -0.40 | 0.75 | -1.27 | 0.75 | -1.27 | 0.63 | 0.19 |
| 2021 | -0.53 | -0.36 | -2.24 | -0.36 | -2.24 | -0.69 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 1% of the gross P&L (10% of the absolute contributions); top 10 names: 200%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.02% against 0.02%).
- Against the market: long side -0.09% a year (Sharpe -0.99), short side 0.11% (Sharpe 0.76; positive = its names lagged the market); long share -590%. Raw: long 0.54%, short -0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.01% | -0.08 | 0.01 |
| mid | 14% | 0.00% | 0.03 | 0.01 |
| high | 128% | 0.02% | 0.26 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ILMN@2004-01-02 | ILMN | 0.007% | 41.8% | 40 |
| LEN@2004-01-02 | LEN | 0.006% | 38.1% | 40 |
| ALNY@2004-05-28 | ALNY | -0.006% | -37.9% | 40 |
| FNSR@2004-01-02 | FNSR | 0.006% | 35.1% | 31 |
| LL@2007-11-09 | LL | 0.005% | 32.9% | 33 |
| YELL@2004-01-02 | YRCW | 0.005% | 30.5% | 22 |
| CENX@2004-01-02 | CENX | 0.005% | 29.4% | 32 |
| GEB@2004-01-02 | INO | 0.005% | 28.4% | 12 |
| MNTA@2004-06-22 | MNTA | 0.004% | 25.9% | 35 |
| VOLC@2006-06-15 | VOLC | -0.004% | -24.2% | 13 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00110 | 51.7% | -0.0567% | -34.6% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00113 | 46.3% | 0.0525% | 32.0% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | 0.00115 | 35.9% | 0.0412% | 25.1% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00074 | 55.3% | -0.0409% | -25.0% |  |
| 2015-12-16 | SCTY@2012-12-13 | SCTY | -0.00113 | 34.1% | -0.0383% | -23.4% |  |
| 2014-12-17 | DRIV@2004-01-02 | DRIV | -0.00087 | 42.8% | -0.0372% | -22.7% |  |
| 2021-09-22 | DVAX@2004-02-19 | DVAX | -0.00115 | 26.4% | -0.0305% | -18.6% |  |
| 2014-09-17 | YELL@2004-01-02 | YRCW | 0.00154 | 18.0% | 0.0278% | 16.9% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.00061 | 44.9% | -0.0274% | -16.7% |  |
| 2013-09-18 | TWGP@2004-10-21 | TWGP | 0.00096 | -28.0% | -0.0270% | -16.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.18 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **54,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
