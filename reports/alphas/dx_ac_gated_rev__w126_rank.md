# dx_ac_gated_rev__w126_rank

Conditioner K19: minus today's industry-relative return x the negative part of its W-session first-order autocorrelation [W=126, rank].

Family D, catalogue idea K19; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, best half-life | 1.12 |
| **Sharpe, net of 5 bps/side** | **-0.68** |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.58 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 30.0% |
| cost-model cost a year | 5.79% |
| long leg / short leg excess return a year | 1.32% / 1.19% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.24 | 0.02 | -0.08 | -0.04 | 0.10 | -0.42 | -0.42 | -0.18 | -0.12 | 0.13 | 0.20 | 0.16 | 0.20 | -0.10 | 0.40 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.80 | 1.01 | -13.50% | 15.00% | 119.1% |
| 2 | -3.83 | 1.44 | -7.74% | 10.40% | 82.5% |
| 5 | -2.13 | 1.46 | -4.43% | 7.21% | 57.2% |
| 10 | -1.18 | 1.41 | -2.51% | 5.25% | 41.7% |
| 20 | -0.68 | 1.12 | -1.52% | 3.78% | 30.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.08 | 0.10 | 0.08 | -0.10 | 0.01 | 0.09 | -0.03 | 0.05 | -0.06 | 0.06 | 0.06 | -0.01 | 0.04 | -0.06 | -0.00 | 0.12 | 0.19 | -0.09 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 1.47 | -0.48 |
| 2013 | 0.62 | 1.62 | -0.82 |
| 2014 | 0.99 | 0.16 | -1.66 |
| 2015 | 0.94 | -0.06 | -1.57 |
| 2016 | 0.37 | 2.08 | 0.32 |
| 2017 | 0.30 | 1.19 | -0.71 |
| 2018 | 0.62 | 0.84 | -0.94 |
| 2019 | 0.54 | 1.96 | 0.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.70 | 0.66 |
