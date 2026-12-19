# r2_nw71_busy_day_distraction__ern_busy

Post-hoc: z[k] on earnings events with B >= 0.8 only.

Family NW, catalogue idea NW71; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 17% / 2% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 2.30 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0092 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -1.69 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 12.3% |
| cost-model cost a year | 6.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.97% / -0.24% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.52 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.86 | 0.12 |
| residual Sharpe after momentum and reversal | 0.94 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.47 |
| rank IC x 100 | 0.47 | 0.36 |
| IC t-stat | 2.28 | 1.54 |
| P&L t-stat, gross, unsmoothed | 1.11 | 0.17 |
| Sharpe, gross, best-net half-life | 0.73 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.10 |
| best-net half-life | 5 | 5 |
| style R² | 0.16 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.94** | 0.06 | -0.18 | 0.11 |
| unsmoothed (h0) | 0.86 | 0.94 | 0.06 | -0.18 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.19 | 0.03 | 0.02 | 0.00 | -0.17 | 0.16 | 0.24 | -0.09 | 0.18 | -0.05 | -0.16 | -0.09 | -0.10 | -0.01 | 0.16 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.86 | -0.69% | 2.72% | 21.6% |
| 2 | -0.05 | 0.76 | -0.11% | 1.79% | 14.2% |
| 5 | 0.01 | 0.73 | 0.03% | 1.55% | 12.3% |
| 10 | -0.03 | 0.64 | -0.08% | 1.48% | 11.8% |
| 20 | -0.57 | -0.10 | -1.40% | 0.90% | 7.1% |
| 40 | -0.28 | -0.00 | -0.74% | 0.47% | 3.8% |
| 60 | -0.71 | -0.43 | -1.75% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.47 | 0.55 | 0.58 | 0.54 | 0.43 | 0.35 | 0.26 | 0.32 | 0.16 | 0.20 | 0.30 | 0.13 | 0.05 | 0.15 | 0.33 | 0.51 | 0.22 | 0.27 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.41 | 0.87 | -0.24 | 0.87 | -0.24 | 0.49 | -0.21 |
| 2023 | 0.54 | 0.86 | -0.32 | 0.86 | -0.32 | 0.98 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 28% of the gross P&L (17% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.02% against 2.14%).
- Against the market: long side 1.51% a year (Sharpe 0.62), short side 0.63% (Sharpe 0.26; positive = its names lagged the market); long share 71%. Raw: long 3.61%, short -1.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.71% | 1.27 | 0.15 |
| mid | 17% | 0.36% | 0.27 | 0.13 |
| high | 3% | 0.07% | 0.05 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | -0.468% | -21.9% | 82 |
| IMGN@2004-01-02 | IMGN | 0.353% | 16.5% | 41 |
| AFRM@2021-01-13 | AFRM | 0.310% | 14.5% | 62 |
| AA@2016-11-01 | AA | 0.248% | 11.6% | 22 |
| SIVB@2004-01-02 | SIVB | -0.240% | -11.2% | 24 |
| PTAC@2020-01-13 | PRCH | -0.236% | -11.0% | 10 |
| CDLX@2018-02-09 | CDLX | 0.222% | 10.4% | 55 |
| FNB@2004-01-02 | FNB | 0.205% | 9.6% | 30 |
| CCXI@2012-02-08 | CCXI | -0.175% | -8.2% | 22 |
| ANF@2004-01-02 | ANF | -0.173% | -8.1% | 11 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00505 | 135.8% | 0.6852% | 16.1% |  |
| 2022-07-22 | SNAP@2017-03-02 | SNAP | 0.01678 | -39.1% | -0.6558% | -15.4% |  |
| 2023-01-26 | XM@2021-01-28 | XM | -0.01541 | 32.9% | -0.5073% | -11.9% |  |
| 2022-04-21 | AA@2016-11-01 | AA | -0.02808 | -16.9% | 0.4758% | 11.2% |  |
| 2022-03-17 | CDLX@2018-02-09 | CDLX | 0.03695 | 11.9% | 0.4394% | 10.3% |  |
| 2022-10-21 | SNAP@2017-03-02 | SNAP | 0.01543 | -28.1% | -0.4334% | -10.2% |  |
| 2022-04-21 | PTIE@2004-01-02 | SAVA | -0.04680 | -9.2% | 0.4315% | 10.2% |  |
| 2022-10-21 | SIVB@2004-01-02 | SIVB | 0.01589 | -23.9% | -0.3804% | -9.0% |  |
| 2022-01-27 | TER@2004-01-02 | TER | -0.01609 | -22.4% | 0.3605% | 8.5% |  |
| 2023-01-26 | PLXS@2004-01-02 | PLXS | -0.02102 | -17.1% | 0.3597% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.36 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **6,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
