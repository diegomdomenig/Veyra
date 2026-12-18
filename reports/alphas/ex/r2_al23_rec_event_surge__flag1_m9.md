# r2_al23_rec_event_surge__flag1_m9

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 9 months; x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 20% / -9% |
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 3.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.42 |
| residual Sharpe after momentum and reversal | 0.32 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.29 |
| rank IC x 100 | 0.84 | 0.32 |
| IC t-stat | 3.89 | 2.22 |
| P&L t-stat, gross, unsmoothed | 1.32 | 1.37 |
| Sharpe, gross, best-net half-life | 0.38 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.29 |
| best-net half-life | 20 | 0 |
| style R² | 0.03 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.32** | 0.10 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.40 | 0.32 | 0.10 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | 0.05 | -0.01 | 0.02 | -0.06 | 0.13 | -0.05 | 0.08 | 0.00 | -0.06 | -0.08 | -0.05 | -0.07 | 0.02 | 0.03 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.40 | 0.79% | 0.41% | 3.2% |
| 2 | 0.20 | 0.37 | 0.72% | 0.36% | 2.9% |
| 5 | 0.20 | 0.36 | 0.71% | 0.34% | 2.7% |
| 10 | 0.23 | 0.38 | 0.81% | 0.32% | 2.6% |
| 20 | 0.23 | 0.38 | 0.81% | 0.31% | 2.4% |
| 40 | 0.14 | 0.29 | 0.50% | 0.29% | 2.3% |
| 60 | 0.07 | 0.22 | 0.24% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.84 | 0.83 | 0.80 | 0.78 | 0.79 | 0.77 | 0.74 | 0.75 | 0.78 | 0.75 | 0.78 | 0.77 | 0.76 | 0.76 | 0.77 | 0.76 | 0.77 | 0.77 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.00 | 0.16 | -0.07 | 0.16 | -0.07 | -0.10 | -0.31 |
| 2014 | 1.77 | 1.07 | 0.80 | 1.07 | 0.80 | 1.31 | 1.07 |
| 2015 | 0.73 | 0.97 | 0.77 | 0.97 | 0.77 | 1.13 | 0.95 |
| 2016 | 1.13 | 1.28 | 1.08 | 1.28 | 1.08 | 2.05 | 1.88 |
| 2017 | -0.40 | -1.98 | -2.17 | -1.98 | -2.17 | -1.92 | -2.10 |
| 2018 | 1.19 | 1.00 | 0.77 | 1.00 | 0.77 | 0.67 | 0.47 |
| 2019 | 0.59 | 0.54 | 0.40 | 0.54 | 0.40 | 0.51 | 0.40 |
| 2020 | 1.05 | 0.89 | 0.69 | 0.89 | 0.69 | 0.16 | -0.01 |
| 2021 | 1.31 | 0.03 | -0.14 | 0.03 | -0.14 | -0.11 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 15% of the gross P&L (20% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.15% against 1.41%).
- Against the market: long side 1.14% a year (Sharpe 0.26), short side 0.31% (Sharpe 0.06; positive = its names lagged the market); long share 79%. Raw: long 7.66%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.85% | 0.42 | 0.18 |
| mid | 12% | 0.17% | 0.08 | 0.22 |
| high | 28% | 0.40% | 0.18 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.328% | 23.2% | 1616 |
| ENDP@2004-01-02 | ENDP | 0.320% | 22.7% | 1637 |
| NABI@2004-01-02 | VXRT | -0.248% | -17.6% | 316 |
| WPI@2004-01-02 |  | -0.196% | -13.9% | 1805 |
| MMSI@2004-01-02 | MMSI | -0.178% | -12.6% | 2206 |
| LMNX@2004-01-02 |  | 0.166% | 11.8% | 2100 |
| ICUI@2004-01-02 | ICUI | -0.163% | -11.6% | 2206 |
| HB@2004-01-02 |  | -0.161% | -11.4% | 2206 |
| GE@2004-01-02 | GE | 0.160% | 11.4% | 2206 |
| ABT@2004-01-02 | ABT | -0.160% | -11.3% | 2206 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03091 | -60.0% | 1.8547% | 13.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.03022 | -54.0% | 1.6322% | 11.6% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.03312 | 40.8% | -1.3515% | -9.6% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.02120 | -57.8% | 1.2248% | 8.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02204 | -51.5% | 1.1344% | 8.0% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.02126 | 49.8% | -1.0595% | -7.5% |  |
| 2021-01-25 | NABI@2004-01-02 | VXRT | -0.02519 | 40.8% | -1.0268% | -7.3% |  |
| 2019-08-28 | LCI@2004-01-02 | LCI | -0.02904 | 34.3% | -0.9970% | -7.1% |  |
| 2021-04-27 | NABI@2004-01-02 | VXRT | -0.02591 | 37.5% | -0.9704% | -6.9% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02844 | -33.3% | 0.9459% | 6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.18 | 0.75 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **26,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
