# r2_fq90_profit_threshold_cross

Trailing-year net income (sum of the last four release-dated net_income_q) turns positive, latest quarter positive, after 8 quarters at or below 0 (+1), or turns negative after 8 quarters above 0 (-1); sign x exp(-age / 42) from the release, 0 after 3h; incl. financials.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.17 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.12 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3076% / 41% / -1176% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -1.43% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.02 | -0.21 |
| residual Sharpe after momentum and reversal | -0.17 | -0.64 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.33 |
| rank IC x 100 | -0.05 | -0.12 |
| IC t-stat | -0.10 | -0.30 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.32 |
| Sharpe, gross, best-net half-life | -0.02 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.40 |
| best-net half-life | 0 | 0 |
| style R² | 0.30 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.02 | **-0.17** | 0.36 | 0.06 | 0.23 |
| unsmoothed (h0) | -0.02 | -0.17 | 0.36 | 0.06 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.20 | 0.05 | -0.01 | -0.10 | -0.15 | 0.43 | -0.08 | -0.09 | 0.21 | -0.16 | -0.03 | 0.08 | -0.00 | 0.15 | 0.30 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | -0.02 | -0.99% | 0.66% | 5.2% |
| 2 | -0.42 | -0.21 | -1.56% | 0.53% | 4.2% |
| 5 | -0.48 | -0.29 | -1.80% | 0.49% | 3.9% |
| 10 | -0.49 | -0.30 | -1.81% | 0.45% | 3.6% |
| 20 | -0.48 | -0.29 | -1.68% | 0.42% | 3.4% |
| 40 | -0.47 | -0.28 | -1.55% | 0.40% | 3.1% |
| 60 | -0.43 | -0.22 | -1.31% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.08 | -0.13 | -0.05 | -0.01 | -0.05 | 0.04 | 0.09 | 0.06 | 0.03 | -0.09 | -0.17 | -0.12 | -0.18 | -0.17 | -0.25 | -0.18 | -0.23 | -0.21 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.68 | 0.86 | 0.63 | 0.86 | 0.63 | 0.86 | 0.63 |
| 2023 | -0.79 | -1.19 | -1.45 | -1.19 | -1.45 | -1.19 | -1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.02

- Top 1% of name-days: 3076% of the gross P&L (41% of the absolute contributions); top 10 names: -1176%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.45% against -0.08%).
- Against the market: long side 1.38% a year (Sharpe 0.38), short side -1.43% (Sharpe -0.39; positive = its names lagged the market); long share -2868%. Raw: long 2.25%, short -2.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -679% | 0.57% | 0.19 | 0.38 |
| mid | 48% | -0.04% | -0.02 | 0.33 |
| high | 731% | -0.61% | -0.28 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEN@2004-01-02 |  | 0.505% | -603.2% | 231 |
| TASR@2004-01-02 | AXON | 0.491% | -586.9% | 501 |
| EHTH@2006-10-13 | EHTH | 0.455% | -543.9% | 189 |
| AZEK@2020-06-12 | AZEK | -0.445% | 530.9% | 501 |
| TDSC@2004-01-02 | DDD | -0.437% | 521.7% | 458 |
| SWAV@2019-03-07 | SWAV | 0.425% | -507.6% | 501 |
| SPWRA@2008-09-30 | SPWR | -0.404% | 482.7% | 461 |
| AGYS@2004-01-02 | AGYS | 0.404% | -482.1% | 501 |
| USM@2004-01-02 | USM | -0.387% | 461.8% | 501 |
| NFE@2019-01-31 | NFE | 0.377% | -449.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.01533 | 93.9% | 1.4389% | -864.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00682 | 81.7% | -0.5572% | 334.7% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.01050 | 52.6% | 0.5525% | -331.8% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00573 | 92.9% | -0.5325% | 319.8% |  |
| 2022-10-03 | VSAT@2004-01-02 | VSAT | -0.01480 | 26.9% | -0.3985% | 239.4% |  |
| 2023-02-15 | TTD@2016-09-21 | TTD | -0.01159 | 32.8% | -0.3802% | 228.4% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.00714 | -50.6% | 0.3614% | -217.0% |  |
| 2022-05-11 | RCUS@2018-03-15 | RCUS | 0.01120 | -28.2% | -0.3164% | 190.0% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | -0.00681 | -44.4% | 0.3028% | -181.9% |  |
| 2022-01-28 | PODD@2007-05-15 | PODD | -0.01641 | 18.4% | -0.3015% | 181.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.18 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **7,176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
