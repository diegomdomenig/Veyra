# r2_sh77_short_constraint_index__c3_thr

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 3 alone: -xz(1(frun_42 >= 5)), rebuilt threshold status (doubt test; rank: two groups).

Family SH, catalogue idea SH77; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.40 / 1.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 136% / 52% / 57% |
| rank IC (1 session ahead), mean | -0.0161 |
| IC information ratio, annualised | -1.22 |
| IC t-stat (Newey-West, 10 lags) | -1.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0161 / -1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.01 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 12.25% |
| daily turnover | 7.9% |
| cost-model cost a year | 9.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 12.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.28 |
| residual Sharpe after momentum and reversal | 1.11 | 1.28 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.55 |
| rank IC x 100 | -1.61 | 0.02 |
| IC t-stat | -1.85 | 0.04 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.83 |
| Sharpe, gross, best-net half-life | 1.11 | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.01 | 1.23 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.11** | -0.00 | 0.15 | 0.00 |
| unsmoothed (h0) | 1.11 | 1.11 | -0.00 | 0.15 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.10 | -0.02 | -0.06 | -0.16 | -0.01 | -0.09 | 0.02 | 0.13 | -0.05 | 0.08 | 0.15 | 0.06 | -0.05 | 0.07 | 1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.01 | 1.11 | 12.25% | 0.99% | 7.9% |
| 2 | 0.95 | 1.04 | 11.20% | 0.82% | 6.5% |
| 5 | 0.78 | 0.86 | 9.05% | 0.75% | 6.0% |
| 10 | 0.80 | 0.88 | 9.12% | 0.70% | 5.6% |
| 20 | 0.87 | 0.95 | 9.41% | 0.64% | 5.1% |
| 40 | 0.70 | 0.79 | 7.21% | 0.62% | 4.9% |
| 60 | 0.63 | 0.72 | 6.28% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.61 | -1.64 | -1.55 | -1.71 | -1.69 | -1.67 | -1.83 | -1.79 | -1.88 | -1.87 | -1.72 | -1.62 | -1.61 | -1.42 | -1.49 | -1.59 | -1.61 | -1.55 | -1.55 | -1.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -3.00 | 2.37 | 2.25 | 2.37 | 2.25 | 2.37 | 2.25 |
| 2023 | 0.02 | -0.28 | -0.37 | -0.28 | -0.37 | -0.28 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 136% of the gross P&L (52% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 15.69% against 13.47%).
- Against the market: long side 0.77% a year (Sharpe 0.14), short side 12.61% (Sharpe 0.93; positive = its names lagged the market); long share 6%. Raw: long 0.66%, short 12.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -2.34% | -0.39 | 0.27 |
| mid | 78% | 10.52% | 1.61 | 0.30 |
| high | 39% | 5.29% | 0.50 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BYND@2019-05-02 | BYND | 5.506% | 40.9% | 464 |
| UPST@2020-12-16 | UPST | -3.123% | -23.2% | 464 |
| AMC@2013-12-18 | AMC | 2.886% | 21.4% | 380 |
| ICPT@2012-10-11 |  | 2.153% | 16.0% | 445 |
| DMYI@2021-01-04 | IONQ | 1.493% | 11.1% | 381 |
| MSTR@2004-01-02 | MSTR | -1.322% | -9.8% | 464 |
| PTIE@2004-01-02 | SAVA | 1.301% | 9.7% | 464 |
| AI@2020-12-09 | AI | -1.166% | -8.7% | 464 |
| REV@2004-01-02 |  | 0.974% | 7.2% | 42 |
| MARA@2014-07-28 | MARA | -0.962% | -7.1% | 444 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.07658 | 82.0% | -6.2769% | -23.4% |  |
| 2023-09-06 | AMC@2013-12-18 | AMC | -0.09610 | -36.8% | 3.5370% | 13.2% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.04841 | 52.2% | -2.5274% | -9.4% |  |
| 2022-05-13 | BYND@2019-05-02 | BYND | -0.10095 | 24.6% | -2.4796% | -9.3% |  |
| 2022-05-05 | ICPT@2012-10-11 | ICPT | -0.10384 | 21.0% | -2.1807% | -8.1% |  |
| 2023-05-10 | UPST@2020-12-16 | UPST | -0.06075 | 34.6% | -2.1041% | -7.9% |  |
| 2022-06-15 | BYND@2019-05-02 | BYND | -0.14592 | 14.0% | -2.0363% | -7.6% |  |
| 2022-02-09 | CHEF@2011-07-28 | CHEF | -0.17012 | 11.9% | -2.0196% | -7.5% |  |
| 2023-02-15 | UPST@2020-12-16 | UPST | -0.07087 | 28.1% | -1.9935% | -7.4% |  |
| 2022-04-05 | PTIE@2004-01-02 | SAVA | -0.10464 | -18.8% | 1.9693% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -2.05 | -1.54 | -1.35 |

## Trials

Trials in this window, every evaluation counted: **5,692**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
