# r2_fl31_voluntary_disclosure_abnormal__sil_v801

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last other-events 8-K (items within 8.01, 9.01) / its median gap between other-events 8-K (items within 8.01, 9.01)s over the 480 sessions to that filing, 5), for firms with 6+ other-events 8-K (items within 8.01, 9.01)s on rows t-504 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.78 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 20% / 23% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 1.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.79 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.38 |
| residual Sharpe after momentum and reversal | 0.78 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.66 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 1.64 | 1.46 |
| P&L t-stat, gross, unsmoothed | 1.40 | 1.31 |
| Sharpe, gross, best-net half-life | 0.83 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.83 | **0.78** | 0.05 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.42 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.06 | -0.08 | 0.12 | -0.16 | 0.08 | -0.06 | 0.07 | 0.03 | -0.01 | -0.05 | 0.04 | -0.12 | -0.03 | 0.07 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.41 | -0.60% | 1.38% | 10.9% |
| 2 | 0.08 | 0.56 | 0.19% | 0.92% | 7.3% |
| 5 | 0.20 | 0.62 | 0.47% | 0.75% | 5.9% |
| 10 | 0.31 | 0.68 | 0.74% | 0.62% | 4.9% |
| 20 | 0.44 | 0.76 | 1.05% | 0.50% | 4.0% |
| 40 | 0.54 | 0.81 | 1.29% | 0.41% | 3.3% |
| 60 | 0.57 | 0.83 | 1.38% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.09 | 0.10 | 0.11 | 0.11 | 0.13 | 0.12 | 0.10 | 0.12 | 0.14 | 0.14 | 0.15 | 0.16 | 0.12 | 0.12 | 0.14 | 0.11 | 0.11 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.55 | 0.29 | -0.72 | -1.53 | 0.55 | 0.29 |
| 2013 | -0.02 | 0.15 | -0.20 | -0.53 | -1.41 | 0.15 | -0.20 |
| 2014 | 0.05 | 0.42 | 0.16 | -0.60 | -1.55 | 0.42 | 0.16 |
| 2015 | 0.10 | 1.68 | 1.41 | 1.71 | 1.03 | 1.68 | 1.41 |
| 2016 | 0.05 | 2.04 | 1.80 | 1.09 | 0.50 | 2.04 | 1.80 |
| 2017 | -0.09 | -0.53 | -0.82 | -1.00 | -1.69 | -0.53 | -0.82 |
| 2018 | 0.17 | 1.35 | 1.08 | 1.00 | 0.40 | 1.35 | 1.08 |
| 2019 | 0.17 | 0.75 | 0.49 | 0.46 | -0.14 | 0.75 | 0.49 |
| 2020 | -0.03 | 0.17 | -0.06 | 0.46 | -0.01 | 0.17 | -0.06 |
| 2021 | 0.19 | 1.43 | 1.19 | 1.35 | 0.74 | 1.43 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.83

- Top 1% of name-days: 38% of the gross P&L (20% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.54% against 2.00%).
- Against the market: long side 0.35% a year (Sharpe 0.19), short side 1.64% (Sharpe 0.77; positive = its names lagged the market); long share 18%. Raw: long 8.22%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.44% | 0.94 | 0.28 |
| mid | 17% | 0.35% | 0.20 | 0.30 |
| high | 11% | 0.22% | 0.15 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.154% | 7.7% | 695 |
| ENDP@2004-01-02 | ENDP | 0.124% | 6.2% | 1886 |
| ARRY@2004-01-02 |  | -0.112% | -5.6% | 1023 |
| ESPR@2013-06-26 | ESPR | 0.110% | 5.5% | 1609 |
| IMMU@2004-01-02 |  | -0.108% | -5.4% | 926 |
| ZONA@2004-01-02 | RPRX | 0.099% | 5.0% | 674 |
| STRP@2013-08-01 |  | 0.099% | 5.0% | 564 |
| CATS@2017-04-26 | OTRK | 0.099% | 5.0% | 315 |
| TDSC@2004-01-02 | DDD | 0.098% | 4.9% | 2434 |
| FD@2004-01-02 | M | -0.094% | -4.7% | 422 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00504 | 295.4% | 1.4898% | 7.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00540 | 199.7% | 1.0787% | 5.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00830 | 92.5% | -0.7676% | -3.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00670 | 86.9% | 0.5824% | 2.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00859 | -62.9% | 0.5404% | 2.7% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00876 | 58.6% | -0.5132% | -2.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00618 | 83.0% | 0.5129% | 2.6% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | -0.00942 | -50.2% | 0.4726% | 2.4% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00824 | 56.9% | -0.4695% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00231 | 193.5% | -0.4467% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 0% of the gross P&L (12% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.75% against 1.03%).
- Against the market: long side -0.33% a year (Sharpe -0.15), short side 1.37% (Sharpe 0.62; positive = its names lagged the market); long share -31%. Raw: long 7.53%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 1.31% | 0.80 | 0.27 |
| mid | -12% | -0.13% | -0.08 | 0.29 |
| high | -16% | -0.16% | -0.11 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.203% | 19.8% | 583 |
| NLNK@2011-11-11 | NLNK | -0.166% | -16.2% | 1049 |
| SAGE@2014-07-18 | SAGE | 0.139% | 13.6% | 1130 |
| ITCI@2014-01-31 | ITCI | -0.124% | -12.1% | 1595 |
| OSTK@2004-01-02 | OSTK | 0.110% | 10.8% | 676 |
| MNTA@2004-06-22 | MNTA | 0.110% | 10.7% | 211 |
| BCRX@2004-01-02 | BCRX | 0.105% | 10.3% | 974 |
| ZONA@2004-01-02 | RPRX | 0.105% | 10.2% | 674 |
| CTL@2004-01-02 | LUMN | 0.103% | 10.1% | 2462 |
| ZGNX@2010-11-23 | ZGNX | -0.103% | -10.0% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00837 | 230.9% | 1.9333% | 18.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00510 | 193.5% | -0.9861% | -9.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00456 | 172.2% | -0.7846% | -7.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00284 | 199.7% | 0.5676% | 5.5% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00896 | 56.9% | -0.5105% | -5.0% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00677 | 71.9% | 0.4867% | 4.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00709 | 67.6% | 0.4796% | 4.7% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00576 | 81.6% | 0.4701% | 4.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00463 | 99.8% | 0.4617% | 4.5% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00689 | -64.7% | -0.4457% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.04 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **32,860**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
