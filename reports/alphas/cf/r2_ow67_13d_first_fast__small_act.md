# r2_ow67_13d_first_fast__small_act

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, ACTFLAG required.

Family OW, catalogue idea OW67; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **2.05** |
| Sharpe, gross, unsmoothed | 1.58 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 2.05 / 1.57 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 2.07 / 1.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 52% / 52% |
| rank IC (1 session ahead), mean | 0.0136 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 2.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.89 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.89 |
| Sharpe, net, traded one session later | 1.72 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 13.28% |
| daily turnover | 7.7% |
| cost-model cost a year | 11.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 13.34% / 1.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.05 | 1.81 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.58 | 1.43 |
| residual Sharpe after momentum and reversal | 2.05 | 1.86 |
| Sharpe, gross, returns clipped at ±30% | 2.07 | 1.84 |
| rank IC x 100 | 1.36 | 0.78 |
| IC t-stat | 1.07 | 0.90 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.77 |
| Sharpe, gross, best-net half-life | 2.05 | 1.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.89 | 1.71 |
| best-net half-life | 5 | 5 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 2.05 | **2.05** | 0.06 | -0.06 | 0.00 |
| unsmoothed (h0) | 1.58 | 1.57 | 0.05 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.02 | -0.01 | -0.08 | -0.00 | -0.03 | 0.06 | 0.06 | 0.09 | 0.03 | -0.06 | 0.01 | 0.04 | -0.05 | -0.02 | 0.07 | 2.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.39 | 1.58 | 11.18% | 1.45% | 11.5% |
| 2 | 1.78 | 1.94 | 15.64% | 1.27% | 10.1% |
| 5 | 1.89 | 2.05 | 13.28% | 0.97% | 7.7% |
| 10 | 1.41 | 1.55 | 10.15% | 0.80% | 6.4% |
| 20 | 1.03 | 1.16 | 7.18% | 0.69% | 5.4% |
| 40 | 0.72 | 0.85 | 4.40% | 0.58% | 4.6% |
| 60 | 0.69 | 0.84 | 3.36% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.36 | 1.57 | 2.25 | 3.17 | 2.78 | 3.18 | 2.39 | 1.91 | 0.78 | 0.42 | 0.14 | 0.42 | 0.69 | 1.59 | 1.86 | 2.40 | 1.68 | 2.16 | 1.54 | 0.90 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.11 | 2.27 | 2.11 | 2.03 | 1.84 | 2.27 | 2.11 |
| 2023 | 1.78 | 1.80 | 1.65 | 0.93 | 0.72 | 1.80 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 2.05

- Top 1% of name-days: 51% of the gross P&L (52% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 2.07 (return a year 14.53% against 14.39%).
- Against the market: long side 13.34% a year (Sharpe 1.82), short side 1.05% (Sharpe 0.29; positive = its names lagged the market); long share 93%. Raw: long 9.66%, short 4.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 7.97% | 1.16 | 0.26 |
| mid | 30% | 4.37% | 0.95 | 0.17 |
| high | 14% | 2.04% | 1.00 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CERE@2020-10-28 | CERE | 2.077% | 14.4% | 158 |
| NE@2021-06-09 | NE | 2.062% | 14.3% | 182 |
| FPTB@2004-01-02 | BANC | 1.779% | 12.4% | 274 |
| LXU@2004-01-02 | LXU | 1.693% | 11.8% | 182 |
| HZO@2004-01-02 | HZO | 1.334% | 9.3% | 274 |
| ZUO@2018-04-12 | ZUO | -1.286% | -8.9% | 274 |
| UPLD@2014-11-06 | UPLD | -1.272% | -8.8% | 161 |
| CTRN@2005-05-18 | CTRN | 1.149% | 8.0% | 274 |
| OPCH@2020-02-03 | OPCH | -1.132% | -7.9% | 274 |
| EURN@2015-01-23 | EURN | 1.075% | 7.5% | 274 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-04-29 | ZYME@2017-04-28 | ZYME | 0.13233 | 23.2% | 3.0681% | 10.7% |  |
| 2023-12-14 | FPTB@2004-01-02 | BANC | 0.33583 | 9.0% | 3.0204% | 10.6% |  |
| 2023-05-01 | CERE@2020-10-28 | CERE | 0.37959 | 7.8% | 2.9541% | 10.3% |  |
| 2023-12-13 | FPTB@2004-01-02 | BANC | 0.33684 | 6.5% | 2.1873% | 7.6% |  |
| 2022-05-02 | ZYME@2017-04-28 | ZYME | 0.15713 | 12.4% | 1.9545% | 6.8% |  |
| 2022-11-10 | CMP@2004-01-02 | CMP | 0.14332 | 12.8% | 1.8375% | 6.4% |  |
| 2022-08-25 | LXU@2004-01-02 | LXU | 0.21250 | 8.5% | 1.8068% | 6.3% |  |
| 2023-06-06 | HZO@2004-01-02 | HZO | 0.19603 | 8.7% | 1.7074% | 6.0% |  |
| 2022-10-17 | NE@2021-06-09 | NE | 0.37019 | 4.1% | 1.5149% | 5.3% |  |
| 2023-10-17 | CTRN@2005-05-18 | CTRN | 0.27162 | 5.5% | 1.5052% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.58

- Top 1% of name-days: 67% of the gross P&L (55% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 1.57 (return a year 12.64% against 12.69%).
- Against the market: long side 12.08% a year (Sharpe 1.42), short side 0.63% (Sharpe 0.20; positive = its names lagged the market); long share 95%. Raw: long 6.25%, short 6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 11.89% | 1.51 | 0.11 |
| mid | -6% | -0.82% | -0.25 | 0.08 |
| high | 13% | 1.62% | 1.01 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYME@2017-04-28 | ZYME | 4.968% | 39.1% | 125 |
| HZO@2004-01-02 | HZO | 2.220% | 17.5% | 125 |
| RLGY@2012-10-11 | HOUS | 2.157% | 17.0% | 120 |
| LXU@2004-01-02 | LXU | 1.830% | 14.4% | 79 |
| VSAT@2004-01-02 | VSAT | -1.745% | -13.8% | 125 |
| UPLD@2014-11-06 | UPLD | -1.718% | -13.5% | 78 |
| CNXC@2020-12-01 | CNXC | -1.482% | -11.7% | 125 |
| CERE@2020-10-28 | CERE | 1.470% | 11.6% | 67 |
| RUBI@2014-04-02 | MGNI | -1.432% | -11.3% | 125 |
| EURN@2015-01-23 | EURN | 1.303% | 10.3% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-04-29 | ZYME@2017-04-28 | ZYME | 0.29380 | 23.2% | 6.8119% | 27.0% |  |
| 2022-05-02 | ZYME@2017-04-28 | ZYME | 0.29808 | 12.4% | 3.7077% | 14.7% |  |
| 2023-05-01 | CERE@2020-10-28 | CERE | 0.37971 | 7.8% | 2.9550% | 11.7% |  |
| 2022-11-30 | RLGY@2012-10-11 | HOUS | 0.34277 | 8.2% | 2.7991% | 11.1% |  |
| 2023-06-06 | HZO@2004-01-02 | HZO | 0.30581 | 8.7% | 2.6636% | 10.6% |  |
| 2023-06-14 | VSAT@2004-01-02 | VSAT | 0.37168 | -6.7% | -2.4762% | -9.8% |  |
| 2022-11-14 | RUBI@2014-04-02 | MGNI | 0.26710 | -9.1% | -2.4407% | -9.7% |  |
| 2022-11-15 | RUBI@2014-04-02 | MGNI | 0.26671 | 8.8% | 2.3533% | 9.3% |  |
| 2023-06-02 | HZO@2004-01-02 | HZO | 0.30075 | 7.2% | 2.1735% | 8.6% |  |
| 2022-09-01 | UPLD@2014-11-06 | UPLD | 0.28096 | -6.9% | -1.9321% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.43 | 2.21 |

## Trials

Trials in this window, every evaluation counted: **3,928**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
