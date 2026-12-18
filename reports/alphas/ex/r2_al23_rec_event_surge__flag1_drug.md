# r2_al23_rec_event_surge__flag1_drug

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; drug recall events only, class-weighted, trailing 6 months; x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 36% / 2% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 2.81% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.66% / 0.83% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.57 |
| residual Sharpe after momentum and reversal | 0.43 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.54 |
| rank IC x 100 | 0.68 | -0.22 |
| IC t-stat | 2.44 | -0.44 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.94 |
| Sharpe, gross, best-net half-life | 0.53 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.51 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.43** | 0.18 | 0.12 | 0.02 |
| unsmoothed (h0) | 0.53 | 0.43 | 0.18 | 0.12 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.04 | 0.01 | -0.01 | -0.02 | 0.11 | -0.09 | 0.07 | 0.01 | -0.04 | -0.06 | -0.06 | -0.11 | 0.04 | 0.03 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.53 | 2.81% | 0.44% | 3.5% |
| 2 | 0.42 | 0.51 | 2.72% | 0.39% | 3.1% |
| 5 | 0.31 | 0.40 | 2.05% | 0.38% | 3.0% |
| 10 | 0.24 | 0.32 | 1.63% | 0.37% | 2.9% |
| 20 | 0.37 | 0.44 | 2.64% | 0.35% | 2.8% |
| 40 | 0.31 | 0.38 | 2.19% | 0.35% | 2.8% |
| 60 | 0.27 | 0.34 | 2.04% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.63 | 0.63 | 0.65 | 0.52 | 0.49 | 0.46 | 0.45 | 0.42 | 0.41 | 0.35 | 0.41 | 0.38 | 0.34 | 0.33 | 0.26 | 0.18 | 0.18 | 0.22 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.69 | 0.44 | 0.26 | 0.44 | 0.26 | 0.44 | 0.26 |
| 2014 | 1.80 | 0.12 | -0.05 | 0.12 | -0.05 | 0.12 | -0.05 |
| 2015 | 1.61 | 0.67 | 0.55 | 0.67 | 0.55 | 0.67 | 0.55 |
| 2016 | -0.44 | 2.19 | 2.09 | 2.19 | 2.09 | 2.19 | 2.09 |
| 2017 | -0.49 | -0.35 | -0.46 | -0.35 | -0.46 | -0.35 | -0.46 |
| 2018 | 1.15 | 1.09 | 0.99 | 1.09 | 0.99 | 1.09 | 0.99 |
| 2019 | -1.20 | 1.72 | 1.65 | 1.72 | 1.65 | 1.72 | 1.65 |
| 2020 | 0.41 | -0.07 | -0.15 | -0.07 | -0.15 | -0.07 | -0.15 |
| 2021 | 3.60 | -0.87 | -0.95 | -0.87 | -0.95 | -0.87 | -0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: -23% of the gross P&L (36% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 3.41% against 3.42%).
- Against the market: long side 2.66% a year (Sharpe 0.54), short side 0.83% (Sharpe 0.11; positive = its names lagged the market); long share 76%. Raw: long 6.51%, short -3.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.54% | 0.56 | 0.11 |
| mid | 54% | 1.83% | 0.43 | 0.16 |
| high | 1% | 0.05% | 0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AKN@2004-11-24 | AKRX | 0.640% | 18.7% | 1280 |
| LCI@2004-01-02 | LCI | 0.597% | 17.5% | 1262 |
| WPI@2004-01-02 |  | -0.596% | -17.5% | 1488 |
| NABI@2004-01-02 | VXRT | -0.525% | -15.4% | 84 |
| ENDP@2004-01-02 | ENDP | 0.472% | 13.8% | 1427 |
| BMY@2004-01-02 | BMY | -0.444% | -13.0% | 1594 |
| VRX@2004-01-02 | BHC | -0.428% | -12.5% | 1594 |
| SUPN@2012-05-01 | SUPN | -0.378% | -11.1% | 989 |
| MNK@2013-07-01 | MNK | 0.373% | 10.9% | 1011 |
| PRGO@2004-01-02 | PRGO | 0.363% | 10.6% | 1594 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.12276 | 46.8% | -5.7441% | -16.8% |  |
| 2017-03-01 | IPXL@2004-01-02 | IPXL | -0.10542 | -34.7% | 3.6621% | 10.7% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | -0.09133 | 37.3% | -3.4062% | -10.0% |  |
| 2016-11-03 | AKN@2004-11-24 | AKRX | -0.14374 | -18.1% | 2.5971% | 7.6% |  |
| 2016-08-09 | IPXL@2004-01-02 | IPXL | -0.10491 | -23.4% | 2.4555% | 7.2% |  |
| 2015-11-09 | MNK@2013-07-01 | MNK | -0.14158 | -17.0% | 2.4065% | 7.1% |  |
| 2016-04-25 | PRGO@2004-01-02 | PRGO | -0.13065 | -18.1% | 2.3632% | 6.9% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.09251 | -23.8% | 2.2030% | 6.5% |  |
| 2020-09-23 | NABI@2004-01-02 | VXRT | -0.12042 | -17.8% | 2.1469% | 6.3% |  |
| 2014-08-29 | UTHR@2004-01-02 | UTHR | -0.07123 | 28.5% | -2.0307% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.84 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **26,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
