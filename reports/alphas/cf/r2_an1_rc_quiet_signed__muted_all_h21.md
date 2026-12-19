# r2_an1_rc_quiet_signed__muted_all_h21

As muted_all, DECAY 21.

Family AN, catalogue idea AN1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.21 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -89% / 21% / -20% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.56% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.51 | -0.35 |
| residual Sharpe after momentum and reversal | -0.21 | -0.29 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.08 |
| rank IC x 100 | 0.10 | 0.15 |
| IC t-stat | 1.05 | 1.46 |
| P&L t-stat, gross, unsmoothed | -0.69 | -0.50 |
| Sharpe, gross, best-net half-life | -0.13 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.13 | **-0.21** | 0.10 | 0.09 | 0.07 |
| unsmoothed (h0) | -0.51 | -0.57 | 0.12 | 0.15 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.28 | 0.36 | 0.10 | -0.01 | 0.01 | 0.24 | -0.12 | 0.21 | -0.17 | -0.21 | -0.16 | -0.33 | -0.13 | 0.32 | 0.40 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | -0.51 | -6.16% | 3.45% | 27.4% |
| 2 | -1.23 | -0.69 | -5.43% | 2.14% | 17.0% |
| 5 | -1.08 | -0.62 | -4.20% | 1.55% | 12.3% |
| 10 | -0.92 | -0.51 | -3.08% | 1.12% | 8.9% |
| 20 | -0.76 | -0.40 | -2.20% | 0.79% | 6.3% |
| 40 | -0.57 | -0.23 | -1.42% | 0.59% | 4.7% |
| 60 | -0.45 | -0.13 | -1.06% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.06 | 0.06 | 0.10 | 0.07 | 0.04 | 0.07 | 0.02 | 0.10 | 0.03 | 0.04 | 0.00 | 0.02 | -0.02 | -0.07 | -0.08 | -0.06 | -0.11 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | 0.47 | 0.15 | 0.26 | -0.53 | 0.47 | 0.15 |
| 2023 | 0.09 | -0.83 | -1.17 | -1.25 | -2.00 | -0.83 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.13

- Top 1% of name-days: -89% of the gross P&L (21% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.14% against -0.29%).
- Against the market: long side 0.11% a year (Sharpe 0.06), short side -0.56% (Sharpe -0.33; positive = its names lagged the market); long share -24%. Raw: long 1.02%, short -1.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -324% | 0.96% | 1.18 | 0.13 |
| mid | 316% | -0.93% | -0.74 | 0.29 |
| high | 109% | -0.32% | -0.20 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 |  | 0.240% | -81.5% | 482 |
| LII@2004-01-02 | LII | 0.235% | -79.6% | 501 |
| FSLR@2006-11-17 | FSLR | 0.221% | -75.1% | 501 |
| NVCR@2015-10-02 | NVCR | -0.217% | 73.7% | 501 |
| FRC@2010-12-09 |  | -0.213% | 72.2% | 333 |
| DASH@2020-12-09 | DASH | -0.208% | 70.7% | 501 |
| FATE@2013-10-01 | FATE | -0.208% | 70.5% | 376 |
| ARVN@2018-09-27 | ARVN | 0.207% | -70.2% | 249 |
| CVNA@2017-04-28 | CVNA | 0.202% | -68.6% | 481 |
| RUN@2015-08-05 | RUN | -0.199% | 67.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00641 | 79.2% | 0.5079% | -86.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00396 | -83.1% | -0.3294% | 56.2% | yes |
| 2022-03-18 | STNE@2018-10-25 | STNE | -0.00729 | 42.0% | -0.3064% | 52.3% |  |
| 2022-09-16 | VERV@2021-06-17 | VERV | 0.02391 | -11.9% | -0.2847% | 48.6% |  |
| 2022-09-07 | VERV@2021-06-17 | VERV | 0.02644 | 9.9% | 0.2619% | -44.7% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00449 | 50.6% | -0.2276% | 38.9% |  |
| 2022-06-09 | MQ@2021-06-09 | MQ | 0.01631 | -13.9% | -0.2274% | 38.8% |  |
| 2023-08-28 | NVCR@2015-10-02 | NVCR | 0.00571 | -37.5% | -0.2143% | 36.6% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00258 | 81.7% | 0.2105% | -35.9% |  |
| 2022-09-26 | VERV@2021-06-17 | VERV | 0.01793 | -11.2% | -0.2013% | 34.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.51

- Top 1% of name-days: 182% of the gross P&L (12% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -1.57% against -2.46%).
- Against the market: long side -1.62% a year (Sharpe -0.44), short side -0.82% (Sharpe -0.23; positive = its names lagged the market); long share 66%. Raw: long -0.68%, short -1.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | 0.41% | 0.17 | 0.10 |
| mid | 17% | -0.43% | -0.15 | 0.26 |
| high | 99% | -2.45% | -0.73 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FGEN@2014-11-14 | FGEN | -1.208% | 49.1% | 20 |
| CVNA@2017-04-28 | CVNA | 0.542% | -22.0% | 133 |
| ARVN@2018-09-27 | ARVN | 0.534% | -21.7% | 69 |
| TWOU@2014-03-28 | TWOU | -0.521% | 21.2% | 42 |
| ALB@2004-01-02 | ALB | 0.511% | -20.8% | 137 |
| APPY@2007-08-28 | RIOT | -0.486% | 19.7% | 24 |
| FL@2004-01-02 | FL | -0.466% | 18.9% | 197 |
| HMST@2012-02-10 | HMST | 0.451% | -18.3% | 21 |
| PLTR@2020-09-30 | PLTR | -0.437% | 17.8% | 86 |
| FRAC@2017-01-20 | NEX | -0.416% | 16.9% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.02679 | -83.1% | -2.2263% | 45.5% | yes |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.01405 | -60.9% | -0.8551% | 17.5% |  |
| 2023-03-14 | FCBP@2004-01-02 | PACW | 0.02168 | 33.8% | 0.7337% | -15.0% |  |
| 2023-06-02 | MDB@2017-10-19 | MDB | -0.02162 | 28.0% | -0.6055% | 12.4% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00936 | -61.5% | 0.5755% | -11.8% |  |
| 2022-05-09 | CPNG@2021-03-11 | CPNG | 0.02213 | -22.3% | -0.4945% | 10.1% |  |
| 2023-12-06 | ARVN@2018-09-27 | ARVN | 0.01527 | 30.8% | 0.4700% | -9.6% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | -0.01049 | -42.9% | 0.4502% | -9.2% |  |
| 2023-04-28 | AYX@2017-03-24 | AYX | 0.02247 | -19.4% | -0.4356% | 8.9% |  |
| 2022-05-12 | CPNG@2021-03-11 | CPNG | 0.02247 | 18.5% | 0.4159% | -8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.19 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **6,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
