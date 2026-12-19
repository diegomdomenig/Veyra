# r2_an34_pt_against_price__g10

As main with |gapP| >= 0.10 (a larger move against the target).

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 14% / -3% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0103 / 2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | 2.22% |
| daily turnover | 8.7% |
| cost-model cost a year | 12.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 1.82% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.53.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.09 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.52 | 0.09 |
| residual Sharpe after momentum and reversal | 0.48 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.15 |
| rank IC x 100 | 0.10 | 0.00 |
| IC t-stat | 1.48 | 0.05 |
| P&L t-stat, gross, unsmoothed | 1.58 | 0.29 |
| Sharpe, gross, best-net half-life | 0.52 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.01 |
| best-net half-life | 0 | 10 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.48** | 0.12 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.52 | 0.48 | 0.12 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.02 | 0.10 | -0.01 | 0.01 | -0.00 | 0.08 | -0.03 | 0.08 | -0.03 | -0.06 | -0.03 | -0.04 | -0.03 | 0.05 | 0.02 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.52 | 2.22% | 1.09% | 8.7% |
| 2 | -0.02 | 0.12 | -0.10% | 0.81% | 6.4% |
| 5 | -0.03 | 0.09 | -0.17% | 0.66% | 5.2% |
| 10 | 0.08 | 0.19 | 0.49% | 0.55% | 4.4% |
| 20 | 0.02 | 0.12 | 0.12% | 0.46% | 3.6% |
| 40 | 0.22 | 0.31 | 1.37% | 0.43% | 3.4% |
| 60 | -0.02 | 0.08 | -0.11% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.04 | 0.00 | -0.04 | -0.04 | -0.03 | 0.00 | 0.00 | -0.05 | -0.06 | -0.05 | -0.05 | 0.00 | 0.01 | 0.03 | 0.02 | -0.02 | 0.03 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.57 | 1.43 | 1.57 | 1.43 | 1.57 | 1.43 |
| 2013 | 0.17 | 1.28 | 1.03 | 1.28 | 1.03 | 1.28 | 1.03 |
| 2014 | 0.29 | 0.38 | 0.10 | 0.38 | 0.10 | 0.38 | 0.10 |
| 2015 | -0.82 | -0.18 | -0.23 | -0.18 | -0.23 | -0.18 | -0.23 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.36 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | -0.01 | -0.18 | -0.42 | -0.18 | -0.42 | -0.18 | -0.42 |
| 2020 | 0.23 | 1.50 | 1.20 | 1.50 | 1.20 | 1.50 | 1.20 |
| 2021 | 0.03 | 0.14 | -0.10 | 0.14 | -0.10 | 0.14 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -28% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 3.76% against 3.41%).
- Against the market: long side 1.58% a year (Sharpe 0.26), short side 1.82% (Sharpe 0.36; positive = its names lagged the market); long share 47%. Raw: long 7.11%, short -3.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.06% | 0.02 | 0.06 |
| mid | 43% | 1.47% | 0.30 | 0.13 |
| high | 55% | 1.87% | 0.41 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.585% | 17.2% | 120 |
| TDCw@2007-09-12 | TDC | -0.578% | -17.0% | 116 |
| CNCE@2014-02-13 | CNCE | -0.555% | -16.3% | 42 |
| HAQ.U@2005-07-29 | ALT | -0.485% | -14.2% | 52 |
| IPOA@2017-09-29 | SPCE | 0.483% | 14.2% | 37 |
| MTDR@2012-02-02 | MTDR | 0.465% | 13.6% | 80 |
| RIMM@2004-01-02 | BBRY | -0.410% | -12.0% | 95 |
| ARCT@2017-11-16 | ARCT | -0.408% | -12.0% | 42 |
| ACOM@2009-11-05 | ACOM | 0.406% | 11.9% | 32 |
| TRGP@2010-12-07 | TRGP | 0.395% | 11.6% | 91 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.05072 | -89.9% | -4.5578% | -13.4% | yes |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.10263 | -38.1% | -3.9050% | -11.5% |  |
| 2019-09-27 | CNCE@2014-02-13 | CNCE | 0.09036 | -36.7% | -3.3143% | -9.7% |  |
| 2015-09-21 | TTPH@2013-03-20 | TTPH | -0.22773 | -13.5% | 3.0691% | 9.0% |  |
| 2021-02-05 | TDCw@2007-09-12 | TDC | -0.07634 | 37.1% | -2.8305% | -8.3% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.04355 | 61.9% | 2.6959% | 7.9% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.08802 | 29.6% | 2.6061% | 7.7% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | -0.07475 | -34.0% | 2.5425% | 7.5% |  |
| 2012-01-05 | ACOM@2009-11-05 | ACOM | 0.12282 | 20.1% | 2.4704% | 7.3% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.04745 | -48.2% | -2.2882% | -6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.18 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **91,975**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
