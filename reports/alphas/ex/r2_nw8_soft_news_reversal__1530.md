# r2_nw8_soft_news_reversal__1530

[1530] entered on the move's day: a non-LIST article known by 15:30 of t, none hard or analyst, |z1530[t]| >= 1; -z1530[t] at row t, then -z[t] decayed to t+4 if the full close-to-close window of t is SOFTONLY.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 166% / 17% / 173% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -1.54% |
| daily turnover | 5.3% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.49% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.18 |
| residual Sharpe after momentum and reversal | -0.04 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.04 |
| rank IC x 100 | -0.02 | 0.03 |
| IC t-stat | -0.38 | 0.55 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.64 |
| Sharpe, gross, best-net half-life | -0.23 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.44 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **-0.04** | 0.06 | 0.45 | 0.03 |
| unsmoothed (h0) | 0.10 | -0.04 | 0.06 | 0.45 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.13 | 0.01 | -0.07 | 0.02 | 0.06 | -0.14 | -0.21 | -0.03 | -0.14 | 0.05 | 0.11 | 0.08 | 0.06 | -0.00 | 0.09 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.10 | -9.13% | 9.93% | 78.8% |
| 2 | -1.07 | -0.39 | -7.52% | 4.55% | 36.1% |
| 5 | -0.97 | -0.42 | -4.96% | 2.58% | 20.5% |
| 10 | -0.75 | -0.29 | -2.85% | 1.51% | 12.0% |
| 20 | -0.61 | -0.23 | -1.92% | 0.96% | 7.6% |
| 40 | -0.56 | -0.23 | -1.54% | 0.67% | 5.3% |
| 60 | -0.57 | -0.25 | -1.47% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.09 | -0.10 | -0.06 | 0.00 | -0.01 | -0.03 | -0.04 | 0.04 | -0.03 | 0.04 | -0.00 | 0.02 | -0.01 | 0.05 | 0.06 | 0.07 | 0.04 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.87 | -0.27 | 0.87 | -0.27 | -0.39 | -0.61 |
| 2013 | 0.09 | 0.45 | -1.10 | 0.45 | -1.10 | 0.64 | 0.16 |
| 2014 | -0.05 | -1.20 | -3.00 | -1.20 | -3.00 | -0.34 | -0.93 |
| 2015 | -0.48 | -1.47 | -2.86 | -1.47 | -2.86 | -1.42 | -1.83 |
| 2016 | 0.05 | 0.54 | -0.08 | 0.54 | -0.08 | -0.52 | -0.87 |
| 2017 | -0.12 | 0.01 | -1.45 | 0.01 | -1.45 | -0.02 | -0.39 |
| 2018 | 0.15 | 0.27 | -0.93 | 0.27 | -0.93 | -0.39 | -0.72 |
| 2019 | -0.13 | 0.05 | -0.85 | 0.05 | -0.85 | -2.15 | -2.46 |
| 2020 | 0.33 | 0.55 | -0.08 | 0.55 | -0.08 | 1.06 | 0.77 |
| 2021 | -0.07 | 0.05 | -0.93 | 0.05 | -0.93 | 0.60 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: 166% of the gross P&L (17% of the absolute contributions); top 10 names: 173%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.54% against 1.00%).
- Against the market: long side -0.51% a year (Sharpe -0.07), short side 1.56% (Sharpe 0.19; positive = its names lagged the market); long share -49%. Raw: long 5.69%, short -4.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -133% | -1.34% | -0.27 | 0.13 |
| mid | 293% | 2.94% | 0.43 | 0.21 |
| high | -60% | -0.60% | -0.10 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OPHT@2013-09-25 | OPHT | 1.067% | 106.3% | 5 |
| CYRX@2015-07-24 | CYRX | -0.692% | -68.9% | 17 |
| ESPR@2013-06-26 | ESPR | -0.569% | -56.7% | 41 |
| CYTK@2004-04-29 | CYTK | 0.455% | 45.3% | 52 |
| AIMT@2015-08-06 | AIMT | 0.441% | 44.0% | 35 |
| TCB@2004-01-02 |  | 0.410% | 40.8% | 20 |
| RIMM@2004-01-02 | BB | -0.349% | -34.7% | 193 |
| GBT@2015-08-12 | GBT | 0.332% | 33.1% | 79 |
| TTWO@2004-01-02 | TTWO | 0.325% | 32.4% | 158 |
| BA@2004-01-02 | BA | 0.318% | 31.7% | 452 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.11654 | -86.4% | 10.0638% | 100.4% | yes |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.18656 | 27.9% | -5.2132% | -52.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02587 | 171.6% | 4.4397% | 44.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.04546 | 92.6% | 4.2098% | 42.0% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.07564 | 50.9% | -3.8506% | -38.4% |  |
| 2021-06-02 | RIMM@2004-01-02 | BB | -0.10097 | 31.9% | -3.2230% | -32.2% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.05998 | 53.0% | 3.1780% | 31.7% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | -0.07073 | -42.1% | 2.9808% | 29.7% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.05276 | -55.7% | 2.9393% | 29.3% |  |
| 2016-10-27 | TFX@2004-01-02 | TFX | 0.23790 | -11.5% | -2.7311% | -27.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.09 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **64,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
