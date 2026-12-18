# r2_nw1_nonews_reversal

Minus the industry-adjusted standardised move of t-1 (z, clipped +-6) where t-1 had no article (NONEWS: no non-LIST and no LIST article in its close-to-close window) and no non-LIST article is known by 15:30 of t; 0 elsewhere (catalogue variant a).

Family NW, catalogue idea NW1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 12% / -61% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.19 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -1.90% |
| daily turnover | 17.0% |
| cost-model cost a year | 7.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.82% / 1.28% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 1.21 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.41 | 0.97 |
| residual Sharpe after momentum and reversal | 0.35 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 1.14 |
| rank IC x 100 | 0.10 | 0.60 |
| IC t-stat | 0.39 | 1.47 |
| P&L t-stat, gross, unsmoothed | 0.56 | 1.53 |
| Sharpe, gross, best-net half-life | 0.11 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.04 |
| best-net half-life | 60 | 40 |
| style R² | 0.70 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.35** | 0.05 | 0.46 | 0.30 |
| unsmoothed (h0) | 0.41 | 0.35 | 0.05 | 0.46 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.51 | 0.49 | 0.08 | 0.03 | -0.01 | 0.43 | -0.66 | -0.37 | 0.09 | -0.51 | -0.02 | -0.06 | -0.23 | -0.09 | 0.07 | 0.70 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.19 | 0.41 | -17.79% | 18.93% | 150.3% |
| 2 | -2.28 | 0.40 | -8.29% | 9.48% | 75.2% |
| 5 | -1.42 | 0.22 | -5.51% | 6.14% | 48.7% |
| 10 | -0.98 | 0.19 | -3.91% | 4.42% | 35.1% |
| 20 | -0.64 | 0.21 | -2.64% | 3.24% | 25.7% |
| 40 | -0.47 | 0.17 | -2.00% | 2.46% | 19.5% |
| 60 | -0.44 | 0.11 | -1.90% | 2.14% | 17.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.01 | -0.47 | -0.06 | 0.09 | 0.17 | -0.16 | -0.18 | -0.22 | -0.02 | -0.03 | -0.17 | -0.16 | -0.13 | -0.07 | 0.33 | -0.14 | -0.33 | -0.20 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.06 | 0.51 | -4.67 | 0.51 | -4.67 | -0.05 | -0.53 |
| 2023 | 0.14 | 0.29 | -5.85 | 0.29 | -5.85 | 0.35 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -6% of the gross P&L (12% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.27% against 1.39%).
- Against the market: long side 0.92% a year (Sharpe 0.48), short side 0.47% (Sharpe 0.24; positive = its names lagged the market); long share 66%. Raw: long 1.86%, short -0.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.09% | 0.69 | 0.39 |
| mid | 19% | 0.26% | 0.16 | 0.36 |
| high | 3% | 0.04% | 0.03 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.294% | -21.1% | 413 |
| PRVB@2018-07-24 |  | -0.172% | -12.4% | 63 |
| RXDX@2021-03-12 |  | 0.118% | 8.5% | 150 |
| ARQT@2020-01-31 | ARQT | -0.106% | -7.6% | 161 |
| KRNT@2015-04-02 | KRNT | -0.103% | -7.4% | 443 |
| TRUP@2014-07-18 | TRUP | -0.100% | -7.2% | 344 |
| BYND@2019-05-02 | BYND | -0.097% | -6.9% | 266 |
| GOSS@2019-02-08 | GOSS | 0.096% | 6.9% | 205 |
| GRPN@2011-11-04 | GRPN | -0.095% | -6.8% | 254 |
| RLGY@2012-10-11 | HOUS | -0.094% | -6.7% | 377 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00246 | 268.1% | -0.6606% | -23.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00118 | 259.7% | -0.3065% | -11.1% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00214 | 87.5% | 0.1874% | 6.8% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00233 | -74.6% | 0.1741% | 6.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00096 | 165.7% | 0.1590% | 5.7% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | 0.00237 | 60.9% | 0.1441% | 5.2% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00215 | -62.6% | 0.1347% | 4.9% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00193 | 68.5% | 0.1319% | 4.8% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00210 | 56.0% | 0.1177% | 4.3% |  |
| 2023-06-30 | CBAY@2014-06-20 | CBAY | -0.00272 | 39.7% | -0.1081% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.11 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **1,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
