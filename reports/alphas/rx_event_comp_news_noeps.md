# rx_event_comp_news_noeps

rx_event_comp_news without the EPS-surprise leg (Benzinga actual/estimate come from a latest snapshot, so may carry revisions): news-peer earnings-day returns and peer guidance.

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.14 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, best half-life | 1.07 |
| **Sharpe, net of 5 bps/side** | **0.56** |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | 0.84% / 0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | -0.04 | 0.08 | 0.03 | -0.05 | 0.41 | 0.03 | 0.16 | 0.15 | -0.17 | -0.20 | -0.10 | -0.11 | 0.07 | 0.25 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 1.12 | 0.08% | 1.09% | 8.6% |
| 2 | 0.39 | 1.11 | 0.50% | 0.67% | 5.3% |
| 5 | 0.52 | 1.11 | 0.67% | 0.52% | 4.2% |
| 10 | 0.56 | 1.07 | 0.73% | 0.43% | 3.5% |
| 20 | 0.55 | 1.00 | 0.74% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.33 | 0.31 | 0.31 | 0.32 | 0.33 | 0.35 | 0.33 | 0.32 | 0.31 | 0.33 | 0.33 | 0.31 | 0.32 | 0.31 | 0.28 | 0.29 | 0.29 | 0.30 | 0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 1.65 | 1.14 |
| 2013 | 0.21 | 1.18 | 0.52 |
| 2014 | 0.41 | 1.79 | 1.19 |
| 2015 | 0.74 | 1.41 | 0.96 |
| 2016 | 0.01 | 0.11 | -0.35 |
| 2017 | -0.05 | 0.85 | 0.31 |
| 2018 | 0.45 | 1.44 | 0.95 |
| 2019 | 0.42 | 0.36 | -0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.42 | 0.21 |
