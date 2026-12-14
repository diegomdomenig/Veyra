# dx_cfo_surprise_late10q__h80_rank

EA15 (seasonal CFO surprise over its own std, from the session the 10-Q/10-K value is available, held h) kept only when the earnings release came more than 3 sessions earlier, i.e. the cash-flow statement is new information (catalogue section 4, interaction 5) [h=80, rank].

Family D, catalogue idea EA15x4.5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 1.19% / -0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.02 | 0.02 | 0.01 | 0.02 | 0.29 | 0.04 | 0.16 | -0.01 | -0.15 | -0.18 | -0.03 | -0.18 | 0.18 | 0.14 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.31 | -0.46% | 0.59% | 4.7% |
| 2 | -0.35 | 0.25 | -0.42% | 0.47% | 3.8% |
| 5 | -0.30 | 0.26 | -0.37% | 0.44% | 3.5% |
| 10 | -0.21 | 0.32 | -0.26% | 0.41% | 3.2% |
| 20 | -0.06 | 0.43 | -0.07% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.06 | 0.05 | 0.04 | 0.04 | 0.05 | 0.07 | 0.10 | 0.09 | 0.09 | 0.11 | 0.09 | 0.08 | 0.06 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 1.03 | 0.55 |
| 2013 | -0.67 | -2.79 | -3.36 |
| 2014 | 0.06 | 1.84 | 1.33 |
| 2015 | 0.39 | 1.63 | 1.16 |
| 2016 | 0.20 | -0.26 | -0.74 |
| 2017 | 0.19 | 0.87 | 0.40 |
| 2018 | 0.23 | 0.30 | -0.17 |
| 2019 | 0.05 | 0.42 | -0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.01 | 0.12 |
