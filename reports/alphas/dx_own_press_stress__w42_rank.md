# dx_own_press_stress__w42_rank

Holder pressure (parent formula, 42-session, orthogonalised) traded only when the known VIX is above its trailing 252-session median, zero otherwise [w=42, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.32 |
| Sharpe, gross, best half-life | 1.07 |
| **Sharpe, net of 5 bps/side** | **0.64** |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year | 1.21% / 0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | 0.00 | -0.00 | -0.00 | 0.01 | 0.03 | 0.08 | -0.06 | -0.02 | 0.00 | -0.06 | -0.08 | -0.08 | 0.05 | 0.03 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 1.32 | -0.67% | 2.40% | 19.1% |
| 2 | -0.26 | 0.02 | -1.62% | 1.51% | 12.0% |
| 5 | -0.27 | -0.00 | -1.21% | 0.96% | 7.6% |
| 10 | 0.16 | 0.55 | 0.39% | 0.72% | 5.7% |
| 20 | 0.64 | 1.07 | 1.22% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.66 | 0.51 | 0.34 | 0.38 | 0.35 | 0.37 | 0.20 | 0.29 | 0.25 | 0.11 | 0.03 | 0.07 | -0.13 | -0.09 | -0.07 | -0.23 | -0.38 | -0.19 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.33 | 0.09 | -0.31 |
| 2013 | 0.13 | 0.76 | 0.30 |
| 2014 | 1.11 | 0.84 | 0.31 |
| 2015 | 0.42 | 0.25 | -0.18 |
| 2016 | 1.78 | 1.79 | 1.44 |
| 2017 | 1.30 | 2.12 | 1.64 |
| 2018 | 0.79 | 0.96 | 0.56 |
| 2019 | 0.19 | 1.72 | 1.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.93 | 0.53 |
