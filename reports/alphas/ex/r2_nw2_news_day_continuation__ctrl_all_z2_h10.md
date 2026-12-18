# r2_nw2_news_day_continuation__ctrl_all_z2_h10

Control for __z2_h10: every name with |z[k]| >= 2, decayed over 10 sessions.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.31 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 13% / -8% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -1.71 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.03 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -1.68% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.33% / -0.40% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.14 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.27 | -0.16 |
| residual Sharpe after momentum and reversal | 0.51 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.17 |
| rank IC x 100 | -0.16 | -0.21 |
| IC t-stat | -1.71 | -1.92 |
| P&L t-stat, gross, unsmoothed | -0.75 | -0.49 |
| Sharpe, gross, best-net half-life | -0.30 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.27 | **0.51** | -0.00 | -0.67 | 0.59 |
| unsmoothed (h0) | -0.27 | 0.51 | -0.00 | -0.67 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.29 | 0.05 | 0.10 | -0.06 | -0.21 | 0.56 | 0.31 | 0.14 | 0.28 | -0.27 | -0.31 | -0.28 | -0.25 | 0.08 | 0.57 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | -0.27 | -6.68% | 5.54% | 43.9% |
| 2 | -1.68 | -0.56 | -5.15% | 3.18% | 25.3% |
| 5 | -1.54 | -0.68 | -4.28% | 2.14% | 17.0% |
| 10 | -1.42 | -0.73 | -3.58% | 1.50% | 11.9% |
| 20 | -1.21 | -0.66 | -2.87% | 1.05% | 8.4% |
| 40 | -0.87 | -0.44 | -2.10% | 0.79% | 6.2% |
| 60 | -0.68 | -0.30 | -1.68% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.17 | -0.17 | -0.15 | -0.14 | -0.15 | -0.15 | -0.17 | -0.13 | -0.13 | -0.23 | -0.18 | -0.12 | -0.09 | -0.10 | -0.15 | -0.15 | -0.17 | -0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -1.46 | -4.37 | -1.46 | -4.37 | -0.76 | -1.21 |
| 2013 | -0.23 | 1.58 | -1.90 | 1.58 | -1.90 | 0.70 | 0.13 |
| 2014 | 0.23 | 2.69 | 0.43 | 2.69 | 0.43 | 1.27 | 0.84 |
| 2015 | 0.33 | 0.18 | -1.99 | 0.18 | -1.99 | 0.50 | 0.12 |
| 2016 | -0.41 | -0.09 | -2.33 | -0.09 | -2.33 | -1.62 | -2.11 |
| 2017 | -0.31 | 0.44 | -2.13 | 0.44 | -2.13 | 0.42 | -0.01 |
| 2018 | -0.39 | -1.98 | -4.64 | -1.98 | -4.64 | 0.53 | 0.08 |
| 2019 | 0.04 | -0.13 | -2.50 | -0.13 | -2.50 | -0.87 | -1.27 |
| 2020 | -0.32 | -1.16 | -2.05 | -1.16 | -2.05 | -1.33 | -1.57 |
| 2021 | -0.24 | -0.98 | -2.40 | -0.98 | -2.40 | -0.69 | -1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.27

- Top 1% of name-days: -23% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.97% against -0.90%).
- Against the market: long side -0.67% a year (Sharpe -0.32), short side -0.23% (Sharpe -0.11; positive = its names lagged the market); long share 74%. Raw: long 7.20%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | -0.75% | -0.50 | 0.34 |
| mid | 26% | -0.24% | -0.14 | 0.33 |
| high | -10% | 0.09% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | -0.097% | 10.9% | 700 |
| AVII@2004-01-02 | SRPT | -0.083% | 9.2% | 776 |
| RAD@2004-01-02 | RAD | 0.071% | -7.9% | 653 |
| RETA@2016-05-26 | RETA | 0.071% | -7.9% | 250 |
| MNTA@2004-06-22 | MNTA | -0.068% | 7.6% | 817 |
| OSTK@2004-01-02 | OSTK | 0.063% | -7.1% | 740 |
| CVT@2013-08-09 |  | 0.061% | -6.8% | 89 |
| VECO@2004-01-02 | VECO | -0.055% | 6.1% | 968 |
| CWEI@2004-01-02 |  | 0.053% | -5.9% | 514 |
| BLDP@2004-01-02 | BLDP | 0.051% | -5.7% | 240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00689 | 95.2% | 0.6562% | -7.3% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00888 | 65.4% | 0.5806% | -6.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00572 | 85.3% | 0.4884% | -5.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00375 | 119.6% | -0.4486% | 5.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00321 | 121.7% | -0.3901% | 4.4% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | 0.01199 | 30.9% | 0.3707% | -4.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00400 | -87.3% | 0.3495% | -3.9% | yes |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.01860 | 17.8% | -0.3310% | 3.7% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.01133 | -28.7% | -0.3257% | 3.6% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.01084 | 27.9% | 0.3028% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.07 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **24,488**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
