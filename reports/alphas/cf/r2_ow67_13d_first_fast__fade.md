# r2_ow67_13d_first_fast__fade

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; -v held K+21 .. K+62 (the later give-back; window 1,230 days).

Family OW, catalogue idea OW67; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.24 / 1.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 110% / 53% / 53% |
| rank IC (1 session ahead), mean | -0.0071 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.94 |
| Sharpe, net, traded one session later | 1.00 |
| Sharpe, net of the cost model ($100M) | 0.46 |
| annual return, net of 5 bps | 3.47% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.58% / 5.82% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.49 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 1.21 | 1.18 |
| residual Sharpe after momentum and reversal | 1.24 | 1.66 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 1.42 |
| rank IC x 100 | -0.71 | -0.27 |
| IC t-stat | -1.37 | -0.60 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.89 |
| Sharpe, gross, best-net half-life | 1.15 | 1.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.94 | 1.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.21 | **1.24** | -0.11 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.21 | 1.24 | -0.11 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.07 | 0.02 | -0.08 | 0.05 | -0.09 | -0.01 | 0.08 | 0.05 | 0.04 | 0.01 | -0.03 | 0.05 | -0.09 | 0.01 | 0.06 | 1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.94 | 1.21 | 5.77% | 1.45% | 11.5% |
| 2 | 0.91 | 1.12 | 5.48% | 1.03% | 8.1% |
| 5 | 0.87 | 1.07 | 5.07% | 0.86% | 6.9% |
| 10 | 0.77 | 0.95 | 4.11% | 0.75% | 6.0% |
| 20 | 0.73 | 0.92 | 3.45% | 0.65% | 5.1% |
| 40 | 0.87 | 1.07 | 3.51% | 0.56% | 4.4% |
| 60 | 0.94 | 1.15 | 3.47% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.71 | -0.64 | -0.61 | -0.41 | -0.52 | -0.59 | -0.71 | -0.55 | -0.53 | -0.35 | -0.36 | -0.34 | -0.35 | -0.38 | -0.30 | -0.19 | -0.04 | -0.35 | -0.50 | -0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.11 | 1.97 | 1.63 | 1.97 | 1.63 | 2.11 | 1.91 |
| 2023 | -0.30 | 0.76 | 0.52 | 0.76 | 0.52 | 0.06 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.21

- Top 1% of name-days: 110% of the gross P&L (53% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 7.21% against 7.47%).
- Against the market: long side 1.27% a year (Sharpe 0.44), short side 6.22% (Sharpe 0.97; positive = its names lagged the market); long share 17%. Raw: long 2.19%, short 5.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -1.16% | -0.27 | 0.34 |
| mid | 58% | 4.31% | 0.84 | 0.40 |
| high | 58% | 4.33% | 1.13 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CERT@2020-12-11 | CERT | -1.700% | -22.7% | 501 |
| VSAT@2004-01-02 | VSAT | 1.204% | 16.1% | 501 |
| CFVI@2021-04-14 | RUM | 1.181% | 15.8% | 251 |
| AQN@2016-11-29 | AQN | 1.145% | 15.3% | 501 |
| BBBY@2004-01-02 | BBBY | 1.060% | 14.2% | 190 |
| BBWI@2021-08-03 | BBWI | 1.052% | 14.1% | 356 |
| IIVI@2004-01-02 | COHR | 1.028% | 13.8% | 501 |
| CDIS@2004-01-02 | HLX | -0.972% | -13.0% | 187 |
| NVAX@2004-01-02 | NVAX | -0.932% | -12.5% | 501 |
| VIH@2020-11-19 | BKKT | 0.894% | 12.0% | 64 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-10 | NVAX@2004-01-02 | NVAX | -0.06339 | 29.5% | -1.8674% | -12.6% |  |
| 2023-03-16 | CERT@2020-12-11 | CERT | -0.15717 | 10.8% | -1.6971% | -11.4% |  |
| 2023-03-28 | AMC@2013-12-18 | AMC | -0.12325 | 13.2% | -1.6253% | -10.9% |  |
| 2023-03-02 | CERT@2020-12-11 | CERT | -0.09228 | 17.3% | -1.5965% | -10.7% |  |
| 2023-04-04 | AMC@2013-12-18 | AMC | -0.06577 | -23.5% | 1.5446% | 10.4% |  |
| 2023-02-27 | AMC@2013-12-18 | AMC | -0.06477 | 22.7% | -1.4729% | -9.9% |  |
| 2023-03-21 | CERT@2020-12-11 | CERT | -0.15399 | 8.1% | -1.2529% | -8.4% |  |
| 2023-08-08 | RNG@2013-09-27 | RNG | -0.06767 | -18.4% | 1.2465% | 8.4% |  |
| 2023-03-14 | AMC@2013-12-18 | AMC | -0.08288 | -15.0% | 1.2448% | 8.4% |  |
| 2023-02-21 | AMC@2013-12-18 | AMC | -0.06525 | 16.4% | -1.0708% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.58 | -0.75 | -0.70 |

## Trials

Trials in this window, every evaluation counted: **3,942**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
