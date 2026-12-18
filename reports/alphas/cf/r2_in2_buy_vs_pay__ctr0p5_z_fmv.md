# r2_in2_buy_vs_pay__ctr0p5_z_fmv

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, PAY also counting stock awards reported at a price near the market, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 31% / 89% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.15 |
| residual Sharpe after momentum and reversal | 0.21 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.28 |
| rank IC x 100 | 0.04 | -0.17 |
| IC t-stat | 0.13 | -0.65 |
| P&L t-stat, gross, unsmoothed | 0.31 | 0.23 |
| Sharpe, gross, best-net half-life | 0.15 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.21** | -0.03 | 0.07 | 0.02 |
| unsmoothed (h0) | 0.21 | 0.21 | -0.03 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.18 | 0.00 | 0.11 | -0.02 | 0.11 | -0.17 | -0.08 | 0.03 | -0.05 | -0.04 | -0.10 | -0.11 | -0.05 | -0.00 | 0.08 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.21 | -0.76% | 1.03% | 8.2% |
| 2 | -0.31 | 0.10 | -0.77% | 0.78% | 6.2% |
| 5 | -0.35 | 0.01 | -0.90% | 0.67% | 5.3% |
| 10 | -0.40 | -0.07 | -1.00% | 0.59% | 4.6% |
| 20 | -0.44 | -0.12 | -1.03% | 0.50% | 4.0% |
| 40 | -0.30 | 0.01 | -0.65% | 0.43% | 3.4% |
| 60 | -0.17 | 0.15 | -0.34% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.08 | 0.11 | 0.23 | 0.30 | 0.31 | 0.42 | 0.42 | 0.34 | 0.31 | 0.34 | 0.31 | 0.33 | 0.25 | 0.27 | 0.25 | 0.31 | 0.18 | 0.18 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.02 | -0.65 | -1.16 | -0.65 | -1.16 | -0.21 | -0.54 |
| 2023 | 0.10 | 1.12 | 0.57 | 1.12 | 0.57 | 0.49 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: 12% of the gross P&L (31% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.91% against 0.52%).
- Against the market: long side -0.72% a year (Sharpe -0.23), short side 1.26% (Sharpe 0.47; positive = its names lagged the market); long share -133%. Raw: long 0.18%, short 0.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.11% | 0.07 | 0.35 |
| mid | 65% | 0.34% | 0.20 | 0.32 |
| high | 14% | 0.07% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 0.437% | 83.9% | 461 |
| CVNA@2017-04-28 | CVNA | -0.393% | -75.3% | 481 |
| KOD@2018-10-04 | KOD | -0.379% | -72.8% | 40 |
| RILY@2015-07-16 | RILY | -0.358% | -68.7% | 397 |
| PTIE@2004-01-02 | SAVA | 0.325% | 62.3% | 501 |
| COIN@2021-04-14 | COIN | 0.314% | 60.2% | 438 |
| BBBY@2004-01-02 | BBBY | -0.312% | -59.8% | 190 |
| KRTX@2019-06-28 | KRTX | 0.308% | 59.0% | 480 |
| GMHI@2019-03-25 | LAZR | 0.269% | 51.5% | 400 |
| OSTK@2004-01-02 | BYON | 0.255% | 48.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00753 | -80.4% | -0.6059% | -58.5% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00720 | 71.8% | 0.5169% | 49.9% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00782 | -62.6% | -0.4899% | -47.3% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00760 | -42.9% | -0.3264% | -31.5% |  |
| 2022-09-22 | PTIE@2004-01-02 | SAVA | 0.00799 | 35.7% | 0.2848% | 27.5% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.00875 | 31.6% | 0.2767% | 26.7% |  |
| 2023-04-27 | PI@2016-07-21 | PI | 0.00678 | -39.1% | -0.2647% | -25.5% |  |
| 2023-08-25 | DOMO@2018-06-29 | DOMO | 0.00704 | -35.8% | -0.2519% | -24.3% |  |
| 2022-09-28 | QTRX@2017-12-07 | QTRX | 0.00831 | 29.2% | 0.2424% | 23.4% |  |
| 2023-01-03 | AUPH@2014-09-02 | AUPH | -0.00644 | 37.5% | -0.2416% | -23.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | 0.40 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **1,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
