# r2_fs78_opinc_reclass_shift__down_k10

Downward leg only, recasts first shown in a 10-K.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.50 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 285% / 49% / 115% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0201 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 1.5% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.56 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | 0.43 | 0.46 |
| residual Sharpe after momentum and reversal | 0.49 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.59 |
| rank IC x 100 | -0.14 | 0.25 |
| IC t-stat | -0.54 | 0.84 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.42 |
| Sharpe, gross, best-net half-life | 0.47 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.46 |
| best-net half-life | 40 | 40 |
| style R² | 0.00 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.48 | **0.49** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.43 | 0.44 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.04 | 0.02 | -0.02 | -0.01 | 0.01 | 0.01 | 0.00 | 0.01 | 0.01 | 0.01 | 0.04 | 0.03 | -0.01 | 0.00 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.43 | 0.61% | 0.22% | 1.7% |
| 2 | 0.35 | 0.48 | 0.77% | 0.19% | 1.5% |
| 5 | 0.28 | 0.40 | 0.63% | 0.18% | 1.4% |
| 10 | 0.28 | 0.41 | 0.66% | 0.18% | 1.4% |
| 20 | 0.33 | 0.45 | 0.79% | 0.18% | 1.4% |
| 40 | 0.35 | 0.47 | 0.87% | 0.18% | 1.5% |
| 60 | 0.32 | 0.45 | 0.85% | 0.20% | 1.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.13 | -0.12 | -0.10 | -0.12 | -0.09 | -0.12 | -0.13 | -0.17 | -0.18 | -0.24 | -0.24 | -0.20 | -0.21 | -0.18 | -0.21 | -0.18 | -0.12 | -0.14 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.13 | 0.23 | 0.02 | 0.22 | -0.01 | 0.18 | -0.03 |
| 2014 | 0.65 | 1.85 | 1.67 | 2.30 | 2.08 | 1.33 | 1.19 |
| 2015 | -0.77 | -0.31 | -0.48 | -0.28 | -0.45 | -0.39 | -0.54 |
| 2016 | 0.72 | 0.24 | 0.11 | 0.34 | 0.19 | 0.11 | -0.02 |
| 2017 | -0.15 | 0.95 | 0.79 | 0.94 | 0.77 | 1.22 | 1.08 |
| 2018 | -0.66 | 0.56 | 0.38 | 0.40 | 0.17 | 0.80 | 0.64 |
| 2019 | 2.54 | 1.38 | 1.30 | 0.86 | 0.78 | 0.85 | 0.73 |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.48

- Top 1% of name-days: 285% of the gross P&L (49% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.10% against 1.05%).
- Against the market: long side 0.66% a year (Sharpe 0.29), short side 0.40% (Sharpe 0.35; positive = its names lagged the market); long share 62%. Raw: long 3.08%, short -2.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.78% | 0.60 | 0.12 |
| mid | 50% | 0.53% | 0.37 | 0.12 |
| high | -24% | -0.25% | -0.14 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVN@2004-01-02 | DVN | -0.389% | -36.9% | 739 |
| BEAT@2008-03-19 | BEAT | 0.373% | 35.4% | 446 |
| KITE@2014-06-20 |  | 0.333% | 31.5% | 362 |
| ELLI@2011-04-15 | ELLI | 0.246% | 23.3% | 1001 |
| ENDP@2004-01-02 | ENDP | -0.234% | -22.2% | 1001 |
| MINI@2004-01-02 | MINI | 0.210% | 19.9% | 1001 |
| PNR@2004-01-02 | PNR | 0.190% | 18.0% | 1001 |
| DGI@2009-05-14 |  | 0.160% | 15.2% | 709 |
| TDY@2004-01-02 | TDY | 0.160% | 15.2% | 1001 |
| BYD@2004-01-02 | BYD | 0.160% | 15.2% | 1001 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.04768 | 31.1% | 1.4806% | 14.1% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.03464 | 28.0% | 0.9699% | 9.2% |  |
| 2015-05-01 | ELLI@2011-04-15 | ELLI | 0.04413 | 21.6% | 0.9533% | 9.1% |  |
| 2017-05-18 | LJPC@2004-01-02 | LJPC | 0.03978 | 23.9% | 0.9497% | 9.0% |  |
| 2016-02-29 | ENDP@2004-01-02 | ENDP | 0.04181 | -21.0% | -0.8791% | -8.3% |  |
| 2017-11-07 | TRIP@2011-12-21 | TRIP | 0.03726 | -23.2% | -0.8653% | -8.2% |  |
| 2018-05-25 | FL@2004-01-02 | FL | 0.04046 | 20.2% | 0.8154% | 7.7% |  |
| 2013-07-25 | CROX@2006-02-08 | CROX | 0.03901 | -20.2% | -0.7879% | -7.5% |  |
| 2019-02-07 | VVV@2016-09-23 | VVV | 0.03374 | -20.9% | -0.7038% | -6.7% |  |
| 2018-02-06 | TRIP@2011-12-21 | TRIP | 0.04696 | 14.7% | 0.6882% | 6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 320% of the gross P&L (49% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.97% against 0.93%).
- Against the market: long side 0.59% a year (Sharpe 0.27), short side 0.34% (Sharpe 0.30; positive = its names lagged the market); long share 63%. Raw: long 3.10%, short -2.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.81% | 0.63 | 0.11 |
| mid | 42% | 0.39% | 0.28 | 0.12 |
| high | -30% | -0.28% | -0.16 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVN@2004-01-02 | DVN | -0.406% | -43.7% | 719 |
| BEAT@2008-03-19 | BEAT | 0.334% | 36.0% | 434 |
| KITE@2014-06-20 |  | 0.329% | 35.5% | 358 |
| ELLI@2011-04-15 | ELLI | 0.244% | 26.2% | 977 |
| ENDP@2004-01-02 | ENDP | -0.224% | -24.2% | 977 |
| MINI@2004-01-02 | MINI | 0.210% | 22.7% | 977 |
| SHEN@2004-01-02 | SHEN | 0.188% | 20.2% | 434 |
| PNR@2004-01-02 | PNR | 0.184% | 19.9% | 977 |
| TDY@2004-01-02 | TDY | 0.165% | 17.8% | 977 |
| BYD@2004-01-02 | BYD | 0.162% | 17.5% | 977 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.04770 | 31.1% | 1.4810% | 16.0% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.03464 | 28.0% | 0.9700% | 10.5% |  |
| 2017-05-18 | LJPC@2004-01-02 | LJPC | 0.03980 | 23.9% | 0.9502% | 10.2% |  |
| 2015-05-01 | ELLI@2011-04-15 | ELLI | 0.04366 | 21.6% | 0.9431% | 10.2% |  |
| 2016-02-29 | ENDP@2004-01-02 | ENDP | 0.04441 | -21.0% | -0.9337% | -10.1% |  |
| 2017-11-07 | TRIP@2011-12-21 | TRIP | 0.03736 | -23.2% | -0.8676% | -9.4% |  |
| 2013-07-25 | CROX@2006-02-08 | CROX | 0.03903 | -20.2% | -0.7884% | -8.5% |  |
| 2018-05-25 | FL@2004-01-02 | FL | 0.03826 | 20.2% | 0.7712% | 8.3% |  |
| 2019-02-07 | VVV@2016-09-23 | VVV | 0.03612 | -20.9% | -0.7534% | -8.1% |  |
| 2018-02-06 | TRIP@2011-12-21 | TRIP | 0.04696 | 14.7% | 0.6882% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.29 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **40,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
