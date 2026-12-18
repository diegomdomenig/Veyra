# r2_fs78_opinc_reclass_shift__down_w504

Downward leg only, events of the last 504 sessions.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.38 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.44 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 383% / 43% / 128% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0111 / 2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 2.4% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.90% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.36 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.38 | 0.36 |
| residual Sharpe after momentum and reversal | 0.38 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.41 |
| rank IC x 100 | 0.26 | 0.31 |
| IC t-stat | 1.40 | 1.84 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.07 |
| Sharpe, gross, best-net half-life | 0.39 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.23 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.39 | **0.38** | 0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.38 | 0.37 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | 0.03 | -0.01 | -0.03 | 0.03 | 0.04 | 0.02 | -0.01 | 0.02 | -0.01 | 0.02 | 0.06 | 0.04 | -0.01 | 0.02 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.38 | 0.66% | 0.34% | 2.7% |
| 2 | 0.23 | 0.39 | 0.74% | 0.31% | 2.4% |
| 5 | 0.20 | 0.36 | 0.66% | 0.30% | 2.3% |
| 10 | 0.18 | 0.33 | 0.57% | 0.29% | 2.3% |
| 20 | 0.18 | 0.33 | 0.57% | 0.28% | 2.3% |
| 40 | 0.16 | 0.31 | 0.49% | 0.28% | 2.2% |
| 60 | 0.13 | 0.29 | 0.41% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.28 | 0.30 | 0.30 | 0.30 | 0.29 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.25 | 0.28 | 0.28 | 0.29 | 0.31 | 0.32 | 0.33 | 0.31 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.66 | 0.20 | -0.06 | 0.23 | -0.05 | 0.20 | -0.06 |
| 2014 | 0.15 | 1.20 | 0.97 | 1.21 | 0.96 | 1.20 | 0.97 |
| 2015 | -0.75 | 0.19 | -0.04 | 0.13 | -0.11 | 0.19 | -0.04 |
| 2016 | 0.08 | 1.26 | 1.06 | 1.32 | 1.10 | 1.26 | 1.06 |
| 2017 | -0.05 | 1.06 | 0.86 | 1.02 | 0.80 | 1.06 | 0.86 |
| 2018 | -0.56 | 0.06 | -0.13 | 0.07 | -0.13 | 0.06 | -0.13 |
| 2019 | 0.77 | 0.52 | 0.36 | 0.58 | 0.41 | 0.52 | 0.36 |
| 2020 | 0.54 | 1.30 | 1.15 | 1.20 | 1.04 | 1.30 | 1.15 |
| 2021 | 1.57 | -1.21 | -1.34 | -1.23 | -1.37 | -1.21 | -1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.39

- Top 1% of name-days: 383% of the gross P&L (43% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.39% against 1.27%).
- Against the market: long side 0.34% a year (Sharpe 0.10), short side 0.90% (Sharpe 0.52; positive = its names lagged the market); long share 27%. Raw: long 7.04%, short -5.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.13% | 0.06 | 0.29 |
| mid | 106% | 1.34% | 0.63 | 0.29 |
| high | -16% | -0.20% | -0.10 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.623% | 49.2% | 336 |
| COHU@2004-01-02 | COHU | 0.356% | 28.1% | 775 |
| DAR@2004-01-02 | DAR | 0.351% | 27.7% | 2228 |
| EB@2018-09-20 | EB | 0.299% | 23.6% | 568 |
| ENDP@2004-01-02 | ENDP | -0.266% | -21.0% | 1638 |
| SGMS@2004-01-02 | SGMS | 0.251% | 19.8% | 2228 |
| MWK@2019-06-12 | ATER | -0.249% | -19.7% | 169 |
| PH@2004-01-02 | PH | 0.247% | 19.5% | 2228 |
| AQUA@2017-11-02 | AQUA | 0.247% | 19.5% | 769 |
| TLRY@2018-07-19 | TLRY | -0.237% | -18.7% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.02297 | 54.5% | 1.2510% | 9.9% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.02524 | 48.3% | 1.2189% | 9.6% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | 0.01957 | 52.4% | 1.0247% | 8.1% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | 0.01983 | 47.2% | 0.9363% | 7.4% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.01820 | -50.2% | -0.9132% | -7.2% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.02569 | 32.2% | 0.8276% | 6.5% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.01917 | -42.8% | -0.8196% | -6.5% |  |
| 2021-01-26 | BLNK@2018-02-14 | BLNK | 0.02458 | 32.5% | 0.7979% | 6.3% |  |
| 2019-11-05 | MYGN@2004-01-02 | MYGN | 0.01956 | -40.4% | -0.7895% | -6.2% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | 0.01841 | -42.6% | -0.7840% | -6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 390% of the gross P&L (44% of the absolute contributions); top 10 names: 133%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.35% against 1.23%).
- Against the market: long side 0.32% a year (Sharpe 0.09), short side 0.89% (Sharpe 0.51; positive = its names lagged the market); long share 26%. Raw: long 7.02%, short -5.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.09% | 0.04 | 0.29 |
| mid | 107% | 1.31% | 0.62 | 0.29 |
| high | -14% | -0.17% | -0.08 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.637% | 52.0% | 336 |
| DAR@2004-01-02 | DAR | 0.363% | 29.6% | 2228 |
| COHU@2004-01-02 | COHU | 0.348% | 28.4% | 775 |
| EB@2018-09-20 | EB | 0.283% | 23.1% | 568 |
| SGMS@2004-01-02 | SGMS | 0.257% | 20.9% | 2228 |
| MWK@2019-06-12 | ATER | -0.254% | -20.7% | 169 |
| ENDP@2004-01-02 | ENDP | -0.252% | -20.5% | 1638 |
| AQUA@2017-11-02 | AQUA | 0.245% | 20.0% | 769 |
| PH@2004-01-02 | PH | 0.243% | 19.8% | 2228 |
| TLRY@2018-07-19 | TLRY | -0.241% | -19.7% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.02267 | 54.5% | 1.2346% | 10.1% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.02522 | 48.3% | 1.2183% | 9.9% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | 0.01958 | 52.4% | 1.0254% | 8.4% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | 0.01976 | 47.2% | 0.9328% | 7.6% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.01820 | -50.2% | -0.9132% | -7.5% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01985 | -45.8% | -0.9100% | -7.4% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.02507 | 32.2% | 0.8076% | 6.6% |  |
| 2021-01-26 | BLNK@2018-02-14 | BLNK | 0.02458 | 32.5% | 0.7980% | 6.5% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.01859 | -42.8% | -0.7948% | -6.5% |  |
| 2019-11-05 | MYGN@2004-01-02 | MYGN | 0.01956 | -40.4% | -0.7897% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.03 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **40,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
