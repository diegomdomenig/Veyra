# rx_stat_coint

Cointegrated within-SIC2 pairs (Engle-Granger on 252d log price, ADF t <= -3.34, half-life 2-20d, up to 3 pairs per name, re-formed every 21d): minus the mean spread z-score over the name's pairs (revert).

Family B, catalogue idea B*; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.88** |
| Sharpe, gross, unsmoothed | 1.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.96 / 1.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.91 / 1.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 2.99 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.55 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 14.1% |
| cost-model cost a year | 4.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.85% / 0.85% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 34% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.88 | **1.96** | -0.12 | 0.27 | 0.35 |
| unsmoothed (h0) | 1.88 | 1.96 | -0.12 | 0.27 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.31 | -0.02 | -0.04 | 0.04 | 0.16 | -0.28 | -0.39 | -0.04 | -0.27 | 0.16 | 0.24 | 0.16 | 0.17 | -0.05 | 0.34 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 1.88 | -0.07% | 3.45% | 27.3% |
| 2 | 0.37 | 1.47 | 0.68% | 1.77% | 14.1% |
| 5 | 0.32 | 1.21 | 0.57% | 1.37% | 10.9% |
| 10 | 0.35 | 1.12 | 0.63% | 1.17% | 9.2% |
| 20 | 0.16 | 0.75 | 0.31% | 0.86% | 6.9% |
| 40 | -0.08 | 0.37 | -0.16% | 0.64% | 5.1% |
| 60 | -0.10 | 0.29 | -0.21% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.10 | 0.07 | 0.06 | -0.04 | -0.04 | -0.07 | -0.11 | -0.10 | -0.13 | -0.09 | -0.06 | -0.07 | -0.08 | -0.09 | -0.12 | -0.09 | -0.10 | -0.09 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.90 | 4.31 | 1.62 | 4.31 | 1.62 | 3.40 | 2.03 |
| 2013 | 0.41 | 2.42 | -0.90 | 2.42 | -0.90 | 1.82 | -0.02 |
| 2014 | 0.09 | -0.60 | -3.34 | -0.60 | -3.34 | -0.74 | -2.36 |
| 2015 | 0.38 | 1.92 | -0.66 | 1.92 | -0.66 | 1.01 | -0.41 |
| 2016 | 0.30 | 1.60 | -0.72 | 1.60 | -0.72 | 1.29 | -0.06 |
| 2017 | 0.30 | 2.18 | -0.90 | 2.18 | -0.90 | 1.60 | -0.14 |
| 2018 | -0.46 | 0.42 | -2.29 | 0.42 | -2.29 | -0.38 | -1.89 |
| 2019 | 0.31 | 0.92 | -1.72 | 0.92 | -1.72 | 0.71 | -0.73 |
| 2020 | 0.86 | 3.77 | 2.86 | 3.77 | 2.86 | 3.23 | 2.71 |
| 2021 | 0.19 | 1.46 | -0.23 | 1.46 | -0.23 | 1.53 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.88

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.91 (return a year 3.63% against 3.63%).
- Against the market: long side 2.12% a year (Sharpe 0.95), short side 1.51% (Sharpe 0.80; positive = its names lagged the market); long share 58%. Raw: long 10.01%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.79% | 1.74 | 0.27 |
| mid | 10% | 0.36% | 0.32 | 0.32 |
| high | 41% | 1.48% | 1.42 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.087% | -2.4% | 1596 |
| CLR@2007-05-15 | CLR | -0.079% | -2.2% | 2496 |
| OKE@2004-01-02 | OKE | 0.078% | 2.1% | 1257 |
| CRC@2014-12-01 | CRC | 0.070% | 1.9% | 861 |
| GIII@2004-01-02 | GIII | 0.067% | 1.8% | 725 |
| CNK@2007-04-24 | CNK | -0.066% | -1.8% | 588 |
| UNT@2004-01-02 | UNT | 0.065% | 1.8% | 1628 |
| UCO@2004-01-02 | AROC | 0.057% | 1.6% | 332 |
| SPN@2004-01-02 | SPN | 0.056% | 1.5% | 1572 |
| PE@2014-05-23 |  | -0.054% | -1.5% | 1153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00313 | 119.6% | 0.3745% | 1.0% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00684 | -44.4% | 0.3039% | 0.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00336 | 87.3% | -0.2933% | -0.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00441 | -64.1% | -0.2830% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00248 | 108.0% | 0.2683% | 0.7% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.00718 | -35.0% | 0.2511% | 0.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00429 | -52.5% | -0.2252% | -0.6% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00408 | 51.2% | -0.2089% | -0.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.00328 | -63.6% | -0.2089% | -0.6% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00295 | -69.3% | -0.2045% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.10 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **74,727**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
