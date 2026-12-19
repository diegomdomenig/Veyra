# r2_an14_rc_valuation_vs_fundamental__muted_vrev

Every unconfirmed rating change (a * z1530[k] < 0.66), sign a, with the V cell reversed (-a), DECAY 21.

Family AN, catalogue idea AN14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.38** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.59 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.37 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 21% / 90% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -1.67% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / -0.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.38 | -0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.40 | -0.42 |
| residual Sharpe after momentum and reversal | -0.59 | -0.72 |
| Sharpe, gross, returns clipped at ±30% | -0.37 | -0.27 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.29 | 1.51 |
| P&L t-stat, gross, unsmoothed | -0.55 | -0.64 |
| Sharpe, gross, best-net half-life | -0.38 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.38 | **-0.59** | 0.22 | 0.06 | 0.23 |
| unsmoothed (h0) | -0.40 | -0.48 | 0.26 | -0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.11 | 0.33 | 0.11 | -0.05 | -0.06 | 0.48 | -0.05 | 0.20 | -0.03 | -0.24 | -0.19 | -0.22 | -0.12 | 0.27 | 0.45 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | -0.40 | -5.58% | 3.46% | 27.4% |
| 2 | -1.06 | -0.50 | -4.50% | 2.15% | 17.0% |
| 5 | -0.96 | -0.48 | -3.59% | 1.55% | 12.3% |
| 10 | -0.88 | -0.46 | -2.89% | 1.13% | 8.9% |
| 20 | -0.88 | -0.51 | -2.50% | 0.80% | 6.3% |
| 40 | -0.76 | -0.42 | -1.89% | 0.59% | 4.7% |
| 60 | -0.71 | -0.38 | -1.67% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.09 | 0.07 | 0.12 | 0.05 | -0.01 | -0.05 | -0.02 | -0.01 | 0.03 | 0.07 | 0.13 | 0.08 | 0.01 | -0.02 | -0.05 | -0.06 | -0.08 | -0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.23 | 0.07 | -0.25 | 0.69 | -0.10 | 0.07 | -0.25 |
| 2023 | 0.04 | -0.89 | -1.22 | -1.50 | -2.29 | -0.89 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.38

- Top 1% of name-days: 119% of the gross P&L (21% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -0.84% against -0.90%).
- Against the market: long side -0.26% a year (Sharpe -0.14), short side -0.75% (Sharpe -0.45; positive = its names lagged the market); long share 25%. Raw: long 0.63%, short -1.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | 0.63% | 0.74 | 0.13 |
| mid | 65% | -0.58% | -0.48 | 0.28 |
| high | 105% | -0.95% | -0.55 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| U@2020-09-18 | U | -0.246% | 27.3% | 501 |
| DASH@2020-12-09 | DASH | -0.227% | 25.2% | 501 |
| ICPT@2012-10-11 |  | 0.197% | -21.8% | 482 |
| SI@2019-11-07 | SI | -0.197% | 21.8% | 314 |
| LII@2004-01-02 | LII | 0.194% | -21.5% | 501 |
| NE@2021-06-09 | NE | -0.192% | 21.3% | 397 |
| VERV@2021-06-17 | VERV | -0.182% | 20.1% | 333 |
| FSLR@2006-11-17 | FSLR | 0.169% | -18.7% | 501 |
| FGEN@2014-11-14 | FGEN | -0.168% | 18.6% | 376 |
| RUN@2015-08-05 | RUN | -0.162% | 17.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00535 | 79.2% | 0.4238% | -23.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00396 | -83.1% | -0.3289% | 18.3% | yes |
| 2022-09-16 | VERV@2021-06-17 | VERV | 0.02449 | -11.9% | -0.2916% | 16.2% |  |
| 2022-06-09 | MQ@2021-06-09 | MQ | 0.01912 | -13.9% | -0.2665% | 14.8% |  |
| 2022-09-07 | VERV@2021-06-17 | VERV | 0.02604 | 9.9% | 0.2579% | -14.4% |  |
| 2022-03-18 | STNE@2018-10-25 | STNE | -0.00609 | 42.0% | -0.2562% | 14.3% |  |
| 2022-09-26 | VERV@2021-06-17 | VERV | 0.01848 | -11.2% | -0.2075% | 11.6% |  |
| 2022-05-09 | LBRT@2018-01-12 | LBRT | -0.01250 | -15.0% | 0.1874% | -10.4% |  |
| 2022-11-07 | VERV@2021-06-17 | VERV | 0.00576 | -30.5% | -0.1757% | 9.8% |  |
| 2022-09-27 | VERV@2021-06-17 | VERV | 0.01735 | 10.0% | 0.1744% | -9.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 242% of the gross P&L (12% of the absolute contributions); top 10 names: 124%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.03% against -1.88%).
- Against the market: long side -1.61% a year (Sharpe -0.43), short side -0.32% (Sharpe -0.09; positive = its names lagged the market); long share 84%. Raw: long -0.65%, short -1.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | 0.38% | 0.16 | 0.10 |
| mid | 13% | -0.24% | -0.09 | 0.26 |
| high | 107% | -2.01% | -0.60 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FGEN@2014-11-14 | FGEN | -1.162% | 61.9% | 20 |
| CVNA@2017-04-28 | CVNA | 0.541% | -28.8% | 133 |
| HMST@2012-02-10 | HMST | 0.509% | -27.1% | 21 |
| PLTR@2020-09-30 | PLTR | -0.503% | 26.8% | 86 |
| FRAC@2017-01-20 | NEX | -0.480% | 25.5% | 21 |
| NKTR@2004-01-02 | NKTR | -0.406% | 21.6% | 25 |
| APPY@2007-08-28 | RIOT | -0.403% | 21.4% | 24 |
| FL@2004-01-02 | FL | -0.397% | 21.1% | 197 |
| AYX@2017-03-24 | AYX | -0.390% | 20.7% | 30 |
| GH@2018-10-04 | GH | 0.370% | -19.7% | 61 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.02592 | -83.1% | -2.1544% | 57.7% | yes |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.01405 | -60.9% | -0.8549% | 22.9% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00930 | -61.5% | 0.5714% | -15.3% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00610 | -80.4% | -0.4907% | 13.1% | yes |
| 2023-06-02 | MDB@2017-10-19 | MDB | 0.01702 | 28.0% | 0.4766% | -12.8% |  |
| 2023-04-28 | AYX@2017-03-24 | AYX | 0.02457 | -19.4% | -0.4762% | 12.8% |  |
| 2023-04-27 | CREE@2004-01-02 | WOLF | -0.02290 | -19.9% | 0.4547% | -12.2% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | -0.00972 | -42.9% | 0.4173% | -11.2% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00947 | -42.2% | 0.3991% | -10.7% |  |
| 2023-05-01 | HMST@2012-02-10 | HMST | -0.02209 | -17.8% | 0.3939% | -10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.18 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **6,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
