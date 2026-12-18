# r2_fl31_voluntary_disclosure_abnormal__sil_split

FL31 silence by item, each against its own habit: the mean of the cross-sectional ranks of Reg FD silence (7.01 8-Ks) and other-events silence (8.01 8-Ks), each -min(sessions since the firm's last such 8-K / its median gap over the 480 sessions to that filing, 5) among firms with 6+ such 8-Ks on rows t-504 .. t-1; a firm covered by one takes that rank (others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -70% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.39 |
| residual Sharpe after momentum and reversal | 0.48 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.85 |
| rank IC x 100 | 0.17 | 0.14 |
| IC t-stat | 2.32 | 1.64 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.65 |
| Sharpe, gross, best-net half-life | 0.21 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.48** | -0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.48 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | -0.09 | -0.06 | -0.01 | -0.08 | -0.04 | -0.09 | 0.08 | 0.13 | 0.00 | 0.02 | 0.14 | 0.03 | -0.05 | 0.06 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.47 | -0.58% | 1.43% | 11.4% |
| 2 | -0.31 | 0.22 | -0.72% | 0.98% | 7.8% |
| 5 | -0.37 | 0.07 | -0.87% | 0.80% | 6.3% |
| 10 | -0.32 | 0.05 | -0.78% | 0.66% | 5.2% |
| 20 | -0.24 | 0.09 | -0.57% | 0.53% | 4.2% |
| 40 | -0.20 | 0.09 | -0.48% | 0.43% | 3.4% |
| 60 | -0.06 | 0.21 | -0.15% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.13 | 0.17 | 0.10 | 0.08 | 0.08 | 0.07 | 0.03 | 0.03 | 0.09 | 0.17 | 0.16 | 0.17 | 0.12 | 0.12 | 0.12 | 0.14 | 0.10 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.21 | 0.42 | -0.41 | 0.42 | -0.41 | 0.39 | 0.05 |
| 2023 | 0.14 | 0.52 | -0.13 | 0.52 | -0.13 | 0.09 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -70% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.98% against 1.10%).
- Against the market: long side 1.48% a year (Sharpe 0.60), short side -0.46% (Sharpe -0.18; positive = its names lagged the market); long share 145%. Raw: long 2.39%, short -1.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 148% | 1.63% | 1.04 | 0.31 |
| mid | -114% | -1.26% | -0.90 | 0.29 |
| high | 66% | 0.73% | 0.61 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.488% | -44.3% | 81 |
| MSTR@2004-01-02 | MSTR | 0.407% | 36.9% | 501 |
| CUTR@2004-03-31 | CUTR | 0.373% | 33.8% | 131 |
| MGNX@2013-10-10 | MGNX | 0.284% | 25.8% | 103 |
| SI@2019-11-07 | SI | 0.273% | 24.7% | 314 |
| ZYME@2017-04-28 | ZYME | -0.270% | -24.4% | 501 |
| HSAC@2019-06-21 | IMVT | -0.267% | -24.2% | 223 |
| CVNA@2017-04-28 | CVNA | 0.259% | 23.5% | 165 |
| KCAC@2020-08-17 | QS | -0.240% | -21.7% | 371 |
| RLGY@2012-10-11 | HOUS | -0.221% | -20.0% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00424 | 259.7% | -1.1011% | -50.2% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00522 | 97.0% | -0.5068% | -23.1% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00500 | 79.2% | -0.3961% | -18.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00397 | 82.5% | -0.3277% | -14.9% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00381 | 81.7% | -0.3115% | -14.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00224 | 124.8% | 0.2798% | 12.8% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00484 | 56.0% | 0.2711% | 12.4% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | 0.00586 | 42.3% | 0.2478% | 11.3% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00352 | 68.4% | -0.2407% | -11.0% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00534 | 44.6% | 0.2382% | 10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.17 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **2,332**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
