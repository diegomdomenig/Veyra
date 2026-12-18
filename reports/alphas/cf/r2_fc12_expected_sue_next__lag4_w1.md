# r2_fc12_expected_sue_next__lag4_w1

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 1.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 111% / 15% / -5% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0095 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | -1.46 |
| Sharpe, net of the cost model ($100M) | -4.14 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 35.7% |
| cost-model cost a year | 32.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 4.09% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.84 |
| residual Sharpe after momentum and reversal | 0.86 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.89 |
| rank IC x 100 | 0.15 | 0.07 |
| IC t-stat | 0.74 | 0.41 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.31 |
| Sharpe, gross, best-net half-life | 0.87 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.86** | 0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.87 | 0.86 | 0.03 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.11 | 0.00 | -0.01 | -0.02 | 0.02 | 0.02 | -0.01 | -0.07 | 0.05 | -0.02 | -0.05 | -0.01 | 0.02 | 0.03 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.87 | 0.88% | 4.49% | 35.7% |
| 2 | -1.26 | -0.57 | -4.17% | 2.21% | 17.5% |
| 5 | -1.64 | -1.10 | -5.62% | 1.77% | 14.1% |
| 10 | -1.43 | -0.85 | -4.41% | 1.65% | 13.1% |
| 20 | -0.96 | -0.43 | -2.90% | 1.39% | 11.1% |
| 40 | -0.91 | -0.63 | -2.29% | 0.45% | 3.5% |
| 60 | -0.73 | -0.47 | -1.90% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | -0.50 | -0.26 | -0.33 | -0.16 | -0.21 | -0.22 | -0.52 | -0.19 | -0.42 | -0.34 | -0.19 | -0.04 | 0.19 | 0.26 | 0.21 | 0.56 | 0.68 | 0.35 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.41 | 0.82 | 0.11 | 0.82 | 0.11 | 0.82 | 0.11 |
| 2023 | -0.10 | 0.92 | 0.17 | 0.92 | 0.17 | 0.92 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 111% of the gross P&L (15% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 5.63% against 5.44%).
- Against the market: long side 1.33% a year (Sharpe 0.27), short side 4.09% (Sharpe 0.93; positive = its names lagged the market); long share 25%. Raw: long -1.99%, short 7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 1.36% | 0.35 | 0.10 |
| mid | 58% | 3.16% | 1.19 | 0.09 |
| high | 17% | 0.93% | 0.29 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EBIX@2004-01-02 | EBIX | 0.886% | 16.3% | 21 |
| TEN@2004-01-02 | TEN | -0.845% | -15.5% | 3 |
| SNAP@2017-03-02 | SNAP | -0.841% | -15.4% | 17 |
| MODN@2013-03-20 | MODN | 0.804% | 14.8% | 11 |
| NVAX@2004-01-02 | NVAX | -0.677% | -12.4% | 14 |
| SIVB@2004-01-02 | SIVB | -0.622% | -11.4% | 3 |
| RUBI@2014-04-02 | MGNI | -0.588% | -10.8% | 20 |
| IPAR@2004-01-02 | IPAR | 0.581% | 10.7% | 10 |
| ACVA@2021-03-24 | ACVA | 0.537% | 9.9% | 1 |
| CRNCV@2019-09-16 | CRNC | 0.505% | 9.3% | 10 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.01798 | 93.9% | -1.6883% | -15.6% |  |
| 2023-08-10 | EBIX@2004-01-02 | EBIX | -0.04439 | -31.9% | 1.4150% | 13.1% |  |
| 2023-08-10 | RUBI@2014-04-02 | MGNI | 0.03767 | -35.1% | -1.3218% | -12.2% |  |
| 2022-08-10 | MODN@2013-03-20 | MODN | 0.04174 | 29.0% | 1.2096% | 11.2% |  |
| 2023-07-21 | SFBS@2014-05-14 | SFBS | -0.05457 | 20.0% | -1.0905% | -10.1% |  |
| 2023-05-11 | ACVA@2021-03-24 | ACVA | 0.05223 | 20.4% | 1.0667% | 9.9% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.01684 | 58.8% | -0.9907% | -9.2% |  |
| 2022-03-02 | ICPT@2012-10-11 | ICPT | -0.09976 | -9.6% | 0.9577% | 8.8% |  |
| 2022-02-28 | REGI@2012-01-19 | REGI | 0.02280 | 40.4% | 0.9208% | 8.5% |  |
| 2023-05-11 | CPRX@2006-11-08 | CPRX | -0.04731 | -19.2% | 0.9078% | 8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | -0.19 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **4,530**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
