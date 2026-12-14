# dx_factor_daily_continuation

Style-factor part of the last L sessions' return (continues) minus the stock-specific part (reverts) [L=2, rank].

Family D, catalogue idea X2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.29 |
| IC t-stat (Newey-West, 10 lags) | 5.18 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.70 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 20.8% |
| cost-model cost a year | 4.13% |
| long leg / short leg excess return a year | 0.79% / 0.88% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.30 | 0.08 | -0.15 | -0.05 | 0.14 | -0.35 | -0.43 | -0.12 | -0.17 | 0.14 | 0.23 | 0.11 | 0.20 | -0.08 | 0.41 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.36 | 1.70 | -8.69% | 11.82% | 93.8% |
| 2 | -1.87 | 1.45 | -4.07% | 6.99% | 55.4% |
| 5 | -0.91 | 1.28 | -2.11% | 4.81% | 38.1% |
| 10 | -0.54 | 1.02 | -1.32% | 3.54% | 28.1% |
| 20 | -0.45 | 0.64 | -1.19% | 2.63% | 20.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.13 | 0.06 | 0.04 | 0.00 | 0.13 | 0.30 | 0.21 | -0.01 | -0.16 | -0.10 | 0.08 | -0.02 | -0.09 | -0.05 | 0.12 | -0.06 | -0.09 | -0.14 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.79 | 2.88 | 1.69 |
| 2013 | 0.62 | 1.59 | 0.27 |
| 2014 | 1.02 | -0.48 | -1.44 |
| 2015 | 1.37 | -0.34 | -1.35 |
| 2016 | 0.45 | 2.11 | 1.10 |
| 2017 | 0.53 | -0.07 | -1.31 |
| 2018 | 0.94 | -0.80 | -1.79 |
| 2019 | 0.64 | 0.74 | -0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.62 | 1.17 |
