# r2_pr17_predicted_jump_premium__mag

Main score times the mean |e| / iv_63 of the matched past events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 257% / 31% / 41% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.26 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.38 |
| residual Sharpe after momentum and reversal | 0.50 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.32 |
| rank IC x 100 | 0.21 | -0.00 |
| IC t-stat | 1.31 | -0.01 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.16 |
| Sharpe, gross, best-net half-life | -0.11 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.61 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.50** | 0.01 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.50 | 0.01 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | -0.14 | 0.09 | -0.04 | 0.05 | -0.04 | -0.03 | -0.10 | 0.11 | 0.03 | 0.02 | 0.19 | 0.09 | -0.07 | 0.09 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.47 | -3.32% | 4.30% | 34.1% |
| 2 | -1.04 | 0.20 | -2.42% | 2.64% | 21.0% |
| 5 | -1.10 | -0.01 | -2.10% | 1.83% | 14.5% |
| 10 | -1.19 | -0.20 | -1.86% | 1.30% | 10.3% |
| 20 | -1.09 | -0.22 | -1.44% | 0.90% | 7.1% |
| 40 | -0.85 | -0.14 | -1.06% | 0.63% | 5.0% |
| 60 | -0.72 | -0.11 | -0.91% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.15 | 0.11 | 0.09 | 0.14 | 0.03 | -0.05 | -0.14 | -0.15 | -0.08 | -0.01 | -0.12 | 0.00 | 0.03 | 0.03 | 0.10 | 0.04 | 0.04 | 0.05 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 1.05 | -0.93 | 1.05 | -0.93 | -0.37 | -0.98 |
| 2013 | 0.13 | 0.76 | -1.47 | 0.76 | -1.47 | -0.07 | -0.78 |
| 2014 | 0.67 | 2.71 | 0.30 | 2.71 | 0.30 | 0.39 | -0.29 |
| 2015 | 1.04 | 1.21 | -0.74 | 1.21 | -0.74 | 0.95 | 0.37 |
| 2016 | 0.28 | 1.83 | 0.10 | 1.83 | 0.10 | 1.43 | 0.81 |
| 2017 | 0.12 | 0.08 | -1.81 | 0.08 | -1.81 | -0.50 | -1.22 |
| 2018 | -0.71 | 0.12 | -1.92 | 0.12 | -1.92 | -1.27 | -1.97 |
| 2019 | 0.28 | 0.11 | -1.69 | 0.11 | -1.69 | -0.92 | -1.66 |
| 2020 | -0.46 | 0.74 | -0.51 | 0.74 | -0.51 | -1.16 | -1.67 |
| 2021 | 0.29 | -2.20 | -3.56 | -2.20 | -3.56 | 0.37 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 257% of the gross P&L (31% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.09% against 1.23%).
- Against the market: long side 0.86% a year (Sharpe 0.30), short side 0.38% (Sharpe 0.28; positive = its names lagged the market); long share 69%. Raw: long 8.71%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.12% | -0.06 | 0.31 |
| mid | 62% | 0.77% | 0.47 | 0.33 |
| high | 47% | 0.58% | 0.37 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.149% | 12.1% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.134% | 10.9% | 405 |
| ATU@2004-01-02 | EPAC | -0.131% | -10.6% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.128% | 10.4% | 379 |
| FSLR@2006-11-17 | FSLR | 0.125% | 10.1% | 2517 |
| WVE@2015-11-11 | WVE | 0.121% | 9.9% | 449 |
| RAD@2004-01-02 | RAD | -0.113% | -9.2% | 1305 |
| PLAY@2014-10-10 | PLAY | -0.097% | -7.9% | 1391 |
| SGH@2017-05-24 | SGH | 0.092% | 7.5% | 720 |
| STZ@2004-01-02 | STZ | 0.092% | 7.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00863 | 121.7% | 1.0493% | 8.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00791 | 124.5% | 0.9850% | 8.0% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01604 | 58.7% | 0.9409% | 7.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00919 | 84.4% | 0.7752% | 6.3% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01099 | -69.2% | -0.7602% | -6.2% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.01150 | -58.3% | -0.6703% | -5.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01137 | 52.7% | 0.5991% | 4.9% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.01060 | 52.8% | 0.5595% | 4.6% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00746 | 72.9% | 0.5434% | 4.4% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.01330 | 40.7% | 0.5408% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.15 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **7,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
