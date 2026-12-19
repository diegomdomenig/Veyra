# r2_an32_pt_rev_own_prev__own_w10

As own over 10 sessions.

Family AN, catalogue idea AN32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.28 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3302% / 16% / -757% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -1.82% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.44% / 0.44% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.02 | 0.10 |
| residual Sharpe after momentum and reversal | -0.28 | -0.47 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.09 |
| rank IC x 100 | -0.07 | 0.10 |
| IC t-stat | -0.61 | 0.49 |
| P&L t-stat, gross, unsmoothed | -0.04 | 0.18 |
| Sharpe, gross, best-net half-life | -0.20 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.82 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.02 | **-0.28** | 0.69 | 0.20 | 0.47 |
| unsmoothed (h0) | -0.02 | -0.28 | 0.69 | 0.20 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.27 | 0.09 | 0.03 | -0.09 | -0.28 | 0.86 | 0.07 | 0.04 | 0.32 | -0.19 | -0.07 | 0.07 | 0.00 | 0.13 | 0.82 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -0.02 | -5.82% | 5.47% | 43.4% |
| 2 | -0.82 | -0.16 | -3.97% | 2.93% | 23.3% |
| 5 | -0.73 | -0.27 | -3.46% | 1.95% | 15.4% |
| 10 | -0.74 | -0.40 | -3.48% | 1.33% | 10.5% |
| 20 | -0.69 | -0.45 | -3.30% | 0.91% | 7.2% |
| 40 | -0.54 | -0.35 | -2.62% | 0.69% | 5.5% |
| 60 | -0.38 | -0.20 | -1.82% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.01 | -0.09 | 0.01 | -0.01 | 0.01 | 0.18 | 0.24 | 0.21 | 0.20 | 0.25 | 0.28 | 0.23 | 0.14 | 0.13 | 0.15 | 0.14 | 0.05 | -0.01 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.03 | 0.67 | -0.35 | 0.67 | -0.35 | 0.24 | 0.07 |
| 2023 | -0.18 | -0.87 | -2.11 | -0.87 | -2.11 | -0.76 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.02

- Top 1% of name-days: 3302% of the gross P&L (16% of the absolute contributions); top 10 names: -757%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.31% against -0.11%).
- Against the market: long side 2.27% a year (Sharpe 0.55), short side -2.36% (Sharpe -0.45; positive = its names lagged the market); long share -2653%. Raw: long 3.20%, short -3.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 744% | -0.78% | -0.37 | 0.19 |
| mid | -1486% | 1.56% | 0.59 | 0.32 |
| high | 842% | -0.88% | -0.28 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.678% | -645.6% | 119 |
| FRC@2010-12-09 |  | -0.479% | 456.3% | 165 |
| MARA@2014-07-28 | MARA | 0.458% | -435.7% | 168 |
| DASH@2020-12-09 | DASH | -0.418% | 397.6% | 228 |
| MAXN@2020-08-27 | MAXN | 0.384% | -365.1% | 125 |
| FTCH@2018-09-21 | FTCH | -0.352% | 334.6% | 163 |
| APLS@2017-11-09 | APLS | -0.311% | 295.8% | 263 |
| IRTC@2016-10-20 | IRTC | 0.285% | -271.1% | 263 |
| APP@2021-04-15 | APP | 0.282% | -268.1% | 239 |
| CVNA@2017-04-28 | CVNA | 0.268% | -255.5% | 320 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00582 | 198.9% | 1.1582% | -554.5% |  |
| 2023-03-20 | FRC@2010-12-09 | FRC | 0.01403 | -47.1% | -0.6612% | 316.5% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.01137 | 44.6% | 0.5073% | -242.9% |  |
| 2023-03-21 | FRC@2010-12-09 | FRC | 0.01539 | 29.5% | 0.4535% | -217.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00314 | 135.8% | -0.4268% | 204.3% |  |
| 2023-03-17 | FRC@2010-12-09 | FRC | 0.01258 | -32.8% | -0.4125% | 197.5% |  |
| 2022-03-28 | RETA@2016-05-26 | RETA | 0.02122 | -17.0% | -0.3598% | 172.3% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.00744 | 45.4% | -0.3383% | 162.0% |  |
| 2022-01-04 | STNE@2018-10-25 | STNE | -0.02635 | -11.6% | 0.3069% | -146.9% |  |
| 2022-01-10 | IRTC@2016-10-20 | IRTC | 0.01109 | 27.6% | 0.3055% | -146.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | 0.16 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **7,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
