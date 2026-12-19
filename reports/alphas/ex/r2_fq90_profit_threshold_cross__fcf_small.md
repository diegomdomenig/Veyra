# r2_fq90_profit_threshold_cross__fcf_small

Free-cash-flow crossing, events outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.18 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -158% / 37% / -40% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 6.7% |
| cost-model cost a year | 5.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / -0.14% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.14 |
| residual Sharpe after momentum and reversal | 0.18 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.14 |
| rank IC x 100 | 0.16 | -0.22 |
| IC t-stat | 1.23 | -1.46 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.43 |
| Sharpe, gross, best-net half-life | 0.31 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.06 |
| best-net half-life | 0 | 0 |
| style R² | 0.16 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.18** | 0.32 | 0.02 | 0.12 |
| unsmoothed (h0) | 0.31 | 0.18 | 0.32 | 0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | 0.11 | 0.01 | -0.06 | 0.10 | 0.32 | -0.01 | 0.06 | 0.03 | -0.17 | -0.17 | -0.08 | -0.10 | 0.25 | 0.16 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.31 | 0.27% | 0.84% | 6.7% |
| 2 | -0.06 | 0.13 | -0.25% | 0.59% | 4.7% |
| 5 | -0.09 | 0.09 | -0.35% | 0.51% | 4.1% |
| 10 | -0.18 | -0.01 | -0.72% | 0.45% | 3.6% |
| 20 | -0.25 | -0.09 | -0.99% | 0.41% | 3.3% |
| 40 | -0.28 | -0.12 | -1.03% | 0.38% | 3.0% |
| 60 | -0.29 | -0.12 | -0.99% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.20 | 0.16 | 0.16 | 0.21 | 0.15 | 0.09 | 0.14 | 0.11 | 0.17 | 0.16 | 0.09 | 0.11 | 0.10 | 0.03 | 0.03 | 0.08 | 0.03 | 0.07 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.08 | 3.71 | 3.42 | 3.71 | 3.42 | 3.71 | 3.42 |
| 2014 | -0.54 | 2.00 | 1.64 | 2.00 | 1.64 | 2.00 | 1.64 |
| 2015 | 0.54 | -0.69 | -0.99 | -0.69 | -0.99 | -0.69 | -0.99 |
| 2016 | 0.50 | -0.49 | -0.75 | -0.49 | -0.75 | -0.49 | -0.75 |
| 2017 | -0.33 | 0.53 | 0.23 | 0.53 | 0.23 | 0.53 | 0.23 |
| 2018 | -0.02 | 0.58 | 0.29 | 0.58 | 0.29 | 0.58 | 0.29 |
| 2019 | 0.41 | 0.48 | 0.22 | 0.48 | 0.22 | 0.48 | 0.22 |
| 2020 | -0.21 | -0.63 | -0.83 | -0.63 | -0.83 | -0.63 | -0.83 |
| 2021 | 0.95 | -0.02 | -0.33 | -0.02 | -0.33 | -0.02 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: -158% of the gross P&L (37% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.34% against 1.32%).
- Against the market: long side 1.49% a year (Sharpe 0.45), short side -0.14% (Sharpe -0.03; positive = its names lagged the market); long share 111%. Raw: long 8.51%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | 1.63% | 0.51 | 0.55 |
| mid | -12% | -0.15% | -0.06 | 0.29 |
| high | -12% | -0.16% | -0.13 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.419% | -31.7% | 918 |
| TWGP@2004-10-21 | TWGP | 0.200% | 15.1% | 170 |
| AEGR@2010-10-22 | AEGR | -0.173% | -13.1% | 713 |
| RRR@2016-04-27 | RRR | 0.159% | 12.0% | 1151 |
| BOBE@2004-01-02 |  | -0.156% | -11.8% | 1226 |
| ZIOP@2006-09-22 | ZIOP | -0.146% | -11.0% | 619 |
| WTFC@2004-01-02 | WTFC | -0.145% | -11.0% | 1046 |
| PRTY@2015-04-16 | PRTY | 0.145% | 10.9% | 763 |
| UNT@2004-01-02 | UNT | 0.142% | 10.8% | 1337 |
| ARGN@2004-01-02 | THRM | -0.141% | -10.7% | 2200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01711 | 81.1% | -1.3870% | -10.5% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.01753 | 59.8% | -1.0482% | -7.9% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.01380 | -72.3% | 0.9977% | 7.5% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.01435 | -67.2% | 0.9644% | 7.3% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | 0.02355 | 37.7% | 0.8872% | 6.7% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.01468 | 58.6% | -0.8601% | -6.5% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01454 | -58.7% | 0.8534% | 6.5% |  |
| 2014-02-19 | ZLC@2004-01-02 | ZLC | 0.02107 | 40.3% | 0.8492% | 6.4% |  |
| 2020-03-27 | CRC@2014-12-01 | CRC | 0.01778 | -46.6% | -0.8280% | -6.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00778 | 103.9% | -0.8085% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.18 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **91,499**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
