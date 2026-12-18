# r2_fl73_surprisal_warning_score__z_hard_hl63

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 63 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.38 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.36 / 1.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.37 / 1.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 27% / 8% |
| rank IC (1 session ahead), mean | -0.0100 |
| IC information ratio, annualised | -1.29 |
| IC t-stat (Newey-West, 10 lags) | -2.04 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0063 / 2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.06 |
| Sharpe, net, traded one session later | 1.02 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 2.53% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.28% / 4.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 1.18 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.38 | 1.18 |
| residual Sharpe after momentum and reversal | 1.36 | 1.54 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.20 |
| rank IC x 100 | -1.00 | -0.02 |
| IC t-stat | -2.04 | -0.07 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.88 |
| Sharpe, gross, best-net half-life | 1.38 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.06 | 1.00 |
| best-net half-life | 2 | 0 |
| style R² | 0.14 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.38 | **1.36** | 0.02 | 0.04 | 0.00 |
| unsmoothed (h0) | 1.38 | 1.36 | 0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.08 | -0.20 | -0.07 | -0.11 | -0.16 | 0.01 | -0.07 | -0.10 | 0.13 | 0.05 | 0.09 | 0.25 | 0.15 | 0.01 | 0.14 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.02 | 1.38 | 2.45% | 0.61% | 4.8% |
| 2 | 1.06 | 1.38 | 2.53% | 0.52% | 4.1% |
| 5 | 1.05 | 1.36 | 2.50% | 0.47% | 3.7% |
| 10 | 0.96 | 1.26 | 2.26% | 0.44% | 3.5% |
| 20 | 0.92 | 1.20 | 2.09% | 0.40% | 3.2% |
| 40 | 0.93 | 1.22 | 2.03% | 0.38% | 3.0% |
| 60 | 0.88 | 1.18 | 1.86% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.00 | -0.99 | -0.94 | -1.02 | -0.99 | -0.99 | -0.98 | -0.91 | -0.88 | -0.92 | -0.88 | -0.83 | -0.85 | -0.80 | -0.80 | -0.79 | -0.81 | -0.76 | -0.83 | -0.88 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.64 | 1.20 | 0.86 | 1.15 | 0.77 | 1.20 | 0.86 |
| 2023 | -0.35 | 1.56 | 1.25 | 1.60 | 1.26 | 1.56 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.38

- Top 1% of name-days: 48% of the gross P&L (27% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 3.18% against 3.29%).
- Against the market: long side -1.28% a year (Sharpe -0.51), short side 4.07% (Sharpe 1.10; positive = its names lagged the market); long share -46%. Raw: long -0.35%, short 3.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 3.11% | 1.75 | 0.42 |
| mid | 18% | 0.60% | 0.34 | 0.32 |
| high | -13% | -0.41% | -0.27 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 0.496% | 15.1% | 461 |
| SPWRA@2008-09-30 | SPWR | 0.338% | 10.3% | 461 |
| SMCI@2007-03-29 | SMCI | -0.336% | -10.2% | 376 |
| EGRX@2014-02-12 | EGRX | 0.320% | 9.7% | 501 |
| ARRY@2020-10-15 | ARRY | -0.308% | -9.4% | 501 |
| ACCD@2020-07-02 | ACCD | -0.280% | -8.5% | 501 |
| MCAC@2020-08-31 | PLBY | 0.273% | 8.3% | 168 |
| FMCI@2018-09-12 | TTCF | 0.265% | 8.0% | 189 |
| TGI@2004-01-02 | TGI | -0.250% | -7.6% | 501 |
| ACMR@2017-11-03 | ACMR | -0.250% | -7.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.00562 | -57.7% | 0.3246% | 5.0% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00608 | 50.3% | -0.3059% | -4.7% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00570 | 52.2% | -0.2974% | -4.5% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00470 | 57.7% | -0.2707% | -4.1% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.00433 | 60.9% | -0.2636% | -4.0% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | -0.00513 | -49.8% | 0.2554% | 3.9% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | -0.00594 | 40.7% | -0.2417% | -3.7% |  |
| 2023-05-10 | XMTR@2021-06-30 | XMTR | -0.00587 | 39.9% | -0.2343% | -3.6% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00500 | -42.2% | 0.2109% | 3.2% |  |
| 2022-08-12 | OLO@2021-03-17 | OLO | -0.00562 | -36.4% | 0.2048% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.38

- Top 1% of name-days: 52% of the gross P&L (28% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 3.23% against 3.31%).
- Against the market: long side -1.33% a year (Sharpe -0.54), short side 4.14% (Sharpe 1.13; positive = its names lagged the market); long share -47%. Raw: long -0.41%, short 3.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 2.92% | 1.63 | 0.42 |
| mid | 22% | 0.73% | 0.41 | 0.32 |
| high | -10% | -0.33% | -0.22 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 0.491% | 14.8% | 461 |
| SMCI@2007-03-29 | SMCI | -0.345% | -10.4% | 376 |
| SPWRA@2008-09-30 | SPWR | 0.319% | 9.6% | 461 |
| ARRY@2020-10-15 | ARRY | -0.318% | -9.6% | 501 |
| EGRX@2014-02-12 | EGRX | 0.304% | 9.2% | 501 |
| MCAC@2020-08-31 | PLBY | 0.286% | 8.6% | 168 |
| ACMR@2017-11-03 | ACMR | -0.261% | -7.9% | 501 |
| FMCI@2018-09-12 | TTCF | 0.260% | 7.9% | 189 |
| ACCD@2020-07-02 | ACCD | -0.260% | -7.8% | 501 |
| TGI@2004-01-02 | TGI | -0.242% | -7.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00640 | 57.7% | -0.3693% | -5.6% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.00556 | -57.7% | 0.3210% | 4.9% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00610 | 50.3% | -0.3069% | -4.7% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00571 | 52.2% | -0.2983% | -4.5% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.00427 | 60.9% | -0.2602% | -4.0% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | -0.00506 | -49.8% | 0.2516% | 3.8% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00595 | -42.2% | 0.2510% | 3.8% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | -0.00586 | 40.7% | -0.2383% | -3.6% |  |
| 2023-05-10 | XMTR@2021-06-30 | XMTR | -0.00587 | 39.9% | -0.2341% | -3.6% |  |
| 2023-11-09 | JRVR@2014-12-12 | JRVR | -0.00712 | -32.8% | 0.2333% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.65 | -0.88 | -1.05 |

## Trials

Trials in this window, every evaluation counted: **4,572**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
