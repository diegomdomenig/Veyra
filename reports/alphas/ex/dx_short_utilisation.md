# dx_short_utilisation

Minus short interest (shares x price) over the dollar value of 13F holdings (lendable-supply proxy), 10-session mean (THIN: 2018 on only) [n=10, rank].

Family D, catalogue idea S9; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.23 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 12% / 44% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.60 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 1.7% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / -0.32% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 40% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.14 | **-0.23** | -0.16 | 0.14 | 0.18 |
| unsmoothed (h0) | -0.14 | -0.23 | -0.16 | 0.14 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.18 | -0.38 | -0.02 | 0.14 | -0.31 | -0.31 | -0.30 | -0.15 | -0.03 | 0.23 | 0.29 | 0.30 | 0.25 | -0.26 | 0.48 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | -0.14 | -0.61% | 0.22% | 1.7% |
| 2 | -0.31 | -0.18 | -0.65% | 0.17% | 1.4% |
| 5 | -0.32 | -0.20 | -0.66% | 0.16% | 1.2% |
| 10 | -0.34 | -0.22 | -0.69% | 0.14% | 1.1% |
| 20 | -0.36 | -0.24 | -0.71% | 0.13% | 1.1% |
| 40 | -0.37 | -0.25 | -0.71% | 0.13% | 1.0% |
| 60 | -0.37 | -0.25 | -0.70% | 0.13% | 1.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.17 | -0.18 | -0.18 | -0.17 | -0.16 | -0.14 | -0.12 | -0.12 | -0.11 | -0.11 | -0.11 | -0.11 | -0.13 | -0.14 | -0.14 | -0.13 | -0.14 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.66 | -0.74 | -1.16 | -0.74 | -1.16 | -0.74 | -1.16 |
| 2019 | 0.24 | 1.74 | 1.34 | 1.74 | 1.34 | 1.74 | 1.34 |
| 2020 | -1.08 | -1.62 | -1.79 | -1.62 | -1.79 | -1.62 | -1.79 |
| 2021 | 0.95 | 1.23 | 0.99 | 1.23 | 0.99 | 1.23 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.14

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.24% against -0.30%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side -0.32% (Sharpe -0.30; positive = its names lagged the market); long share -6%. Raw: long 3.27%, short -3.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -265% | 0.79% | 0.33 | 0.15 |
| mid | 239% | -0.71% | -0.53 | 0.13 |
| high | 126% | -0.37% | -0.45 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.047% | 15.7% | 1000 |
| AMD@2004-01-02 | AMD | -0.033% | 11.0% | 1000 |
| PRTA@2012-12-21 | PRTA | 0.032% | -10.6% | 1000 |
| ENPH@2012-03-30 | ENPH | -0.031% | 10.3% | 758 |
| TRUP@2014-07-18 | TRUP | -0.025% | 8.6% | 946 |
| TTD@2016-09-21 | TTD | -0.025% | 8.5% | 1000 |
| GME@2004-01-02 | GME | 0.025% | -8.4% | 768 |
| RUN@2015-08-05 | RUN | -0.025% | 8.4% | 1000 |
| TWLO@2016-06-23 | TWLO | -0.025% | 8.3% | 1000 |
| ATKR@2016-06-10 | ATKR | 0.025% | -8.3% | 1000 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00203 | 74.6% | 0.1512% | -5.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00084 | 171.6% | -0.1434% | 4.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00058 | 193.5% | -0.1124% | 3.8% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00145 | 69.6% | 0.1012% | -3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00066 | 146.0% | 0.0970% | -3.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00098 | 98.0% | -0.0965% | 3.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00135 | 68.7% | 0.0927% | -3.1% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00172 | -52.4% | -0.0901% | 3.0% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.00191 | 45.5% | 0.0868% | -2.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00127 | 62.9% | 0.0799% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.17 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **77,849**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
