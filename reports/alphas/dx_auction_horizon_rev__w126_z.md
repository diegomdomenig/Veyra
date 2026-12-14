# dx_auction_horizon_rev__w126_z

Conditioner K16: industry-relative reversal on a 1-day clock for low closing-auction share and a 5-day clock for high (share averaged over the W sessions before today) [W=126, z].

Family D, catalogue idea K16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 3.55 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, best half-life | 0.83 |
| **Sharpe, net of 5 bps/side** | **0.14** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 15.6% |
| cost-model cost a year | 3.26% |
| long leg / short leg excess return a year | 1.54% / 1.14% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.33 | 0.04 | -0.15 | -0.05 | 0.13 | -0.49 | -0.47 | -0.20 | -0.14 | 0.17 | 0.27 | 0.17 | 0.23 | -0.11 | 0.56 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.05 | 0.59 | -12.24% | 13.76% | 109.2% |
| 2 | -1.25 | 0.88 | -3.58% | 5.85% | 46.4% |
| 5 | -0.32 | 1.08 | -0.91% | 3.75% | 29.8% |
| 10 | 0.08 | 1.06 | 0.23% | 2.69% | 21.4% |
| 20 | 0.14 | 0.83 | 0.46% | 1.97% | 15.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.13 | 0.12 | 0.23 | 0.03 | 0.13 | 0.23 | 0.21 | 0.10 | 0.08 | 0.03 | -0.00 | 0.05 | 0.07 | -0.13 | 0.05 | 0.16 | 0.07 | -0.13 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.40 | 2.24 | 1.46 |
| 2013 | 0.68 | 1.46 | 0.49 |
| 2014 | 1.06 | -0.50 | -1.12 |
| 2015 | 1.02 | -0.48 | -1.02 |
| 2016 | 0.27 | 2.20 | 1.50 |
| 2017 | 0.62 | 0.36 | -0.38 |
| 2018 | 0.77 | 0.37 | -0.34 |
| 2019 | 0.35 | 1.67 | 1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.60 | 1.10 |
