# r2_fc3_fund_breadth__xesue_vs

__xesue sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.30 / 1.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 9% / 14% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.48 |
| IC t-stat (Newey-West, 10 lags) | 3.65 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 3.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.96% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 1.10 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 1.10 | 0.96 |
| residual Sharpe after momentum and reversal | 1.30 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 1.01 |
| rank IC x 100 | 0.67 | 0.65 |
| IC t-stat | 3.65 | 3.44 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.50 |
| Sharpe, gross, best-net half-life | 1.05 | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 | 0.77 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.30** | 0.22 | -0.03 | 0.46 |
| unsmoothed (h0) | 1.10 | 1.30 | 0.22 | -0.03 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.18 | 0.09 | 0.05 | -0.03 | -0.17 | 0.64 | 0.00 | -0.17 | 0.27 | -0.15 | -0.03 | 0.06 | 0.01 | 0.31 | 0.59 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 1.10 | 0.86% | 0.74% | 5.9% |
| 2 | 0.57 | 1.05 | 0.97% | 0.56% | 4.4% |
| 5 | 0.59 | 1.03 | 1.01% | 0.50% | 4.0% |
| 10 | 0.63 | 1.05 | 1.09% | 0.47% | 3.7% |
| 20 | 0.64 | 1.02 | 1.14% | 0.43% | 3.4% |
| 40 | 0.69 | 1.04 | 1.27% | 0.40% | 3.2% |
| 60 | 0.71 | 1.05 | 1.33% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.63 | 0.61 | 0.62 | 0.58 | 0.58 | 0.60 | 0.57 | 0.58 | 0.55 | 0.54 | 0.57 | 0.56 | 0.55 | 0.51 | 0.46 | 0.43 | 0.44 | 0.48 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.90 | 1.90 | 1.35 | 1.90 | 1.35 | 1.43 | 1.10 |
| 2023 | 0.44 | 0.12 | -0.53 | 0.12 | -0.53 | 0.60 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: -56% of the gross P&L (9% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.80% against 1.85%).
- Against the market: long side 1.09% a year (Sharpe 0.50), short side 0.76% (Sharpe 0.41; positive = its names lagged the market); long share 59%. Raw: long 2.00%, short -0.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.09% | 1.51 | 0.30 |
| mid | 12% | 0.22% | 0.32 | 0.32 |
| high | 29% | 0.53% | 0.63 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.090% | 4.8% | 481 |
| RXDX@2021-03-12 |  | -0.082% | -4.4% | 187 |
| TPX@2004-01-02 | TPX | -0.073% | -3.9% | 501 |
| ROG@2004-01-02 | ROG | 0.068% | 3.7% | 501 |
| ELF@2016-09-22 | ELF | 0.067% | 3.6% | 501 |
| TGTX@2013-05-30 | TGTX | -0.066% | -3.6% | 416 |
| PRAA@2004-01-02 | PRAA | 0.064% | 3.5% | 501 |
| RVNC@2014-02-06 | RVNC | 0.064% | 3.5% | 501 |
| PRVB@2018-07-24 |  | 0.063% | 3.4% | 81 |
| WFRD@2021-06-02 | WFRD | 0.062% | 3.4% | 397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00055 | 259.7% | 0.1419% | 3.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00062 | 165.7% | -0.1034% | -2.8% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00149 | 67.7% | 0.1011% | 2.8% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00165 | -44.3% | 0.0731% | 2.0% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00096 | -70.5% | 0.0674% | 1.8% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00101 | 65.7% | 0.0667% | 1.8% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00097 | 68.4% | 0.0664% | 1.8% |  |
| 2022-09-28 | BIIB@2004-01-02 | BIIB | -0.00166 | 39.9% | -0.0663% | -1.8% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00087 | 69.7% | -0.0606% | -1.6% |  |
| 2023-05-31 | AAP@2004-01-02 | AAP | 0.00165 | -35.0% | -0.0577% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.54 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **1,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
